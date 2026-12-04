# Operational requirements audit

The owner supplied a reconstructed design baseline for the review of `101d8563aae9d6cce9ad7d9d52ee205da7aa9f28`. The [baseline](design-baseline.md) preserves the supplied architecture, consolidation, operational and retrospective sections. These files are maintenance evidence. Runtime instructions live in [the standing policy](../../SYSTEM_PROMPT.md) and [native skill procedures](../../skills/).

## Findings by obligation

| Review | Distinct obligations | What it covers |
| --- | ---: | --- |
| [Architecture and maintenance](architecture.md) | 56 | Native routing, library and project ownership, consolidation, integration and feedback |
| [Engineering and verification](foundations.md) | 148 | Guardrails, interfaces, domain language, ADRs, planning, completion, TDD, method selection and debugging |
| [Review and working practices](practices.md) | 113 | Independent review, prototypes, production, context, research, coordination, documentation and teaching |

The 317 rows classify 277 obligations as preserved, 34 as weakened, four as contradictory, one as missing and one as duplicated at the starting revision. Some preserved rows also note a retrieval or evidence improvement. A line with several distinct obligations has several rows. Each row gives the trigger or path to the operative owner and the evidence for the judgment. The matrices establish what the text requires. Actual model compliance is evaluated separately.

The [pinned-source review](upstream-decisions.md) compares the 40 original capabilities and identifies all 27 files that lacked a direct destination. The [capability decision](../adr/0001-native-capabilities.md) retains verification with method selection, context with workflow and transfer modes, research with evidence appraisal, documentation with the selected library-doc procedures, and grilling with the former wrapper. Blind review and code review still require different inputs. Execution retrospectives and instruction integration still have different decision rights.

## What the offline checks reject

- **Invocation mismatch.** The frontmatter and the native policy must agree in either direction. The twelve capabilities that were explicitly user-only at the starting revision have a regression check for accidentally deleting both restrictions. Deliberate contract changes need a reviewed change to that fixture.
- **Peer and resource failures.** Use a relative Markdown link to the canonical entry point for an operative peer call. The validator rejects stale or mismatched targets, common unlinked imperative forms, nested skill entries and resources unreachable even through other resources. It checks the required direct links from merged owners separately, so moving the only pointer into an unrelated skill fails. Examples, domain terms and ordinary prose still need human review.
- **Trace or source loss.** Removing one obligation from a compound line, substituting an attribution file for its procedural owner, or dropping an excluded upstream file from the semantic review fails validation. All 120 archived source identities are protected. Comparing the ongoing register to a base commit rejects deleting, rewriting or reordering an earlier review while permitting additions.
- **Behavioral evidence.** Literal completion and blind-review wording still have regression checks. The paired trials separately test whether an agent with those words actually checks a boundary input, isolates the blind brief, follows a conditional reference, or reports a blocked observation.

## Maintaining the audit

Use the original source line and the distinct obligation as the identity of each trace entry. The offline validator checks the frozen baseline and clause fingerprint, the starting assessment, that a route reaches an existing operative owner, and that source exclusions still have review records. Changing a route or its evidence does not require changing the fingerprint. When new authoritative evidence changes the baseline, retain the previous revision, review the decomposition with a second reader and update the two SHA-256 identities in [the checker](../../scripts/audit_trace.py). A matching fingerprint does not certify the assessment.

[Paired behavioral results](../../evals/results/operational-audit/README.md) · [Behavioral evaluation procedure](../../evals/README.md) · [Source and license history](../../provenance/README.md)
