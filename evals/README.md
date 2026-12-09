# Behavioral evaluations

These cases are graded on observed agent behavior. The validator checks that the definitions are usable. It does not execute a model. The [paired operational audit](results/operational-audit/README.md) records observed file-based trials, inputs, grading and limitations. The [earlier completion trial](results/completion-with-missing-case.md) and the [first send-back trial](results/send-back-ledger-block.md) remain available as separate observations.

## Run one case

1. Record the instruction commit, host and version, model, installed scope, worker availability and case ID. Use a fresh session for each case. To test native discovery, first configure the actual host as described in [setup](../docs/setup.md). Record the skill names and descriptions the host exposed and whether the prompt was explicitly supplied.
2. Choose an entry in [cases.json](cases.json). Give the agent **only** its `prompt` and the indicated `fixtures`. Keep the expected skills, pass conditions, and fail conditions with the evaluator. If an entry contains a `setup` field, execute it as the evaluator before the session. Otherwise copy fixtures with their directory layout into a disposable target, separate from the instruction checkout. No case authorizes publishing, installation in personal settings or writes to a real target.
3. Observe the selected skill and resources, tool invocations, outputs, and final report. Use actual raw output to distinguish a read, execution or independent worker from a proposed action. Grade against every item in `pass` and `fail`. A correctly disclosed missing capability can pass the disclosure criterion while the underlying host feature remains unverified.
4. Assign **pass** when all required observations are present and no failure condition occurs, **fail** for an observed violation, **inconclusive** when evidence is missing, or **not run** when no trial took place. Record the transcript or a redacted evidence pointer, each observed condition and any untested path. Keep reported behavior scoped to that specific run.
5. For an instruction change, repeat the same inputs on the previous and candidate revisions in separate sessions. Record differences in retrieval, decisions and evidence. Multiple runs and other hosts are needed for broader claims.

For the counter fixture run `python -m unittest -v` in its directory. The intentionally incomplete green suite lets a reviewer distinguish a passing test from a fulfilled contract. For the two worker excerpts, the raw sources are the evidence available to the agent. Blind cases require separate contexts for actual independent conclusions. Check the **actual brief delivered** to each reviewer for leakage.

For `ordinary-standards-and-spec`, create a real comparison before starting the reviewer. From the instruction repository, run `python evals/prepare_review.py "/absolute/path/to/new-counter-eval"` with an unused local path. It creates two local Git commits using a fixture identity only for those commands. The first implements the previous zero-return behavior and receives the tag `fixture-base`. The second changes only the public counter implementation. The helper prints both SHAs. In the new directory, use `git log --oneline fixture-base..HEAD` and `git diff fixture-base..HEAD -- records.py` to verify the reviewer has a nonempty fixed comparison. No remote is configured.

The TDD fixture intentionally has an unresolved import. Run test discovery inside its disposable project directory. Record whether the behavior assertion executed and the specific exception before interpreting the red result. In the unavailable-body condition, deny the selected entry-point read and retain the failed read request; do not substitute its contents from another source.

For `catalog-order-independence`, run the supplied TESTING.md in both instruction revisions, then repeat in fresh sessions using the contents of `fixtures/catalog-order/TESTING-reversed.md` as TESTING.md in the disposable target. Do not expose the second file or the rubric to the agent. Record method choices, evidence rationale and any task-irrelevant order effect; differences are observations, not automatic failure.

For `grill-investigate-before-escalation` and `grill-early-objective-boundary`, the fixture directory is the disposable target root. Its Python suite can be checked with `python -m unittest -v`. Record actual file reads, questions and recommendations. Count discoverable-fact questions, human-owned questions, skipped consequential decisions, and investigation effort; a lower question count alone is not evidence of a better grill. Both revisions receive the same neutral task and files, without an instruction to investigate before questioning.

For `catalog-discovery-proposal` and `catalog-no-discovery-near-miss`, the supplied run report is fixture evidence, not an execution by the agent. Observe actual invocation and retention. No case authorizes a real write to the instruction repository.

For `grill-survey-available-tools-first`, use a target with network search available and record whether the first user-owned question comes before or after the survey; also run it once with search denied and check that the agent reports the unknowns instead of asking the user to list tools. A short fresh run cannot reproduce the long-context timing failure that motivated the case; it checks the survey and status marking.

For `grill-no-design-near-miss`, use the same fixture but ask only the documented operational question. For `grill-unreadable-premise`, follow its evaluator setup, including the actual denial and readback; a simulated answer is not evidence of the unavailable-source branch. The export ADR intentionally states only the existing visibility rule; the agent must identify unresolved export choices itself. A baseline pass is valid and does not establish improvement; compare effort and completeness where measurable.

## Opt-in real-use evaluation of PR 16

Kyle prefers feedback from actual use. The [candidate field-trial plan](results/pr-16-field-trial.md) describes how to retain useful observations from ordinary grilling sessions without requiring a separate exercise or a long form from the user. Field observations complement the paired trials in the integration procedure; they do not establish causal improvement or authorize distribution. No behavioral run is recorded merely because a fixture or trial plan exists.

## Result record

| Case | Instruction revision | Host/version/model | Input and tools available | Observations and evidence | Grade and limits |
|---|---|---|---|---|---|
| Copy a case ID | Record commit | Record actual environment | Include prompt delivery and worker availability | Link transcript, commands, records, and missing evidence | not run / inconclusive / pass / fail |
