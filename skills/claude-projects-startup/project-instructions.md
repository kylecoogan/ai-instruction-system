# Project instructions

The text for **Project settings > General > Project instructions** of a Claude project. The coordinator and every new thread receive it. The `*` after the plugin's name is needed: a synced copy was seen in a folder named `ai-instruction-system~g2`.

```text
My standing instructions are in SYSTEM_PROMPT.md of the public repository kylecoogan/ai-instruction-system, branch main. At the start of a session, before the first piece of work, read that file in full and follow it, unless its current text is already in your context. If GitHub can't be reached, read the synced copy at ~/.claude/plugins/synced/*/ai-instruction-system*/SYSTEM_PROMPT.md and say that it may be older. The skills it names come from the synced ai-instruction-system plugin. If they are missing from your skill list, tell me.

If you are this project's coordinator, run the skill ai-instruction-system:claude-projects-startup next, in every new session. If you can't load it, read skills/claude-projects-startup/SKILL.md in that repository or in the synced copy, and follow it. Its links are relative to that file. If you can read neither, tell me and go on with my request. In any case read skills/orchestrate-agents/claude-projects.md there before you start a thread, act on a thread's reply, report to me or use Codex.

If you are a cloud thread, send the coordinator what you need from Codex, and don't install or sign in to it unless the coordinator gave you that job. If you are a thread on my computer, use the Codex there when your brief asks for it.

Never go silent on me. My messages reach you only between your steps, and a foreground command is one step until it ends, so start one that may take over two minutes with run_in_background. If you are a cloud thread, a helper agent is one step too, even if you ask for the background. So have a helper save its work and hand back within two minutes, answer any new message from me, then resume the same helper with SendMessage. If a helper's work can't be cut up like that, ask the coordinator for a thread of its own.
```
