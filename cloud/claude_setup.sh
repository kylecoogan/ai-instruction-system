#!/usr/bin/env bash
# Setup script of the "Personal instructions" Claude cloud environment. Paste changes into the environment's settings.
# Skills come from the ai-instruction-system plugin on the claude.ai account. This adds the standing policy.
# It never writes to a repository or to an existing CLAUDE.md.
(
set -eu; umask 077
profile="${CLAUDE_CONFIG_DIR:-$HOME/.claude}"
state="$profile/ai-instruction-system"
mkdir -p "$state" "$profile/rules/ai-instruction-system"

cat > "$state/refresh" <<'REFRESH_SCRIPT'
#!/usr/bin/env bash
# Put the policy of GitHub main in the rules folder, read with gh or else with plain git, which needs no sign-in for this
# public repository. When both fail, keep an earlier copy from GitHub, or else use the synced plugin's copy, which can be older.
set -eu; umask 077
profile="${CLAUDE_CONFIG_DIR:-$HOME/.claude}"
target="$profile/rules/ai-instruction-system/SYSTEM_PROMPT.md"
owned="$profile/ai-instruction-system/managed-rule"
if [[ -L "$target" || ( -e "$target" && ! -f "$owned" ) ]]; then
  echo 'refresh=failed reason=existing-unmanaged-file'
  exit 1
fi
tmp=$(mktemp -d "$profile/ai-instruction-system/.fetch.XXXXXXXX")
trap 'rm -rf -- "$tmp"' EXIT
from_github() {
  GH_PROMPT_DISABLED=1 timeout 15s gh api --hostname github.com --method GET \
    'repos/kylecoogan/ai-instruction-system/contents/SYSTEM_PROMPT.md?ref=main' \
    --jq '[.sha, (.content | split("\n") | join(""))] | @tsv' > "$tmp/response" 2> /dev/null || return 1
  local blob encoded; IFS=$'\t' read -r blob encoded < "$tmp/response" || return 1
  printf '%s' "$encoded" | base64 --decode > "$tmp/prompt" || return 1
  [[ -s "$tmp/prompt" && "$(git hash-object --no-filters "$tmp/prompt")" == "$blob" ]]
}
# A new repository in the temporary folder, whatever repository surrounds the caller.
from_git() (
  unset GIT_DIR GIT_WORK_TREE GIT_COMMON_DIR GIT_OBJECT_DIRECTORY GIT_DEFAULT_HASH
  git --git-dir="$tmp/git" init --quiet --bare --object-format=sha1 &&
    GIT_TERMINAL_PROMPT=0 timeout -k 2s 15s git --git-dir="$tmp/git" fetch --quiet --depth=1 \
      https://github.com/kylecoogan/ai-instruction-system.git refs/heads/main &&
    git --git-dir="$tmp/git" cat-file blob FETCH_HEAD:SYSTEM_PROMPT.md > "$tmp/prompt" && [[ -s "$tmp/prompt" ]]
) 2> /dev/null
# The plugin syncs at about the time a session starts, so give it a moment before doing without it.
from_plugin() {
  local copy newest='' deadline=$(($(date +%s%3N) + ${AI_INSTRUCTION_PLUGIN_WAIT_MS:-5000}))
  while :; do
    for copy in "$profile"/plugins/synced/*/ai-instruction-system/SYSTEM_PROMPT.md; do
      if [[ -s "$copy" && ( -z "$newest" || "$copy" -nt "$newest" ) ]]; then newest="$copy"; fi
    done
    [[ -z "$newest" ]] || break
    (($(date +%s%3N) < deadline)) || return 1
    sleep 0.2
  done
  cp -- "$newest" "$tmp/prompt"
}
if from_github || from_git; then source=github-main
elif [[ -s "$target" ]] && grep -q 'source=github-main' "$owned"; then
  echo 'refresh=kept source=github-main reason=github-unavailable, so newer changes may be missing'
  exit 0
elif from_plugin; then source='synced-plugin, which may be behind GitHub main'
else
  echo 'refresh=failed reason=no-github-access-and-no-synced-plugin'
  exit 1
fi
echo "Managed by cloud/claude_setup.sh source=$source" > "$owned"
mv -f -- "$tmp/prompt" "$target"
echo "refresh=ok source=$source git_blob=$(git hash-object --no-filters "$target")"
REFRESH_SCRIPT

# GitHub sign-in is ready at session start, not during setup. A long hook text is cut to a short preview, so the hook
# points to the file instead of repeating it.
cat > "$state/session-start" <<'HOOK_SCRIPT'
#!/usr/bin/env bash
profile="${CLAUDE_CONFIG_DIR:-$HOME/.claude}"
file="$profile/rules/ai-instruction-system/SYSTEM_PROMPT.md"
before=$(git hash-object --no-filters "$file" 2> /dev/null || echo none)
if ! result=$("$profile/ai-instruction-system/refresh" 2>&1); then
  text="Personal instructions NOT refreshed ($result). Tell the user. Read $file if it exists."
elif [[ "$(git hash-object --no-filters "$file")" != "$before" ]]; then
  text="Personal instructions updated ($result). Before you do anything else, read $file in full and follow it, unless its full current text is already in your context."
elif [[ "$result" == refresh=kept* ]]; then
  text="Personal instructions kept from earlier in this session ($result)."
else
  text=''
fi
# The skills can land after the policy, so this wait starts once refresh is done. It is skipped when refresh has just
# waited for the plugin in vain.
deadline=$(($(date +%s%3N) + ${AI_INSTRUCTION_PLUGIN_WAIT_MS:-5000}))
until compgen -G "$profile/plugins/synced/*/ai-instruction-system/skills/*/SKILL.md" > /dev/null; do
  if [[ "$result" == *no-synced-plugin* ]] || (($(date +%s%3N) >= deadline)); then
    text+=" The ai-instruction-system plugin was not on disk at session start. If its skills are missing from your skill list, tell the user."
    break
  fi
  sleep 0.2
done
[[ -n "$text" ]] || exit 0
jq -n --arg c "$text" '{hookSpecificOutput: {hookEventName: "SessionStart", additionalContext: $c}}'
HOOK_SCRIPT
chmod 700 "$state/refresh" "$state/session-start"

settings="$profile/settings.json"
[[ -e "$settings" ]] || echo '{}' > "$settings"
# The step limit runs from the synced plugin, so it changes with the library. Until the plugin is on disk it does nothing.
# Exit code 2, which Bash also gives for a damaged script, would block every tool, so each failure becomes 1.
limit='for f in "${CLAUDE_CONFIG_DIR:-$HOME/.claude}"/plugins/synced/*/ai-instruction-system*/cloud/step_limit.sh; do [ ! -f "$f" ] || { bash "$f" || exit 1; exit 0; }; done'
jq --arg c "$state/session-start" --arg l "$limit" '
  def add($event; $c): if [.hooks[$event][]?.hooks[]?.command] | index($c) then . else
    .hooks[$event] += [{hooks: [{type: "command", command: $c}]}] end;
  add("SessionStart"; $c) | add("SubagentStart"; $l) | add("PreToolUse"; $l)' "$settings" > "$settings.tmp"
mv -f -- "$settings.tmp" "$settings"

cat > "$profile/rules/instruction-system-loader.md" <<'LOADER_RULE'
# Personal instructions for this cloud environment

Apply `~/.claude/rules/ai-instruction-system/SYSTEM_PROMPT.md` to every task. If its text is not in your context, run
`~/.claude/ai-instruction-system/refresh`, then read that file in full. If that fails, tell the user why.
LOADER_RULE
)
