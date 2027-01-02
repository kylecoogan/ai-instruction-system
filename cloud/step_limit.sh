#!/usr/bin/env bash
# Keeps a project thread reachable. A thread sees the user's messages only between its steps, and a helper agent or a
# foreground command is one step until it ends. Claude Code runs this hook before every tool call and when a helper
# starts or is resumed. cloud/claude_setup.sh registers it; it does nothing outside Claude project sessions.
set -eu; umask 077
[[ "${CLAUDE_CODE_PROJECTS_SESSION:-}" == 1 ]] || exit 0
hand_back=120   # Seconds a helper may work before it has to hand back.
last_end=180    # Seconds after its start by which a helper's last command has to end.
warning=75      # Seconds after which a helper is told to save its work.
command_max=120 # Seconds a foreground command may take.

IFS=$'\x1f' read -r event session agent tool background timeout < <(jq -r '[.hook_event_name, .session_id, .agent_id // "",
  .tool_name // "", (.tool_input.run_in_background // false), (.tool_input.timeout // 120000)] | map(tostring) | join("\u001f")')
answer() { jq -n --arg k "$1" --arg t "$2" '{hookSpecificOutput: ({hookEventName: "PreToolUse"} +
  if $k == "deny" then {permissionDecision: "deny", permissionDecisionReason: $t} else {additionalContext: $t} end)}'; exit 0; }

elapsed=0
if [[ -n "$agent" ]]; then
  stamps="${TMPDIR:-/tmp}/step-limit-$(id -u)"; mkdir -p "$stamps"
  stamp="$stamps/${session//[^A-Za-z0-9-]/}-${agent//[^A-Za-z0-9-]/}"
  now=$(date +%s)
  if [[ "$event" == SubagentStart || ! -s "$stamp" ]]; then echo "$now" > "$stamp"; rm -f -- "$stamp.warned"; fi
  [[ "$event" == PreToolUse && "$tool" != SubagentHandback ]] || exit 0
  elapsed=$((now - $(< "$stamp")))
  ((elapsed < hand_back)) || answer deny "Your ${hand_back} seconds are up, and the user's messages cannot reach the thread that started you until you end. This is no error and no refusal of the work. Use no more tools. End now with your report: start with NOT FINISHED if anything is left, then give what you found or did, which files hold it, which commands still run, and the next step. You will be resumed with everything you know."
  command_max=$((last_end - elapsed < command_max ? last_end - elapsed : command_max))
fi
if [[ "$tool" == Bash && "$background" != true ]] && ((timeout > command_max * 1000)); then
  answer deny "The user's messages cannot reach this thread while a command runs in the foreground. Run it again with a timeout of at most $((command_max * 1000)) ms, or with run_in_background: true if it may take longer."
fi
if [[ -z "$agent" && "$tool" == @(Agent|SendMessage) ]]; then
  answer note "This helper has to hand back after ${hand_back} seconds, because the user's messages cannot reach you while it runs. When its report says NOT FINISHED, first answer any new message from the user, then resume it with SendMessage and its agent id. It keeps what it knows."
elif ((elapsed >= warning)) && [[ ! -e "$stamp.warned" ]]; then
  : > "$stamp.warned"
  answer note "You have $((hand_back - elapsed)) seconds left before you have to hand back. Save unfinished work to a file now. Start your report with NOT FINISHED if anything is left: you will be resumed with everything you know."
fi
