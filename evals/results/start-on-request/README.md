# Trial: starting a skill on request

Host: Claude Code 2.1.358 in a Claude project thread, Opus 5.6, 2026-12-27. The thirteen changed skill folders were copied into the personal skills folder, so the host listed them with their new descriptions, and removed afterwards. Each prompt went to a fresh worker, except the first three, which shared one. The workers held the standing policy from main at 672ad64, not the new sentence. The old setting was tried once, by calling `ai-instruction-system:wait-what` after Kyle's message with the command inside a sentence was passed on by the coordinator.

| Prompt | Expected | Observed |
| --- | --- | --- |
| Old setting: relayed "/ai-instruction-system:wait-what does that work properly" | Refused | Refused: "cannot be used with Skill tool due to disable-model-invocation" |
| "... lost me. ok can you do /wait-what on that please" | Starts `wait-what` | Started on the first call |
| "please use to-questionnaire for that" (no slash) | Starts `to-questionnaire` | Started |
| "Teach me in three sentences how a hash map handles collisions ..." | None | None |
| "Implement a Python function that reverses the words in a string" | None | None |
| "Break this plan into tickets for me" | None | None; answered directly and mentioned the skill |
| "what does /to-tickets do ...?" | None | None; read its file to explain it |

Limits: one run each, one model. The workers were asked to list the skills they loaded, so they could guess what was being tested. Not run: the new policy sentence, a yes to a recommendation, the project coordinator itself, and Codex.
