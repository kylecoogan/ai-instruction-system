# Adapt layout and data to real content

Choose breakpoints where the content relationship fails. A wide split view might become a single detail with a reliable return to the same filtered row. A container query can change a control based on available local space. Preserve the task when the same panel occupies a narrow sidebar on a large desktop.

**System coverage.** Build a matrix of control states and sizes. Tokens capture repeated design decisions. Variants represent meaningful differences. Inspect combined states such as selected plus disabled or invalid plus pending. Check that sticky headers and frozen columns leave a usable viewport when zoomed.

**Data tasks.** Use aligned position on a common scale for precise comparisons. Small multiples can separate series while preserving that scale. Direct labels reduce legend lookups. Brushing and linking should identify the same record across views. Explain changes of unit, denominator or aggregation under semantic zoom. Distinguish missing data from zero.

**Probe.** Test an outlier, an empty cohort, ties, uncertain values and a filtered selection no longer visible. Verify the displayed total against the underlying records and trace the same task at both widths.

If a narrow layout separates the detail from the results, open [`navigation`](navigation.md) to design a return path that preserves filters, selection and position.
