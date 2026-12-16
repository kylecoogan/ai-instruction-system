# Communicate progress and maintain continuity

Separate acknowledgement from completion. A press can respond immediately while the work is pending. Reserve “Saved” for confirmed persistence. Optimistic UI can show the intended result early when it is reversible, conflicts are manageable and rollback preserves subsequent input. A consequential operation can instead stay visibly pending.

**Progress semantics.** Use determinate progress when the denominator is trustworthy. A skeleton can reserve a known layout. Indeterminate feedback signals ongoing work with unknown duration. Stale-while-revalidate can retain old results if their age is visible and invalid actions are constrained. A failed refresh should leave the last success distinguishable from the new attempt.

**Continuity.** Preserve selection, drafts and scroll anchors by stable object identity rather than row number. Across a modal or route change, restore focus when the origin survives. On deletion, choose the nearest logical successor. Announce important [status changes](https://www.w3.org/WAI/WCAG22/Understanding/status-messages.html) without repeatedly stealing focus.

**Probe.** Reverse the order of two responses and force a retry. The older result must not replace the latest intent. Measure input acknowledgement and settled output separately. Treat the Doherty Threshold as historical vocabulary, not a universal latency target.

If a request times out after a possible save, open [`recovery`](recovery.md) before offering a retry that could repeat the operation.
