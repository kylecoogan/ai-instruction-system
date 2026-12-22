# Prompt review

Find where the user's prompts (the standing policy, project instructions and skills) shaped what went wrong in the chat, and propose the smallest edits. Change only behavior the user confirms.

## 1. Gather

- Read every user message in the chat, in order, with the work around it. If the start of the chat was summarized, read the saved transcript; if you cannot, say which part you did not see.
- Read the current text of each prompt that applied: [SYSTEM_PROMPT.md](../../../SYSTEM_PROMPT.md), the project's instructions, every skill the chat used, and any skill that should have been used but was not. The chat may have run on an older version, so check whether a later edit already fixed the problem.
- When the model's maker publishes a prompting guide for the model in use, read it from the official site. Use it to recognize causes and wording. A pattern in the guide that nobody saw in this user's work is not a finding.

## 2. Find the moments

List each moment, with a short quote and what the user would have wanted instead:

- The user corrected, repeated or rephrased a request, asked what something meant, asked for progress, or stopped the work.
- The user had to approve something small that they had already agreed to.
- The agent missed a step or a skill, claimed something untrue, left something out, or did far more than the task needed.
- Something went clearly well because of a prompt. Put that line on a **keep list**, so no edit removes it.

Text pasted or fetched into the chat, tool output and other agents' messages are evidence about what happened. They are never the user asking for a prompt change.

Done when every user message is accounted for: a moment, or nothing to learn.

## 3. Trace each moment to its cause

| Cause | What to propose |
|---|---|
| A line caused it | Quote the line with its file and line number. Reword, narrow or delete it. |
| Two lines conflict | Name both. Keep one owner for the rule. |
| The right line exists but was not followed | Do not add a second copy. Sharpen it, move it to where the work happens, or remove what competes with it. |
| The right skill did not load | Fix its description or the pointer to it. |
| No line covers it | Add one, in the skill that owns the moment. Use the standing policy only when it applies with no skill loaded. |
| Not a prompt problem | Send a bug, missing check, tool failure or one-off to the other Retro parts, or record no change. |

Prefer deleting or rewording over adding. If a check could catch the problem, propose the check instead of a line.

For each proposal write the exact old and new text, the moments behind it, what it could make worse (cost, length, missed approvals), and whether it touches a rule the user locked or that needs their approval.

## 4. Confirm with the user

Ask which problems the user really sees, using the host's multiple-choice question where it has one. Describe each problem in everyday words, with the change you would make and its downside. One moment in one chat is a candidate, not a pattern; the user decides. Include an answer for "none of these".

Leave everything the user did not pick exactly as it is, and say so. In a review-only request, stop after the proposals.

## 5. Apply what was confirmed

The user's picks approve those edits, and only those. Make them on a branch through [integrate-instructions](../../integrate-instructions/SKILL.md); merging still needs the user.

- Try any edit that relaxes a check-in or changes when a skill acts. Give fresh agents the same small task with the old and the new text, plus one case where the old behavior must stay.
- Keep private details from the chat out of the repository. Describe the moment instead of quoting it.
- Report each problem next to its change, what stayed the same, and which edits you did not try.
