# 0007 · Explicit instructional semantics and continuous learning

**Proposed, revised after PR review** (2026-12-08; Kyle approved the recommended revision direction and requested prototypes and proposals; no authorization to merge or distribute). Baseline [1cfbaa7](https://github.com/kylecoogan/ai-instruction-system/tree/1cfbaa7044fe1925c3d98945e8bc7411dedde1b3); first draft [c07d273](https://github.com/kylecoogan/ai-instruction-system/commit/c07d273da8b28dbb78cca757e4ae75b572f34485); [review](https://github.com/kylecoogan/ai-instruction-system/pull/16#issuecomment-7538042498).

## Problem and source

Kyle's initiating request: "I feel like it doesn’t do enough work before asking me questions. Like it’ll ask questions that could be answered by it just investigating". The request came from the design conversation; no shareable transcript URL is available. The prior grill requires premise checks but opens with relentless interviewing and asks the whole frontier. The broader design problem is to communicate instructional authority and objectives while avoiding unnecessary method constraints, and retain discoveries without automatically creating new obligations.

## Proposed decisions after prototype

1. Standing policy retains one complex, runtime-relevant Catalog definition, explicit label designation and a conditional pointer to the remaining 13 definitions. Ordinary language is sufficient for simple instructions. The long authoring reference is required for reusable, complex or restrictive instructional design, not every routine worker brief. The canonical declaration obligation resides in standing policy; the [authoring reference](../../skills/writing-for-agents/EXPLICIT-INSTRUCTIONAL-SEMANTICS.md) explains how to apply it.
2. [grilling](../../skills/grilling/SKILL.md) is the first application. It requires independent resolution of reasonably discoverable facts before asking, permits early human-owned objective/authority questions, and retains user approval of consequential decisions, premise evidence, independent investigation, delivery goal, waiting parts, stateless mode and shared-understanding gate. It no longer requires asking the whole frontier; questions may be grouped by dependency and expected value. The design tree represents dependencies, not a mandatory method-selection algorithm. Existing agreements remain binding.
3. [improve-catalog](../../skills/improve-catalog/SKILL.md) remains independently discoverable for naturally encountered omissions. It assesses and retains; it does not build or publish. A proposal goes to [integrate-instructions](../../skills/integrate-instructions/SKILL.md) when authorized, or through the existing Retro Share step later. No reverse procedural call remains. Existing target-project record ownership and authorization survive; a stateless request leaves no records. No unrelated catalog search or immediate integration is required.
4. The [behavioral cases](../../evals/README.md) compare identical inputs on baseline and candidate. Grilling has a real CLI fixture with discoverable facts and open product decisions. Catalog tests include a neutral discovery, a represented-method near miss and an order perturbation. Structural and fixture checks are not model trials.

## Alternatives and prototype observations

The source-text variants were constructed from the same baseline with the same revised standing obligations and different vocabulary placements. Byte and whitespace-separated word counts are mechanical observations, not tokenizer measurements.

| Variant | Bytes | Words | Trade-off |
| --- | ---: | ---: | --- |
| Main baseline | 10083 | 1219 | No shared semantic convention |
| First PR draft | 14753 | 1803 | All 14 definitions always loaded plus duplicated pointers |
| Full inline (deduplicated) | 14099 | 1740 | All definitions instantly available; high recurring context |
| Reference-only | 11441 | 1391 | Lowest standing size; even common Catalog interpretation needs retrieval |
| Hybrid (proposed) | 11808 | 1436 | Common runtime semantics local, uncommon labels retrieved directly |

The round-two hybrid prototype was 17.1% larger than baseline and 20.0% smaller than the first draft. Round-three declarative wording compression yields 11,731 bytes (1,422 words), retaining the same vocabulary placement and authority. Reference-only would be preferable if retrieval is reliably cheap and agents rarely interpret labels. The hybrid is proposed because the Catalog meaning is needed while executing skills, not only authoring them; missing the definition could recreate unintended method restrictions. This is a design rationale, not an observed model advantage. Frequency and token costs remain unmeasured. Reopen if measured usage or missed retrieval favors another split.

Grilling alternatives: retaining the whole-frontier interview leaves the original escalation incentive; a mandatory exhaustive discovery phase could waste usage where one early preference unlocks work. Investigation-first with a proportional human-question gate preserves early high-value questions and consequential approval. The earlier author reported passing public projection/filtering and empty-store fixture tests; this does not establish agent behavior. An intended exchange is to discover JSONL, existing filters and the private-field rule, then ask about export audience/format or filter scope. That exchange is a design walkthrough, not an observed agent transcript.

## Relationship to prior decisions

[ADR 0002](0002-retro-process.md) rejected the old auto-triggered improve-agent-environment option because it retained circular handoffs and scattered improvement responsibilities. The newly requested distinct lightweight Catalog discovery-retention caller changes the scope assumption of that decision. The circularity and Retro-does-not-build constraints remain valid. The new trigger is limited to naturally encountered Catalog omissions; assessment may be deferred and produces a proposal, not an automatic fix. Canonical integration owns implementation; Retro's Share step includes relevant retained proposals from existing project memory or handoffs without a recursive call. This is a proposed refinement of scope, not evidence that the old rejected design was superior.

[ADR 0003](0003-grill-before-spec.md), [ADR 0004](0004-premises-and-delivery-goal.md) and [ADR 0005](0005-waiting-parts-in-one-spec.md) retain their consequential decision and premise gates. [ADR 0006](0006-no-big-reworks-without-approval.md) retains its approval boundary. The general learning mechanism does not authorize target-project changes, canonical edits, or new safeguards.

## Consequences and limits

Actual models may still over-question, over-investigate, miss Catalog discoveries or misinterpret labels. Kyle subsequently approved retaining the hybrid and bounded discovery design and requested real-use feedback. The [opt-in field-trial plan](../../evals/results/pr-16-field-trial.md) records how to evaluate actual sessions. Existing integration gates remain in force; a pilot is not a general release or a behavioral pass. An exception to pre-merge paired trials would require an explicitly approved scope and review disposition. No new automatic policy-size gate, ADR similarity gate, or prompt-string leakage gate is introduced; those reviewer suggestions need independent evaluation and approval.
