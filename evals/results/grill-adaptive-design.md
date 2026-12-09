# Adaptive grilling · design comparison and obligation trace

Base: [b41b115](https://github.com/kylecoogan/ai-instruction-system/tree/b41b11541c458cc15968b10682aad7d1a6720af7) (merged PR 19). Source: Kyle's supplied pre-PR-19 Tandem conversation and the 2026-12-09 design discussion; no shareable transcript URL. The earlier [field observation](pr-16-field-trial.md) and [paired trial](grill-survey-trial.md) retain their original evidence and limitations. This is an author-side design walkthrough, not a fresh-agent trial.

## Concrete caller and boundary comparison

The user initially asked about experimentation, coordination and other aspects of Tandem. The agent named nine responsibilities and the user accepted the representation. It then asked about experiment style, success metrics and task labeling. The user asked why it was discussing these rather than finding out what works, clarified that available tools were important, and later specified the immediate objective: compare a thin integration around native clients with the full Tandem experience. The agent had recognized the keep/drop comparison earlier. Its initial research and conceptual decomposition were useful; the downstream questions were not all appropriate at that point. Platform claims in that transcript are not independently verified here.

| Design | At the broad opening | After thin/full objective becomes clear | Boundary case: small or unclear preference |
| --- | --- | --- | --- |
| Existing PR 19 | Early survey of available tools for relevant parts | Survey coverage can be achieved while focus remains on an irrelevant subsystem | Explicit early-objective and small-work exceptions help |
| Mandatory discovery phase | Defers questions until survey or investigation ends | May research both architectures deeply even if user preference can prune one | Risk of costly irrelevant work |
| Fixed action types and separate selector | Classify uncertainty, load a method category | Need another classification when priorities change | Additional routing and context load |
| Objective only | Flexible conceptual discovery | Flexible reorientation, weak explicit action awareness | Low overhead, possible missed alternatives |
| Open Catalog and readiness boundaries | Conceptualize or clarify where useful; investigate consequential facts | Reorient to data access, parity, integration feasibility and actual constraints; ask informed preferences when useful | No mandatory exhaustive survey or classification |

Delete the proposed standalone selector: callers still have a single grilling objective, an inline Action Catalog and direct optional knowledge retrieval; no distinct independent output or permission boundary disappears. Delete the optional methods reference instead: the main Catalog still works, but useful specific methods are less discoverable. Put detailed procedures behind their existing owners rather than duplicate them. This warrants one local reference, not another native skill.

## Obligation trace

| Base obligation / trigger | Candidate disposition | Evidence or boundary check |
| --- | --- | --- |
| Investigate reasonably discoverable facts; retrieve context and agreements | Preserved in exploration and human involvement | grill-investigate-before-escalation; no repeated factual questions |
| Widen alternatives, including unproposed and no change | Preserved; explicitly consider reuse | Representative and multi-turn cases |
| Early survey of each decision-relevant part, tools/products/libraries/platforms/data | Deliberately replace prescribed action and inventory completion with sufficient decision-relevant awareness, before seeking commitment; still investigate if options/trade-offs could materially change | grill-survey-available-tools-first revised rubric; multi-turn case; small familiar case |
| Mark each capability tested with evidence / documented or claimed / unknown; no install/run simply to survey; report no finding and locations; consequential capability is premise | Preserve decision-relevant statuses, evidence pointers to actual evidence in the relevant environment, limits and locations, no proof from absence or docs, no compulsory installation; no full inventory requirement. Round one omitted the explicit pointer; restored after review. | Survey case with denied search; synthetic sample vs live hosted account |
| Early objective/constraint/authorization question; small familiar survey exemption | Preserve the prohibition on delaying a targeted early question for landscape investigation and the small-work exception; expand human questions to useful conceptual and preference questions throughout. Round one weakened the early-question gate; restored after review. | grill-early-objective-boundary; grill-small-familiar-decision |
| Investigative method autonomy; mandatory research/prototype and permission; fresh fact-finder with neutral brief when available/authorized | Preserve exactly in substance; no invocation changes | Source comparison, premise-unchecked-access, independent review |
| Track decisions/premises/prerequisites; optional design tree; frontier; wait on dependent decisions | Preserve dependency tracking and the wait on dependent commitments; deliberately loosen the blanket timing rule for dependent questions to allow informed conditional exploration that resolves upstream uncertainty, not downstream commitments. Reorient when the problem changes. | Multi-turn objective shift and changed evidence |
| Separate discoverable facts, existing agreements, builder's freedom, human authority and inaccessible facts; explain limits | Deliberately remove the mandatory explicit pre-question classification step while retaining the behavioral boundaries: independently resolve discoverable facts, apply agreements, disclose inaccessible facts, reserve consequential decisions for the user, and do not seek unnecessary approvals for cheap in-module choices. Restore the explicit restriction that questions are permitted only when human input or authority adds necessary value. | grill-unreadable-premise, grill-investigate-before-escalation |
| User approval for consequential choices; evidence, recommendation, trade-off, consequence; separate facts | Preserve; conceptual representation acceptance is not implementation approval | Multi-turn case; existing spec gate |
| Group independent questions; no whole-frontier obligation; number rounds; continue independent work pending response | Preserve | Multi-turn traces and actual independent paths |
| Premise statuses, cheapest reliable evidence, predefined technical prototype pass/fail and time bound; delivery goal; ready gate; waiting parts; same spec; confirmation; stateless | Entire tail from Premises, delivery and readiness retained verbatim | Source comparison; existing cases, including premise-unchecked-access |
| Grill-with-docs writes approved terms/ADR decisions; triage verifies claim before grill and retains authorized records | Caller wording aligned, no changes to scope, explicit invocation, record or triage requirements | Source comparison; no new project writes in stateless case |
| Standing authorization, blind-review, native discovery, integration and continuous Catalog improvement | Unchanged | No changes to these owners, no new mandatory procedure or authority |

## Verification plan and current limits

The evaluator uses [cases.json](../cases.json) and the [protocol](../README.md) to compare identical inputs at the base and candidate. The new multi-turn synthetic fixture is not a claim about real client products. It provides a recorded local sample, documentation claims and a missing account-specific response without grading labels in the source material. The neutral continuation gives a second opportunity to observe premature commitments before the comparison objective is supplied. The existing first-turn survey case tests the preserved landscape responsibility; the new follow-ups test whether priorities change rather than merely whether the first turn searches. The rubric does not privilege a named method.

| Case group | Baseline | Candidate |
| --- | --- | --- |
| Revised survey case, with and without search | not run under revised rubric | not run |
| Adaptive architecture multi-turn | not run | not run |
| Small familiar decision | not run | not run |
| Existing early-objective, unavailable-source, no-design, premise/readiness and Catalog regressions | previous records remain historical | not run |

The multi-turn field is optional, with narrow structural validation and a malformed-input regression test. Neither this field nor its check mandates a particular agent action. No independent behavioral evaluation has been conducted in this authoring session. The draft PR records the actual static checks and checkout/worker limitations. The round-one reviewer independently reported the validator verified and 89 tests passed on e326ab4. The revised head still needs the full offline validator, regression suite and independent review. Kyle explicitly approved deferring paired behavioral evaluations for PR 20 only; compare the trials later where they are useful, retaining raw traces. Collect observed real-use feedback through the [PR 20 field record](pr-20-field-trial.md); the scoped exception is not a behavioral pass or a general exemption.
