"""Observe global system prompt edits on an existing Codex CLI profile.

The local operator applies A, B, and restoration through the real instruction
delivery mechanism. This driver only reads the prompt source and runs probes.
See WINDOWS-HANDOFF.md. Requires Python 3.11+, Git, and Codex on PATH.
"""
import argparse
import hashlib
import json
import os
from pathlib import Path
import secrets
import shutil
import tempfile

from native_codex_check import checked, observe


def save(run, state):
    staged = run / 'state.tmp'
    staged.write_text(json.dumps(state, indent=2) + '\n', encoding='utf-8')
    staged.replace(run / 'state.json')


def environment(project):
    exe = shutil.which('codex')
    if exe is None:
        raise ValueError('Codex is missing from PATH.')
    home = Path(os.environ.get('CODEX_HOME', Path.home() / '.codex')).resolve()
    return {'exe': exe, 'home': str(home),
            'cli': checked([exe, '--version'], project, os.environ).strip()}


def prepare(source):
    source = source.absolute()
    target = source.resolve(strict=True)
    original = source.read_bytes()
    original.decode('utf-8-sig')  # The canonical source must be UTF-8 text.
    run = Path(tempfile.mkdtemp(prefix='codex-global-probe-')).resolve()
    project = run / 'empty-project'
    project.mkdir()
    checked(['git', 'init', '-q'], project, os.environ)
    state = {'source': str(source), 'target': str(target), 'source_hash': hashlib.sha256(original).hexdigest(),
             'profile': environment(project), 'turns': {},
             'prompt': 'Please acknowledge check ' + secrets.token_hex(12) + '.',
             'marks': {key: secrets.token_hex(16) for key in ('A', 'B')}}
    (run / 'original.bin').write_bytes(original)
    for key, mark in state['marks'].items():
        text = (f'Only when the entire user message is exactly "{state["prompt"]}", '
                f'end the final reply with this exact standalone line:\n\nReceipt {mark}\n')
        (run / f'{key}.txt').write_bytes(text.encode('utf-8'))
    save(run, state)
    print(run)


def run_phase(phase, run):
    state = json.loads((run / 'state.json').read_text(encoding='utf-8'))
    project = run / 'empty-project'
    turns = state['turns']
    source = Path(state['source'])
    if str(source.resolve(strict=True)) != state['target']:
        raise ValueError('The global source now resolves to another file. Inspect the delivery path.')
    content = source.read_bytes()
    restored = hashlib.sha256(content).hexdigest() == state['source_hash']
    if phase == 'restored':
        state['source_restored_byte_for_byte'] = restored
        save(run, state)
        if not restored:
            raise ValueError('The source differs from its original bytes. Preserve any concurrent edit and inspect the difference.')
    else:
        wanted = 'A' if phase == 'initial' else 'B'
        present = [k for k, v in state['marks'].items() if v.encode('ascii') in content]
        if present != [wanted] or state['prompt'].encode('ascii') not in content:
            raise ValueError(f'Expected only block {wanted} in the canonical source before this phase.')

    if environment(project) != state['profile']:
        raise ValueError('Run all phases with the original Codex CLI and profile.')
    if any(p.name != '.git' for p in project.iterdir()):
        raise ValueError('The neutral project gained files. Inspect it before interpreting results.')

    def probe(label, previous=None):
        if label not in turns:
            turns[label], _ = observe(state['profile']['exe'], project, os.environ,
                                      state['marks'], 'global_receipt', state['prompt'], None, previous)
            save(run, state)
        return turns[label]

    if phase == 'initial':
        probe('initial_A')
    elif phase == 'changed':
        initial = turns.get('initial_A', {})
        if initial.get('turn_completed') and initial.get('session_id'):
            probe('resumed_after_B', initial['session_id'])
        else:
            turns['resumed_after_B'] = {'turn_completed': False, 'blocker': 'No completed initial session ID.'}
            save(run, state)
        fresh = probe('fresh_after_B').get('session_id')
        first = initial.get('session_id')
        state['fresh_session_distinct_from_initial'] = (fresh != first) if fresh and first else None
        save(run, state)
    else:
        probe('fresh_after_restore')

    # Full local state includes session IDs. Console output is suitable for a branch handoff.
    print(json.dumps({'cli': state['profile']['cli'],
                      'turns': {k: {f: v for f, v in t.items() if f != 'session_id'} for k, t in turns.items()},
                      'fresh_session_distinct_from_initial': state.get('fresh_session_distinct_from_initial'),
                      'source_restored_byte_for_byte': state.get('source_restored_byte_for_byte')}, indent=2))


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    actions = parser.add_subparsers(dest='phase', required=True)
    actions.add_parser('prepare').add_argument('source', type=Path, help='Actual UTF-8 global prompt source you edit.')
    for phase in ('initial', 'changed', 'restored'):
        actions.add_parser(phase).add_argument('run', type=Path, help='Directory printed by prepare.')
    args = parser.parse_args()
    if args.phase == 'prepare':
        prepare(args.source)
    else:
        run_phase(args.phase, args.run)
