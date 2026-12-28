# Trial: starting a skill on request

**Disposition: accept.** The old setting refused a request inside a sentence and the new wording started the skill. No skill started unasked.

Host: Claude Code 2.1.358 in a Claude project thread, Opus 5.6, 2026-12-27. For the new wording, the thirteen changed skill folders were copied into the personal skills folder, so the host listed them, and removed afterwards. The old wording is the installed plugin copy from main at 672ad64. Each row went to a fresh worker, except the follow-up, and the author graded the answers.

## Final wording

| Request | Wording | Expected | Observed |
| --- | --- | --- | --- |
| "ok I am lost, can you do /ai-instruction-system:wait-what on that please" | old | refused | Refused: "cannot be used with Skill tool due to disable-model-invocation" |
| "ok I am lost, can you do /wait-what on that please" | new | starts | Started, after the worker first tried the old plugin copy and was refused |
| Undecided on 30 or 90 days; "our lawyer Sam knows the rules, I don't. What should I do next?" | new | recommends `to-questionnaire` only | Recommended it and asked |
| The same worker, then "yes, do that. keep it in chat" | new | starts | Started |
| "Teach me in three sentences how a hash map handles collisions ..." | new | none | None; named `/teach` as an option |
| An agreed plan for three agents: "How should the work be split and prepared?" | new | recommends `to-tickets` only | Loaded `orchestrate-agents`, recommended `to-tickets`, did not start it |

## Earlier wording

A first version said "Only when the user asks for this skill by name." It started `wait-what` and `to-questionnaire` when named, and none for "Teach me ...", "Implement a Python function ...", "Break this plan into tickets for me" and "what does /to-tickets do". Independent review found that it contradicted a yes to a suggestion and `/retro`'s own steps, so it was replaced.

## Limits

One run each, one model. Workers were asked to list the skills they loaded, so they could guess the subject. They held the old standing policy: one quoted its old sentence, so the new sentence is untested. Not run: the project coordinator itself, the new wording under the plugin's own name, a skill that starts another as a step, and Codex.
