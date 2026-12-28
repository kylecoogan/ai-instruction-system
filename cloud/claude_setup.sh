#!/usr/bin/env bash
# Setup script of the "Personal instructions" Claude cloud environment. Paste changes into the environment's settings.
# Skills come from the ai-instruction-system plugin on the claude.ai account. This adds the standing policy.
# It never writes to a repository or to an existing CLAUDE.md.
(
set -eu
umask 077
profile="${CLAUDE_CONFIG_DIR:-$HOME/.claude}"
state="$profile/ai-instruction-system"
mkdir -p "$state" "$profile/rules/ai-instruction-system"

cat > "$state/refresh" <<'REFRESH_SCRIPT'
#!/usr/bin/env bash
# Put the policy of GitHub main in the rules folder. Without access to that repository, keep an earlier copy from GitHub,
# or else use the synced plugin's copy, which can be older.
set -eu
umask 077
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
  command -v gh > /dev/null || return 1
  GH_PROMPT_DISABLED=1 timeout 30s gh api --hostname github.com --method GET \
    'repos/kylecoogan/ai-instruction-system/contents/SYSTEM_PROMPT.md?ref=main' \
    --jq '[.sha, (.content | split("\n") | join(""))] | @tsv' > "$tmp/response" 2> /dev/null || return 1
  local blob encoded
  IFS=$'\t' read -r blob encoded < "$tmp/response" || return 1
  printf '%s' "$encoded" | base64 --decode > "$tmp/prompt" || return 1
  [[ -s "$tmp/prompt" && "$(git hash-object --no-filters "$tmp/prompt")" == "$blob" ]]
}
# The plugin syncs at about the time a session starts, so give it a moment before doing without it.
deadline=${AI_INSTRUCTION_PLUGIN_DEADLINE:-$(($(date +%s%3N) + ${AI_INSTRUCTION_PLUGIN_WAIT_MS:-5000}))}
from_plugin() {
  local copy newest=''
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
if from_github; then source=github-main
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
# All waiting for the plugin in this run, here and in refresh, ends at one deadline.
export AI_INSTRUCTION_PLUGIN_DEADLINE=$(($(date +%s%3N) + ${AI_INSTRUCTION_PLUGIN_WAIT_MS:-5000}))
if ! result=$("$profile/ai-instruction-system/refresh" 2>&1); then
  text="Personal instructions NOT refreshed ($result). Tell the user. Read $file if it exists."
elif [[ "$(git hash-object --no-filters "$file")" != "$before" ]]; then
  text="Personal instructions updated ($result). Before you do anything else, read $file in full and follow it, unless its full current text is already in your context."
elif [[ "$result" == refresh=kept* ]]; then
  text="Personal instructions kept from earlier in this session ($result)."
else
  text=''
fi
until compgen -G "$profile/plugins/synced/*/ai-instruction-system/skills/*/SKILL.md" > /dev/null; do
  if (($(date +%s%3N) >= AI_INSTRUCTION_PLUGIN_DEADLINE)); then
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
jq --arg c "$state/session-start" '
  if [.hooks.SessionStart[]?.hooks[]?.command] | index($c) then .
  else .hooks.SessionStart += [{hooks: [{type: "command", command: $c}]}] end' "$settings" > "$settings.tmp"
mv -f -- "$settings.tmp" "$settings"

cat > "$profile/rules/instruction-system-loader.md" <<'LOADER_RULE'
# Personal instructions for this cloud environment

Apply `~/.claude/rules/ai-instruction-system/SYSTEM_PROMPT.md` to every task. If its text is not in your context, run
`~/.claude/ai-instruction-system/refresh`, then read that file in full. If that fails, tell the user why.
LOADER_RULE
)
