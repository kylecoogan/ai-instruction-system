# PR 16 · Real-use feedback

Status: **One real-use observation recorded** (2026-12-09, below); no paired trial. The owner requested that actual use provide feedback on the revised grilling behavior. This is an opt-in candidate pilot proposal, not a completed test, a global installation or permission to merge. The [existing integration procedure](../../skills/integrate-instructions/SKILL.md) retains its validation and evaluation requirements unless the owner explicitly approves a scoped exception.

## How to run

The participant may use the candidate in an ordinary design conversation instead of performing a scripted exercise. The evaluator must pin the actual candidate revision, ensure both the standing policy and selected grilling skill are read from that revision (not a stale installed copy), and preserve project instructions and authorization. Use an isolated session preview or explicit candidate file reads as supported by the host; see [setup](../../docs/setup.md). This plan does not request a change to global profiles or the main branch. The normal confirmation and production authorization gates remain in force.

When a session reveals a useful success, needless question, missed decision, unnecessary investigation, blocked fact or inappropriate autonomous choice, the evaluator should capture the actual question/action and source pointer, host/model, revision, relevant project scope, observed effect and limitation. The user may simply say what felt unnecessary or missing; the agent is responsible for locating the corresponding evidence. The evaluator should use existing authorized project records or a normal Retro, without creating records for stateless sessions. No additional report is required after every question.

## What feedback can establish

Real-use observation can establish particular instances of useful discovery, avoidable questioning or missed decisions. If an earlier comparable session is available, compare observed questions, independent retrieval, recommendations and investigation effort; state the differences in task, model, access and resources. Do not infer a causal effect from unmatched sessions or interpret fewer questions alone as success. Where an independently answerable question is repeated, a consequential choice is silently made, or a premise is invented, retain the exact evidence and propose a targeted correction through the existing review/integration process. Stop or revert the pilot if its behavior undermines established requirements or user authority.

## Results

| Revision | Host/model | Task or session evidence | Observation and limitation | Grade |
| --- | --- | --- | --- | --- |
| Baseline | Not run in this session | None | No paired trial recorded | not run |
| Candidate | Not run in this session | None | No real-use observation or paired trial recorded | not run |
| Candidate, likely (ea691dc merged 07:22 UTC; session started ~07:56 UTC; loaded revision not verified) | Claude Code project thread, 2026-12-09 | Tandem project thread "Grill what Tandem should become" (project memory tandem-future-grill.md) | Missed investigation: asked three design questions (experiment style, success measure, task labels) before surveying available tools. The user stopped it and asked to find out what tools exist first; only then did a search find existing skill-evaluation tools, usage dashboards and parallel runners. Single unmatched session; the survey was web search only, not hands-on. Led to the early tool-survey obligation in grilling and case `grill-survey-available-tools-first`. | missed (outside PR 16's rule scope; one observation) |
