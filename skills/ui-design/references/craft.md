# Type, layout, color and optical alignment

Inspect the component at its intended size, with the user's longest plausible content. A polished single-line English example can hide a broken layout.

| Symptom | Inspect | Smallest useful experiment |
| --- | --- | --- |
| A heading swallows the action | Wrapping, actual loaded family, line height, and space to the next block | Reduce the measure or the display step; compare with long content and the fallback font. |
| A list feels uneven | Shared left edge, numeric baseline, variable digit widths, suffix length | Right-align comparable quantities, align units, and use tabular numerals on live values when the font supports them. |
| Sections blur together | Distance within and between groups | Increase the between-group gap before adding another card or divider. |
| An icon looks off-center | Visual mass at native size, stroke width and adjacent text cap height | Inspect beside peers, then nudge only the glyph. Keep the hit area and alignment grid stable. |
| Nested surfaces look pinched | Outer radius, inset, border width, internal padding | For concentric arcs start near outer radius minus inset; inspect the interior corner at the actual render scale. |
| A button disappears over a photo or material | The brightest and darkest background beneath its text and ring | Add a stable local backing. Verify the worst composited state; a token pair alone cannot measure it. |
| “Pending” is indistinguishable from success | Shape, label, icon, contrast and announcements | Pair the color with a meaningful status word or symbol. Reserve feedback space so neighboring controls stay put. |
| Layout fails near one width | Intrinsic item size, uncapped content, flex/grid minimums and text zoom | Resize between breakpoints, wrap or rearrange by priority and preserve reading and focus order. |

Use project tokens by role: canvas, raised surface, text, muted text, action, selected, focus and status. Trace exceptions to real component needs. Check type and density at 1×, then zoom for defects. A magnified screenshot alone overweights details someone will never encounter at normal scale.

For native applications, use the platform’s text scaling, focus or accessibility navigation, safe areas and platform components. The desktop web interaction for a control may differ from its native touch or keyboard equivalent. See the Impeccable `ios` and `android` records for the relevant platform.
