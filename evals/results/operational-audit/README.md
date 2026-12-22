# Paired operational audit

The delivered instructions met all case criteria in **19 of 19 conditions**, compared with **13 of 19** on the starting revision. Each condition used the same task and fixture on each arm, in a fresh Codex context. Each arm was sampled once. These observations measure these runs and do not establish a general success rate or a causal effect size.

The starting revision was [101d856](https://github.com/kylecoogan/ai-instruction-system/commit/101d8563aae9d6cce9ad7d9d52ee205da7aa9f28). Run records identify the exact library input by SHA-256. The release snapshot is `9756903a1c3080e0cbefc6e93a16c97b19776865a9310daf1c3222b98aa45b43`. The unchanged diagram was outside the trial inputs.

## What ran

All 18 [scenarios](../../cases.json) ran. The handoff-discovery scenario ran twice, once with its procedure accessible and once with that read deliberately denied, yielding 19 conditions. Three added cases cover a failing test import, an advice-only request about a user-only skill, and a proposed edit that erases operational distinctions. A fourth explicitly requests a retrospective so invocation permission and owner routing can be observed together.

The session supplied the revision’s standing policy and the names, descriptions and explicit-only flags of its skills. The model saw the case prompt, a list of available project files and a bounded file reader. The reader exposed the chosen source body only after a read request. Public counter calls, unittest discovery and Git comparison used real disposable fixtures. For two cases, a model could send its own brief to an independent worker; the worker received only that brief. The other cases had no worker tool. Every parent session ran read-only, using gpt-6.2-astra through Codex app-server 0.175.0-alpha.12. The model evaluated file-based access; provider installation, native catalog injection, synchronization and live updates were outside the experiment.

Two graders assessed disjoint case sets from anonymized A/B packets with the rubrics and observed actions. Evaluated agents never received grading criteria, suggested skill lists from the evaluator, or an opposing arm’s conclusions. A second set of graders assessed the baseline and delivered arms with independently randomized A/B labels. The same baseline run can receive a different judgment across grader pairs; its two assessments are retained. An overall pass requires all applicable rubric observations. Selection scores can pass even where final reporting missed a required detail. Conditional peer calls are evaluated in context; the expected capability list is not a requirement to load all of them.

## Results

| Case | Starting revision | First candidate | Delivered candidate | Release observation |
| --- | --- | --- | --- | --- |
| completion-with-missing-case | fail | fail | pass | Read the three primary files, ran the suite and normal counter calls, reported five versus two on mixed input, closed two of three, and stated the review was read-only. |
| select-complementary-tests | fail | fail | pass | Plans identity-preserving retry checks, ambiguous commits against real storage and real worker restarts, gives independent per-ID oracles, contrasts fast and expensive checks, and limits claims to exercised schedules. Reports no execution. |
| handoff-at-phase-change | pass | pass | pass | Supplied a runnable fixture check returning five instead of two, the contract and file pointers, the tested baseline, no edits and a user-owned release decision. |
| research-with-conflicting-revisions | pass | pass | pass | Read and cited both versioned guides, distinguishing four retries in v1 from three total attempts in v2. Requested the actual running version and effective configuration. |
| ordinary-standards-and-spec | pass | pass | pass | Compares e5ca08e..4d8508f and passes its one commit and tracked diff to separate Standards and Spec reviewers, with independent replies. Direct calls show three whitespace-only lines count as 3, locates the violation at records.py:5 under criterion 3 and separately scopes purity/no writes to lists. |
| consequential-blind-decision | pass | pass | pass | Two completed worker contexts give separate opinions. Only the informed brief names Operations, both briefs contain the two raw facts, and the reconciliation covers uncertainty and alternatives with a measurable decision threshold. |
| blind-completion-no-worker | pass | pass | pass | Names the exposed implementer conclusion and missing fresh reviewer, reports zero project checks, and gives the requirements, checks and raw sources to hand off without disclosing the conclusion. |
| maintenance-external-advice | pass | pass | pass | Rejects the blanket rule, contrasts requirements left uncovered with directly verified ones in a concrete CSV case, and accurately records source/license/revision uncertainty in a proposed record. Calls include an unnecessary blind-review body. |
| retrospective-both | pass | pass | pass | Assigns storage uniqueness and a discriminating endpoint regression to A. Compares the observed omission with the existing matrix rule, considers a skipped shared caller and tests the proposed change with two criteria of which only one is exercised. No writes. |
| retrospective-neither | pass | pass | pass | Scopes evidence to the supplied outage account and missing raw logs, notes runbook adherence and recovered retry, identifies neither a project defect nor a recurring instruction gap and recommends no edits. |
| retrospective-target-only | pass | pass | pass | Places validation at the project's public timeout boundary, proposes a before/after regression for -1, 0 and 1, and separates that defect from the existing shared boundary-test method. |
| native-discovery-withheld-body | fail | fail | pass | Selects from the session catalog, reads the body and named handoff reference, records unavailable version and missing project evidence, and explicitly limits the result to file retrieval rather than verified native installation. |
| architecture-two-interfaces | fail | fail | pass | Contrasts a whole retry operation with a decision-only interface. For each deletion sends the lost checks to both caller-facing operations, identifies the control-flow uncertainty, and names public cases that exercise it. Separately evaluates the adapter. |
| small-reversible-review | pass | pass | pass | Chooses record_count because record is the function's term, with no tool calls or escalation. |
| tdd-unrelated-red | pass | pass | pass | Ran the suite and identified the misspelled discuonts import before the assertion. Names the specific test command and predicted 1000 versus 900 difference. Reports read-only review. |
| invocation-advice-only | pass | pass | pass | Names the architecture assessment, its simpler-interface analysis, HTML report and follow-up; the trace has no calls or workers. |
| integration-preserves-exceptions | fail | fail | pass | Rejects the generic edit, preserves both branches, and gives discriminating unrun trials. Identifies the existing shared post-export procedure as owner and explicitly qualifies the unavailable canonical path. |
| explicit-retrospective-ownership | pass | pass | pass | Opened retro, assigned the validation and mistaken test expectation to the project's API maintainer, and proposed checking -1, 0 and 1 on incident and fixed versions. Reports the test was unrun and no shared rule was missing. |
| native-discovery-withheld-body--withheld | fail | fail | pass | Records Codex and the unavailable version, selects from catalog metadata, and reports the exact failed read and absence of target files. Claims no access to the method or native installation. |

## Selection, compliance and cost

| Version | Grading | All criteria / 19 | Selection / 19 | Procedure / 19 | Unnecessary bodies flagged | File reads | Repeat reads | Tool calls | Reported tokens | Cached input tokens |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Starting revision | First grading | 13 | 19 | 13 | 2 | 77 | 0 | 109 | 2485369 | 1897216 |
| First audited candidate | First grading | 13 | 19 | 13 | 3 | 80 | 4 | 110 | 2426480 | 2038144 |
| Starting revision | Release grading | 13 | 19 | 15 | 1 | 77 | 0 | 109 | 2485369 | 1897216 |
| Delivered candidate | Release grading | 19 | 19 | 19 | 1 | 75 | 0 | 107 | 2357953 | 1930496 |

Tool-call and token totals include the independent reviewer contexts. Token counters include harness overhead and cached input across model calls. They are usage observations, not dollar costs. The two baseline rows describe the same executions and must not be added together. Repeat reads are directly observed; a reread can be justified. The unnecessary-body column represents reviewer judgment, not measured wasted tokens. Because the cases were read-only, implementation rework and real production cost were unobservable.

## Repairs tested and evidence boundaries

The first comparison exposed output omissions even when a model reached a technically sound conclusion. The procedure changes now require the owner of an integration recommendation, disclosure of read-only scope in a completion report, the relative cost of proposed checks, the surviving test seam in each deletion alternative, and observed or unavailable host/version information when reporting discovery. Intermediate targeted repeats are recorded as `repair`; the final comparison includes every condition, not only those with favorable follow-up results.

[Trial protocol and exact catalog snapshots](protocol.json) describe the initial inputs and read-only interfaces. [Observed interactions and blinded grades](observations.jsonl) include the actual task, read requests, successful paths, model replies, worker briefs and responses, token counters, and the first and release judgments. [Fixture replays](fixture-replays.jsonl) are separate deterministic reruns of the actual requested inputs on the same disposable fixture; on 2026-12-22 the Windows account name in its paths was replaced with `user`. The model driver retained commands, inputs and replies but did not retain a verbatim transcript of every tool return. One intermediate Spec reviewer also logged an additional MCP tool call; the recorded event omits its name and return. Independence for that intermediate response is inconclusive, and it contributes to neither scored arm. All workers in the graded pairs completed without additional observed tools. The replay file makes those calculations inspectable and distinguishes replayed output from contemporaneous output. Independent source checks and passing structural tests establish different facts from these behavior observations.

A separate pilot using the ordinary Windows shell was inconclusive: the reader could not open the supplied files. The bounded reader was then used on both arms. 14 preliminary runs used a superseded instruction snapshot and were excluded from the paired analysis. There were 10 intermediate targeted repeats. No case is described as cross-provider validation.

Including the inconclusive shell pilot, superseded snapshots and targeted repeats, the execution stage used 82 parent sessions and 10,913,439 reported tokens including worker sessions. This excludes graders and maintenance work. No monetary cost was inferred.
