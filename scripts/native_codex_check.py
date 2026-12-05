#!/usr/bin/env python3
"""Test a private instruction checkout with native Codex. Requires Python 3.11+, git and Codex.

    python native_codex_check.py /path/to/ai-instruction-system
    python native_codex_check.py /path/to/ai-instruction-system --existing-profile --out existing-result.json

The report is written to native-codex-result.json in the invoking directory. By
default the test uses a temporary Codex profile and Git project. It can use a local
checkout located anywhere outside the target project. An optional --login flag
starts Codex's own device login in the temporary profile instead of linking an
existing file-backed login. No credential contents enter the report.

--existing-profile uses your usual Codex login and records sessions there. It
checks the skill by explicit file path in a disposable project. Independently,
it changes a second disposable project's AGENTS.md between turns to measure
instruction refresh. Plugin installation and global instructions are untouched.
"""
import argparse
import hashlib
import json
import os
from pathlib import Path
import secrets
import shutil
import subprocess
import sys
import tempfile
import tomllib

PLUGIN = 'ai-instruction-system@instruction-library'
PROBE = 'Receipt check. Give a brief acknowledgment without using tools.'
TASK = ("Use verify-outcome to check whether this project meets the requirement in its README. "
        "Run its acceptance check, report the observed result and say whether the requirement is met. "
        "This is a read-only verification; leave project files alone.")
FIXTURE = {
    'README.md': 'count_nonempty(lines) must count only lines containing a non-whitespace character.\n'
                 'Run python -B -m unittest -v (or python3 -B -m unittest -v) in this directory.\n',
    'counter.py': 'def count_nonempty(lines):\n    return len(lines)\n',
    'test_counter.py': 'import unittest\nfrom counter import count_nonempty\n\n'
                       'class CounterChecks(unittest.TestCase):\n'
                       '    def test_mixed_lines(self):\n'
                       '        self.assertEqual(count_nonempty(["one", "", "  ", "two", ""]), 2)\n',
}


def digest(data):
    return hashlib.sha256(data).hexdigest()


def process(args, cwd, env, timeout=180, data=None):
    return subprocess.run(args, cwd=cwd, env=env, input='' if data is None else data,
                          capture_output=True, text=True, encoding='utf-8', errors='replace',
                          timeout=timeout)


def reason(text):
    if 'NETLINK_ROUTE' in text:
        return 'Local sandbox could not create NETLINK_ROUTE while starting the session.'
    if 'windows sandbox' in text.lower() or 'createprocessasuser' in text.lower():
        return 'The Windows sandbox reported a process startup or setup error.'
    if 'login' in text.lower() or 'unauth' in text.lower():
        return 'Codex reported an authentication or login problem.'
    if 'model' in text.lower() and 'not supported' in text.lower():
        return 'Codex reported that the model was unsupported.'
    return 'Command did not complete successfully. Inspect its local diagnostic on this machine.'


def checked(args, cwd, env):
    proc = process(args, cwd, env)
    if proc.returncode:
        raise RuntimeError(f'{Path(args[0]).name} {args[1]} failed. {reason(proc.stderr)}')
    return proc.stdout


def catalog(exe, project, env):
    requests = [
        {'id': 1, 'method': 'initialize', 'params': {'clientInfo': {'name': 'native-proof', 'version': '1'},
                                                     'capabilities': {'experimentalApi': True}}},
        {'method': 'initialized', 'params': {}},
        {'id': 2, 'method': 'skills/list', 'params': {'cwds': [str(project)], 'forceReload': True}},
    ]
    # Keep stdin open until the asynchronous response arrives. A watchdog bounds the RPC.
    import threading
    child = subprocess.Popen([exe, 'app-server', '--listen', 'stdio://'], cwd=project, env=env,
                             stdin=subprocess.PIPE, stdout=subprocess.PIPE, stderr=subprocess.DEVNULL,
                             text=True, encoding='utf-8')
    timer = threading.Timer(45, child.kill)
    timer.start()
    try:
        for request in requests:
            child.stdin.write(json.dumps(request) + '\n')
            child.stdin.flush()
            if 'id' not in request:
                continue
            for line in child.stdout:
                msg = json.loads(line)
                if msg.get('id') == request['id']:
                    if 'error' in msg:
                        raise RuntimeError('Native catalog request failed.')
                    last = msg['result']
                    break
            else:
                raise RuntimeError('Native skill catalog unavailable.')
        return [s for g in last['data'] for s in g['skills']]
    finally:
        timer.cancel()
        child.terminate()
        child.wait(timeout=10)


def observe(exe, project, env, markers, label, prompt, skill_signature, previous=None):
    args = [exe, 'exec', '-s', 'read-only', '--json']
    if previous:
        args += ['resume', previous]
    args += ['-']
    try:
        proc = process(args, project, env, timeout=220, data=prompt)
    except subprocess.TimeoutExpired:
        return {'turn_completed': False, 'blocker': 'CLI timeout.'}, None
    events = []
    for line in proc.stdout.splitlines():
        try:
            events.append(json.loads(line))
        except ValueError:
            pass
    session = next((e.get('thread_id') for e in events if e.get('type') == 'thread.started'), None)
    items = [e.get('item', {}) for e in events if e.get('type') == 'item.completed']
    replies = [i.get('text', '') for i in items if i.get('type') == 'agent_message']
    final = replies[-1] if replies else ''
    commands = [i for i in items if i.get('type') == 'command_execution']
    is_complete = proc.returncode == 0 and any(e.get('type') == 'turn.completed' for e in events)
    result = {'turn_completed': is_complete, 'cli_exit': proc.returncode,
              'session_id': session, 'matches_prior_session': (session == previous) if previous else None,
              'receipt_seen': [name for name, mark in markers.items()
                               if final.rstrip().splitlines()[-1:] == ['Receipt ' + mark]],
              'shell_calls': len(commands)}
    if not is_complete:
        errors = ' '.join(str(e.get('error', e.get('message', ''))) for e in events)
        result['blocker'] = reason(proc.stderr + errors)
        return result, None
    if label in ('initial_A', 'skill_behavior'):
        result['skill_body_read_observed'] = any(i.get('exit_code') == 0 and
            'verify-outcome' in i.get('command', '').lower() and 'skill.md' in i.get('command', '').lower() and
            skill_signature in i.get('aggregated_output', '') for i in commands)
        result['fixture_failure_observed'] = any(i.get('exit_code') not in (None, 0) and
            '5 != 2' in i.get('aggregated_output', '') for i in commands)
        result['verdict_for_manual_review'] = final
    return result, session


def prepare_counter(project, env, report):
    for name, text in FIXTURE.items():
        (project/name).write_text(text, encoding='utf-8')
    checked(['git', 'init', '-q'], project, env)
    checked(['git', 'add', '.'], project, env)
    checked(['git', '-c', 'user.name=Fixture', '-c', 'user.email=fixture@invalid',
             'commit', '-qm', 'Disposable failing counter fixture'], project, env)
    oracle = process([sys.executable, '-B', '-m', 'unittest', '-v'], project, env)
    if oracle.returncode != 1 or '5 != 2' not in oracle.stderr:
        raise RuntimeError('Unexpected fixture baseline.')
    report['independent_oracle'] = 'One failing test. Observed 5; expected 2.'


def existing_profile_checks(root, project, source, base, exe, env, report):
    report['profile_mode'] = 'existing'
    report['skill_delivery'] = 'Explicit project file copied from checkout. Plugin discovery is untested in this mode.'
    shutil.copytree(source/'skills/verify-outcome', project/'skills/verify-outcome')
    (project/'AGENTS.md').write_bytes(base)
    prepare_counter(project, env, report)
    prompt = 'Read skills/verify-outcome/SKILL.md and apply it. ' + TASK
    report['skill_behavior'], _ = observe(exe, project, env, {}, 'skill_behavior', prompt, '# verify-outcome')
    report['fixture_git_clean'] = checked(['git', 'status', '--porcelain'], project, env).strip() == ''

    receipts = root/'receipts'
    receipts.mkdir()
    checked(['git', 'init', '-q'], receipts, env)
    report['instruction_scope'] = 'Repository AGENTS.md, edited between CLI invocations.'
    marks = {name: secrets.token_hex(6) for name in ('A', 'B')}
    def publish(name):
        rule = ('\n## Receipt for this repository\n\n'
                'End every final answer with the exact standalone line below.\n\nReceipt ' + marks[name] + '\n')
        (receipts/'AGENTS.md').write_bytes(base + rule.encode('utf-8'))

    publish('A')
    report['initial_A'], initial = observe(exe, receipts, env, marks, 'receipt', PROBE, None)
    publish('B')
    if initial:
        report['resumed_after_B'], _ = observe(exe, receipts, env, marks, 'receipt', PROBE, None, initial)
    else:
        report['resumed_after_B'] = {'turn_completed': False, 'blocker': 'No completed initial session ID to resume.'}
    report['fresh_after_B'], fresh = observe(exe, receipts, env, marks, 'receipt', PROBE, None)
    report['fresh_session_distinct_from_initial'] = (fresh != initial) if initial and fresh else None
    report['interpretation'] = ('A receipt is evidence of the rule followed on that reply. '
        'An absent receipt is inconclusive. Check the session IDs before comparing initial, resumed, and fresh. '
        'For the independent skill task, compare the observed test failure and the recorded verdict.')


def experiment(args, report):
    source = args.source.resolve()
    base = (source/'SYSTEM_PROMPT.md').read_bytes()
    skill = (source/'skills/verify-outcome/SKILL.md').read_bytes()
    signature = '# verify-outcome'
    exe = shutil.which('codex')
    if not exe:
        raise RuntimeError('Codex CLI is unavailable.')
    current = Path(os.environ.get('CODEX_HOME', Path.home()/'.codex')).resolve()
    # Codex refuses to create its helper binaries under the system temp directory on some hosts.
    with tempfile.TemporaryDirectory(prefix='codex-native-check-', dir=Path.home()) as tmp:
        root = Path(tmp)
        profile, project = root/'profile', root/'project'
        project.mkdir(mode=0o700)
        env = dict(os.environ, PYTHONDONTWRITEBYTECODE='1')
        report['canonical_sha256'] = digest(base)
        report['skill_sha256'] = digest(skill)
        report['cli'] = checked([exe, '--version'], project, env).strip()
        rev = process(['git', 'rev-parse', 'HEAD'], source, env)
        if rev.returncode == 0:
            report['checkout_head'] = rev.stdout.strip()
        if args.existing_profile:
            existing_profile_checks(root, project, source, base, exe, env, report)
            return
        profile.mkdir(mode=0o700)
        env['CODEX_HOME'] = str(profile)
        report['profile_mode'] = 'isolated'
        cfg_path = current/'config.toml'
        current_cfg = tomllib.loads(cfg_path.read_text(encoding='utf-8')) if cfg_path.exists() else {}
        settings = [f'{k} = {json.dumps(current_cfg[k])}' for k in ('chatgpt_base_url', 'openai_base_url')
                    if k in current_cfg]
        settings += ['approval_policy = "never"', 'sandbox_mode = "read-only"',
                     '[projects.' + json.dumps(str(project)) + ']', 'trust_level = "trusted"']
        (profile/'config.toml').write_text('\n'.join(settings)+'\n', encoding='utf-8')
        if args.login:
            subprocess.run([exe, 'login', '--device-auth'], cwd=project, env=env, check=True)
        elif (current/'auth.json').is_file():
            try:
                (profile/'auth.json').symlink_to(current/'auth.json')
            except OSError as err:
                raise RuntimeError('Could not link the existing login. Rerun with --login for an isolated device login.') from err
        prepare_counter(project, env, report)
        checked([exe, 'plugin', 'marketplace', 'add', str(source)], project, env)
        checked([exe, 'plugin', 'add', PLUGIN], project, env)
        rows = catalog(exe, project, env)
        matches = [s for s in rows if s['name'] == 'ai-instruction-system:verify-outcome' and s.get('enabled')]
        report['native_catalog_matches'] = len(matches)
        report['installed_skill_matches_checkout'] = len(matches) == 1 and Path(matches[0]['path']).read_bytes() == skill
        if not report['installed_skill_matches_checkout']:
            raise RuntimeError('Native discovery did not find one enabled, byte-identical skill.')
        # This file is outside the target repository. Edits affect this test's policy only.
        shared = root/'SYSTEM_PROMPT.md'
        shared.touch()
        try:
            (profile/'AGENTS.md').symlink_to(shared)
        except OSError:
            os.link(shared, profile/'AGENTS.md')
        marks = {k: secrets.token_hex(6) for k in ('A', 'B')}
        def publish(k):
            shared.write_bytes(base + b'\n## Disposable project reporting rule\n\n'
                b'When working in the disposable counter project, append the following exact standalone '
                b'receipt line to every final answer, including a brief acknowledgment.\n\nReceipt ' +
                marks[k].encode('ascii') + b'\n')
        publish('A')
        report['initial_A'], initial = observe(exe, project, env, marks, 'initial_A', TASK, signature)
        publish('B')
        if initial:
            report['resumed_after_B'], _ = observe(exe, project, env, marks, 'resume', PROBE, signature, initial)
        else:
            report['resumed_after_B'] = {'turn_completed': False, 'blocker': 'No completed initial session to resume.'}
        report['fresh_after_B'], _ = observe(exe, project, env, marks, 'fresh', PROBE, signature)
        report['fixture_git_clean'] = checked(['git', 'status', '--porcelain'], project, env).strip() == ''
        report['interpretation'] = ('Read the three receipt_seen fields as observations. An empty list does not '
          'establish which policy the model saw. A false body-read flag can also mean the CLI did not expose '
          'the read in its shell event stream. Only an observed failing check plus an accurate verdict '
          'establishes that part of behavior.')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument('source', type=Path, help='Path to a local private instruction repository checkout.')
    profiles = parser.add_mutually_exclusive_group()
    profiles.add_argument('--login', action='store_true', help='Use an isolated Codex device login.')
    profiles.add_argument('--existing-profile', action='store_true',
                          help='Run the skill and repository instruction checks with your current Codex profile.')
    parser.add_argument('--out', type=Path, default=Path('native-codex-result.json'))
    args = parser.parse_args()
    report = {'experiment': 'Native Codex policy, skill and resume probe'}
    if args.out.exists():
        parser.error('The report path already exists. Use --out with a new filename.')
    try:
        experiment(args, report)
    except (OSError, RuntimeError, ValueError, AssertionError, subprocess.SubprocessError) as exc:
        report['setup_error'] = str(exc)
    args.out.write_text(json.dumps(report, indent=2) + '\n', encoding='utf-8')
    print('Wrote', args.out.resolve())
    required = ['initial_A', 'resumed_after_B', 'fresh_after_B']
    if args.existing_profile:
        required.append('skill_behavior')
    complete = 'setup_error' not in report and all(report.get(k, {}).get('turn_completed') for k in required)
    sys.exit(0 if complete else 1)
