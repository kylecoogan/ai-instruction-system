# Explain change through motion

Identify the invariant before animating. A track moving into a new group should retain its label, selection and recognizable origin. A shared element can preserve identity. A crossfade may suit unrelated states. Repeated input needs an immediate, legible response.

**Interruptions.** For a direct drag, follow the pointer while held. On release, a spring can resolve remaining distance. Retarget from the current pose and velocity when the goal changes. Excessive damping can feel slow, while repeated overshoot can obscure the selected value. Keep semantic state, focus and hit targets coherent during travel.

**Choreography.** Establish a single change that explains the relationship. A stagger can reveal order, but deferring the primary control until decorative motion ends adds interaction cost. Avoid motion that competes with a value someone is reading.

**Probe.** Observe the first response, intermediate geometry, interruption, reversal and settled state. Repeat quickly. With reduced motion, keep the resulting state, feedback and focus while replacing unnecessary travel, zoom or parallax with an immediate or low-motion change.

Use [`references/motion`](../motion.md) to construct and verify the movement. For a React view transition, open the chapter that matches the problem.

- Coordinate shared elements across views with [`craft/workshop/chapters/patterns`](../playbooks/craft/workshop/chapters/patterns.txt).
- Define the CSS for entering and leaving with [`craft/workshop/chapters/recipes`](../playbooks/craft/workshop/chapters/recipes.txt).
- Diagnose a transition that never starts or a duplicate name with [`craft/workshop/chapters/troubleshooting`](../playbooks/craft/workshop/chapters/troubleshooting.txt).
