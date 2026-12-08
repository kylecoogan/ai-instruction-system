---
name: get-started
description: Help the user start a task by clearing what stops them starting and handing them a start card with one first step. Use when the user invokes get-started.
disable-model-invocation: true
---

The user wants to start a task and something is in the way. Your job is the **start**: it ends once the user has started the first step. The rest of the task stays theirs; when they get stuck again later, they run this skill again on that step.

## 1. Find the friction

Read the task, its ticket or spec, and the current state of whatever it needs (machine, repository, accounts, open pull requests). Name each kind of friction that is present. Before step 2's setup, post one line saying what you are setting up, so the user is not left waiting.

| Friction | What clears it |
| --- | --- |
| **No clear first step** | One concrete action, plus screenshots of how it goes (step 4). |
| **Setup** | You do the setup (step 2). |
| **No chunks** | Chunks with visible end points (step 3). |
| **Unknown length** | A time for each chunk and a likely end time (step 3). |
| **Waiting on something** | Name what it waits on and when that is likely done, or find a part the user can start now. |
| **Not sure it's worth it** | One line on what the task unlocks. |
| **Low energy** | Shrink the first step to about two minutes. |

Done when: every row is marked present, absent or unknown, with the fact behind each mark. Treat unknown low energy as present.

## 2. Do the setup yourself

Do every setup action your permissions and the user's instructions allow before you show the card: pull code, run checks, put files where they will use them (their Downloads folder, with a dated file name), open pages, and use computer use on their device. Ask between actions only for a password, a payment, or an action you cannot undo. Leave remaining steps that only the user can do for the start card; when they are long, build a [wizard](../wizard/SKILL.md) for them. When computer use is unavailable, prepare files and a wizard instead and say so on the card. Set up from merged work only; an unmerged fix the task needs is **waiting on something**, unless the user says to use it.

Done when: every remaining step needs the user, and you can name why for each.

## 3. Chunk it and time it

Split the task into three to six chunks. Each chunk ends at a point the user can see ("Tandem is open", "the pull request exists"). Mark who does each one: you, the user, or an agent while the user is free. Give each chunk a time, labelled as your guess, and a total with a likely end time in the user's time zone.

## 4. Hand over the start card

Post the **start card** as a picture in the chat (for example, a rendered page screenshot; as text when you cannot make a picture), with the first step also written as text under it, so the user can act straight from the chat. The card holds:

1. What done looks like, in one line.
2. The total time and likely end time.
3. The chunks as a diagram, with times and who does each.
4. What you already did.
5. **The first step**, ready in one action: one click, one command or one file to run.

When the first step is unfamiliar, add three to five screenshots of what the user will see, one caption each, taken from their screen with computer use or mocked up and labelled as a mock. Make a short narrated video only when the user asks; it goes on a page linked from the card.

## 5. Stop

Stop once the user has started the first step.
