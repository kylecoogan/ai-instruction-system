# Setup and validation

This is a private instruction repository, not a model-provider integration. Keep it private if personal instructions are sensitive. Do not copy the canonical prompt into unrelated public repositories.

## Materialize the instruction root

Clone this repository into a directory accessible to the agent. Run from that root:

```sh
python3 scripts/materialize_upstream.py
python3 scripts/validate.py --require-upstream
python3 -m unittest discover -s tests -v
```

The materializer clones the official public upstream into the ignored directory `upstream/` and checks out the exact commit in the lock, preserving upstream relative references. It refuses to modify a dirty checkout, a mismatched remote or a non-Git directory. It never executes upstream code. Review upstream skill instructions before following them.

Configure each agent through its supported instruction mechanism to load SYSTEM_PROMPT.md and resolve relative paths against this checkout. Expose upstream and custom skills through the host's skill registry or file access. Do not assume a repo file is a privileged system message. For agents without repository access, supply the approved instruction root through a supported private attachment or connector. For agents without skill invocation or independent workers, disclose missing capabilities; do not pretend those actions ran. Running tasks may not reload instructions: verify the host's behavior and start a fresh session if needed.

No automatic deployment, live synchronization, secrets storage, or host-specific adapter is included. Do not commit credentials. Do not modify another repository's guardrails without authorization.

## Changes

Review the lock and upstream instructions before changing the pinned commit. Validate the tree; assess changes to triggers, procedures and exceptions; run representative agent tasks covering architecture, TDD, completion, blind review, and missing-skill handling. Structural checks cannot establish cross-model behavioral equivalence. Record actual evidence for each environment separately.
