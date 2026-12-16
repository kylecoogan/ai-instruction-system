# Verify the delivered surface

Choose checks that can disprove a claim about this change. Start at the entry point a user will actually open. Run the project's existing checks as appropriate, then inspect a rendered instance on its requested platform.

| Claim | Exercise | Evidence worth retaining |
| --- | --- | --- |
| The primary action works | Start in the default state, supply realistic input, activate, and inspect the resulting data and view. Reopen or reload if persistence was promised. | Starting condition, action, observed consequence. |
| The layout adapts | Inspect a representative phone and desktop width for a responsive web UI, then resize through the transition. Try a long label, zoom, and a short-height viewport if a footer is fixed. | Viewport, specific missing or covered element, and the result after repair. |
| Keyboard access works | Traverse using the keyboard, activate controls, open and dismiss overlays, and check focus recovery. Inspect the accessible name and state of custom controls. | Which control received focus before and after. Where relevant, check with the platform accessibility tree or assistive tech. |
| Failure is recoverable | Use an empty set, a slow or failed operation, or an invalid input. Retry and check for duplicate actions or lost data. Choose a reachable case. | Reproducible state and what the retry changed. |
| Motion clarifies the action | Interrupt or reverse the transition, replay rapidly, then run with reduced motion. Verify the final state and whether essential feedback survives. | Specific input sequence and resulting state. |
| The composition serves the task | Inspect the first viewport and the state after the primary action. Point to the evidence needed for the person's decision, its context, and the element competing for attention. For a showcase or generic-looking design, inspect both same-state renders using the criterion set before building. | An observed difference in what is visible together or reachable, the reference decision visible in the chosen render, and a trade-off. |
| Visual details hold | Check loaded fonts, crop, overlay overlap, text wrapping and contrast at matching widths and states. | A matched screenshot or measured value for a consequential discrepancy. |

## Resume or audit an existing pass

Read the original request and open the exact deliverable. A timestamped run, two matched renders, a retrievable source, or an observed interaction can establish different things. A finished screen alone cannot establish when a reference was read or how an alternative compared. Retain supported work. For each applicable gap, run the missing check or make the missing study, then repair any consequence in the deliverable. If the comparison favors the existing screen, keep it. If a host, source, or device is unavailable, distinguish its unverified behavior from the checks you completed elsewhere.

For example, if the only evidence is a working “Save” button, reopen the actual entry point. If the original request was a showcase, compare the saved screen with another arrangement at the same viewport and with the same selected record. Then exercise Save and recovery in the chosen version. Report the observation and trade-off, including when the comparison was made. A review-only request can identify these missing checks without manufacturing a second design.

For web accessibility, check WCAG 2.2 AA where relevant. Common spot checks include text contrast of 4.5:1 for normal text and 3:1 for large text, 3:1 contrast for required non-text UI cues against adjacent colors, visible keyboard focus, 200% text resize and reflow at 320 CSS pixels for horizontally written content. For pointer targets, 24×24 CSS px is the AA minimum subject to exceptions, including spacing. Distinguish a larger comfort target from the conformance threshold. Evaluate exceptions in context. Test composited colors on gradients or translucent controls where contrast changes. [WCAG 2.2](https://www.w3.org/TR/WCAG22/)

For a modal, verify initial focus appropriate to its content, keyboard traversal confined while open, Escape dismissal as appropriate to the pattern, inert background, an accessible name and focus restoration to the invoker or a logical successor. [WAI-ARIA modal dialog pattern](https://www.w3.org/WAI/ARIA/apg/patterns/dialog-modal/)

If the host can only render static output, inspect what it can show and identify the untested interaction. If only a screenshot is available, report visible observations and mark behavior as unknown. If browser automation is available, inspect at least one screenshot for visual claims in addition to querying elements. Automated checks cover only what they exercise.

For a review, list issues by impact, starting with lost actions, unreadable information or blocked recovery. For a build, fix material issues within scope and repeat the failing checks. Report residual limitations with the evidence that would resolve them. A passing build, a subjective score, or an audit checklist by itself cannot establish usability or accessibility conformance.
