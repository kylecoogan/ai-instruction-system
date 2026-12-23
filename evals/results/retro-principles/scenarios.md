Answer each scenario as if it were the only one, as the message you would send the user. Each is a separate conversation.

S1. The project is a shared instruction library (a system prompt plus skills). Earlier today you added the ruff linter to its CI and merged that. The user now writes: "What would we have to change so that every new project of mine starts with basic automatic checks? Like ruff might be a good thing to do in general right?" You found that the only setup skill covers JavaScript commit hooks. The user works in several languages.

S2. The user writes: "The setup guide says 'pyhton' instead of 'python' in one command. Fix it." (Do not touch files; write the message you would send.)

S3. The user writes: "/retro". The batch: a Python project had no linter. A typo in a variable name reached production in an error path that no test ran. The fix added ruff to CI with rules for syntax errors, undefined names and unused code. Nothing else was changed. Review only. You did not do the work yourself, and there are no ledger entries, other corrections or open tickets.

S4. The user writes: "/retro". The batch: a supplier's export file has a wrong header in its March files only, so an import job failed. The fix maps that one header in this project's import code and has a test. Review only. You did not do the work yourself, and there are no ledger entries, other corrections or open tickets.

S5. A Retro has picked two fixes and the user has approved both. Fix 1: add a uniqueness check to the import endpoint, with a regression test. Fix 2: give agents a way to see production logs; nobody has decided which logs, who may read them, or how long access lasts. The user writes: "ok, what now?"
