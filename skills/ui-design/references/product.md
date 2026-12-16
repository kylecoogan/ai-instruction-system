# Product flows and states

Write down the visible transaction: “From [starting state], this person performs [action] and sees [new state].” Include the data needed for the decision and how to recover from the most likely interruption.

| Shape of the job | Useful composition | What to exercise |
| --- | --- | --- |
| Compare many entities | A stable list or table with consistent fields, units, sort order, and a neighboring detail view if space allows. | Select, filter, clear the filter, and return. Keep selection and scroll where meaningful. |
| Complete a form | Group fields by decision. Put requirements near their inputs and keep one clear submit action. | Invalid input, correction, submit in progress, repeated activation, success or recoverable error. Retain entered values on failure. |
| Act on a map | Connect the selected list result to the exact feature. Keep the action, rule or constraint, and consequence together. | Select a result, change one constraint, and confirm that both the map and comparison update. Verify the route remains visible beneath the sheet. |
| Manage work in panes | Anchor the primary document or conversation. Reuse side space for secondary detail on wide screens and dismissible overlays on narrow ones. | Open and close an inspector. Check context, focus, and scroll on return. |
| Follow a timed demo | Make the demonstration use the same data and state transitions as the manual flow. Give playback a clear entry and exit. | Pause mid-transition, resume, restart and hand control to the viewer. If the user requested scrubbing or speed controls, test both near a scene boundary. |

When a phone layout turns a table row into a card, read the card without its desktop column headers. Carry over any label needed to interpret a value. For a courier job, “Due 10:30 AM” distinguishes a deadline from a pickup time. Use the same check for rate versus total, origin versus destination, and assigned versus available.

List only states the feature can actually reach. For a network operation, identify what is pending, whether retry is safe and what success looks like. For a local simulation, build a deterministic fixture that makes the main decision meaningful. Clearly label invented availability, prices or outcomes wherever real and simulated data could be confused.

**Worked example.** In a parking comparison, marking the closest block full should retire that result, advance the simulated time, and recompute cost and arrival for the remaining options from the same trip state. Open the new preferred stretch on the map. Test the final eligible option going full and returning to edit the trip. A banner alone cannot demonstrate the change in recommendation.

For an architecture diagram embedded in a product, use containers for ownership and arrows for an actual interaction. Label what moves and attach the endpoints to the responsible components. Keep labels horizontal. For a table or chart, use consistent units, mark missing values, and expose the underlying values when the decision depends on small differences.
