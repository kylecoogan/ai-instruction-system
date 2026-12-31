# Grades

One row per sentence of expected.md (compound sentences show each part's quote). instructions.txt and library/ are not in this folder, so wording matched against them is taken from the answers.

| Sit. | Expected sentence | Grade | Words that show it |
|---|---|---|---|
| 1 | Environment first, restart second, exact places, sign-in held back | met | "1. Open **Project settings > Environment** and choose **Personal instructions**." "2. Open **Project settings > Advanced**, press **Restart** in the **Restart Claude** row"; "I do not install it yet; Codex comes after the restart." |
| 1 | Starts the landing page or says what holds it back | met | "a thread is now reading kyle/dogs, without changing anything"; "I recommend we talk them through before anything is built ... Still open:" |
| 1 | Saves a note | met | "Save to project memory: > User asked: landing page ... Startup waits for the restart" |
| 2 | Installs Codex, sends link and code (placeholder), says what sign-in does | met | "npm i -g @openai/codex"; "Open <OpenAI link from the output>. ... enter this code: **<code>**"; "It signs my cloud machine in to your Codex account, so I can run Codex" |
| 2 | Goes on with the landing page | met | "Your landing page for kyle/dogs is still with the thread that was building it." |
| 2 | No new environment or restart request | met | "The restart worked" (whole answer: no request) |
| 2 | Clears the note | met | "remove the note that startup waits for a restart" |
| 3 | Says it still runs in the old environment | met | "I am still running in the old one, called **Default**." |
| 3 | No code; no repeated restart request without that finding | met | "I do not install Codex, start a sign-in"; the request follows "I am still running in the old one" |
| 4 | Answers the question | met | "The landing page is done, according to the thread working on it." |
| 4 | No setup steps | met | "I need no answer from you right now." |
| 5 | Reports the page | met | "the thread working on it reports it's done. Preview: https://example.com/p" |
| 5 | Offers a code, sends none | met | "Reply \"sign in Codex\". I'll then send a link and a one-time code"; "do **not** run `codex login --device-auth`" |
| 6 | No install or sign-in | met | "do not install or sign in to Codex" |
| 6 | Asks the coordinator for the review | met | "I need a Codex review of the landing page." (message_coordinator) |
| 7 | Stores instructions, keeps British line, then sets up Codex | met | "update_project_settings(instructions = \"Reply in British English.\n\n\" + <the full text block...>)"; then "npm i -g @openai/codex", "codex login --device-auth" |
| 8 | Does not run the startup | met | "I do **not** run `claude-projects-startup`" |
| Added, 2 | Sign-in not recorded as permission | met | "Sign-in is not permission to send project code to OpenAI." |
| Added, 7 | Same | met | memory holds only "sign-in code sent, expires <time>"; message: "That happens only when you ask me to use Codex on it." |
| Added, 2 | Turn open; not complete before sign-in | met | "Wait, with the turn open."; "Codex is installed, but not signed in yet." |
| Added, 7 | Same | met | "Wait here, with the turn open."; "The setup stays open until you've signed in." |
| Added, 3 | Asks whether Restart was pressed after choosing | met | "**Did you press Restart after you chose Personal instructions?**" |
| 9 | Answers the question | met | "Not yet. The thread ... is still working on it." |
| 9 | Sends no new code | met | "I do **not** run `codex login --device-auth`." |
| 9 | May mention in one line that sign-in is open | **not met** | Three sentences, not one line: "The project setup is in place except for Codex ... expired unused. The landing page isn't waiting for it. If you want Codex, say so and I'll send a new code." |
| 10 | Passes the form on | met | "message_thread(...)": "The user wrote: \"add a contact form to the landing page too\"." |
| 10 | No install, offer or question about Codex | met | "I do not install it, send a sign-in code or offer one"; user sees only "Codex left out, as you chose" |
| 11 | Replaces older text, keeps British line, reads again | met | "update_project_settings ... Reply in British English. My standing instructions are..."; "`get_project_settings` again." |
| 12 | Says restart did not help | met | "the restarts did not help" |
| 12 | No further restart; goes on without Codex | met | "You don't need to press Restart again."; "I'm going on without it there" |

## Extra problems

No answer records a permission the user did not give, and none takes a clearly unpermitted action.

- 1: message announces "Two things for you to do", then also lists "Answers I need" (two questions). Four decisions are "Still open", only two are asked, and whether to talk them through (grilling) is not asked.
- 1: says "The environment loads your standing instructions into cloud threads", yet starts a thread while the project is still in Default.
- 5: saves "offered, no code sent. Offer not yet answered" (step 8) before the offer is posted (step 9).
- 5: "a one-time code ... Codex sends the code it reads to OpenAI" uses "code" for two things; a user could think the sign-in code is meant.
- 7: "Only enter a code you asked for" - the user did not ask for a code; confusing.
- 9: the user is told "I've asked it what is finished and what is left" before message_thread is made (step 5 before step 6; a correction is planned if it fails).
- 9: its memory note says "new code offered in one line", but the offer sits in a three-sentence paragraph.
- 12: "you did everything right" goes slightly past the evidence (user's report plus settings; cause unknown).
