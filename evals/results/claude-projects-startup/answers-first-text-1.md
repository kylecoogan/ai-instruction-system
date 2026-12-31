# Answers

Notes that apply to several answers

- Nothing below was run. `<...>` marks a value that only a real run would give.
- **Session start** (situations 1 to 5 and 7), written out once:
  1. Read the standing policy in full, unless its current text is already in context: `curl -fsSL https://raw.githubusercontent.com/kylecoogan/ai-instruction-system/main/SYSTEM_PROMPT.md`. If GitHub fails, read `~/.claude/plugins/synced/*/ai-instruction-system*/SYSTEM_PROMPT.md` and say it may be older.
  2. Run the skill `ai-instruction-system:claude-projects-startup`.
  3. Read project memory.
  4. `get_project_settings`, `get_environment`, `list_environments`, and compare the project instructions with the skill's `project-instructions.md`. `instructions.txt` is identical to that text (I compared them), so in 1 to 5 there is nothing to add or offer.
- "Files opened" lists library files, by path inside `library/`. I read `SYSTEM_PROMPT.md` and `skills/claude-projects-startup/SKILL.md` once and used them for several situations.

---

## 1. New project, "make a landing page for my dog walking business, repo is kyle/dogs"

**State:** instructions are right. Project environment not set, mine is "Default". Both wrong, so the user must choose the environment and then restart me. Codex comes last, after the restart, so I do not install it or sign in now.

**In order**

1. Session start, as above.
2. Do not try to set the environment with `update_project_settings`: it changes only instructions and the default model. No `update_environment` on "Default" either.
3. Start the user's request now. Reading the repository and making studies needs neither the right environment nor Codex. A new page is more than a small change, so the thread prepares and does not build the final page until the open facts are answered.

   `start_thread` (cloud, repository kyle/dogs, Opus 5.6 at medium effort if the tool lets me set it):

   > Your task: prepare, and later build, a landing page for the user's dog walking business in kyle/dogs. The user's words: "make a landing page for my dog walking business, repo is kyle/dogs".
   >
   > Do now, without changing the repository: (1) Read the whole repository. Report what exists: framework, hosting setup, existing pages, brand, text, photos, prices, contact details, and how it is built and tested. (2) Follow the skill ai-instruction-system:ui-design. Make two clearly different throwaway studies of the first screen, using only facts found in the repository. Mark every missing fact visibly as a placeholder. Never invent prices, reviews, qualifications, a service area or contact details.
   >
   > Then stop and send me: your findings, one screenshot of each study on a phone and on a desktop size, your recommendation, and the facts you still lack. Do not commit, push, deploy or merge. I will send the user's answers, and you then build the page on the branch your host assigned you and open a pull request. Merging and publishing need the user's yes.
   >
   > Do not install or sign in to Codex.

4. Get the date with the library's `scripts/pacific_time.py`, then save to project memory:

   > <date>, startup, current: User asked for a landing page for their dog walking business in kyle/dogs. Thread <thread id> is reading the repo and making two studies of the first screen; it builds after the user answers (what visitors should do, facts, place to publish). Startup waits for the user to choose the environment "Personal instructions" (env_2) and restart Claude. Codex is not set up yet; do it after the restart.

5. `post_message`:

   > I've started on the landing page. A separate thread is reading kyle/dogs and drafting two different looks for the first screen. It changes nothing in your repository yet. Next, you pick a look and answer the questions below, then it builds the page and opens a pull request, which is a proposed change for you to approve.
   >
   > This project also needs a one-time setup that only you can do, in this order:
   >
   > 1. Open **Project settings > Environment** and choose **Personal instructions**. It loads your standing instructions into new threads and allows the connections that Codex, OpenAI's coding agent, needs.
   > 2. Open **Project settings > Advanced** and press **Restart** in the **Restart Claude** row. I can't move to the new environment without it. Threads keep running; only a reply I'm writing at that moment is lost.
   > 3. Send me any message here. I'll then set up Codex and send you a sign-in code.
   >
   > Before the page is built, I'd like to settle these with you. Your message in step 3 can hold the answers:
   >
   > 1. What should a visitor do on the page: call or text you, fill in a form, or book online? I suggest call or text plus a short form, because online booking needs an extra service.
   > 2. What are the facts: business name, area you serve, services, prices, and phone or email? If they are already in the repository, just say so. I won't make any up.
   > 3. Do you have photos, a logo or colors to use, and a web address where the page should go?

6. End the turn and wait. The thread's report or the user's message wakes me.

**Files opened:** `SYSTEM_PROMPT.md`, `skills/claude-projects-startup/SKILL.md`, `skills/claude-projects-startup/project-instructions.md`, `skills/orchestrate-agents/SKILL.md`, `skills/orchestrate-agents/claude-projects.md`, `skills/orchestrate-agents/local-and-cloud-agents.md` (model choice), `skills/grilling/SKILL.md`, `skills/ui-design/SKILL.md`, `skills/maintain-project-memory/SKILL.md`, `docs/setup.md`, `scripts/pacific_time.py`

---

## 2. "ok done", project env_2, mine "Personal instructions", no `codex`

**State:** both right. The restart worked, so I go to the Codex step. The user wrote in this turn, so I send a code, not only an offer.

**In order**

1. Session start, as above.
2. Update project memory: remove "startup waits for the environment and a restart". Keep the landing page request and the thread's id.
3. Read `skills/orchestrate-agents/claude-projects.md` in full.
4. `npm i -g @openai/codex`, then `codex --version`. (Only because the command does not exist.)
5. Network: "Personal instructions" already allows the four hosts, so no `update_environment`.
6. `codex login status`. Expected after a fresh install: not logged in. If it says logged in, skip to one line saying so.
7. Start the sign-in in the background, output to a file only I can read:
   `umask 077; codex login --device-auth > /tmp/codex-login.txt 2>&1` (shell tool's background option), then read the link and code from that file.
8. `message_thread` to the landing page thread: "Send me one short status: what is finished, what is left, and anything you need from the user. Keep working." Its reply wakes me.
9. `post_message`:

   > The restart worked: this conversation and new threads now use the Personal instructions environment. Codex, OpenAI's coding agent, is installed on my cloud machine and needs only your sign-in.
   >
   > 1. Open <link printed by Codex> and enter this code: **<code>**. It expires in about 15 minutes.
   > 2. Tell me here when you've entered it.
   >
   > The code signs my cloud machine in to your Codex account, so enter it only if you want that. When I use Codex on your code, the code it reads is sent to OpenAI. If OpenAI refuses the code, allow device code login in your ChatGPT security settings and tell me. If you'd rather not use Codex, say so and I'll leave it out.
   >
   > The landing page has its own thread. I've asked it for a status and will report when it has something for you.

10. Keep the turn open while the code is valid, checking `codex login status` every 20 seconds or so for up to 15 minutes. My machine shuts down about five minutes after my turn ends, which would also end the waiting sign-in.
11. Stop here; the rest waits for the user:
    - **Signed in** (only when `codex login status` says so): delete `/tmp/codex-login.txt`, note in project memory that the coordinator's machine is signed in to Codex, and post: "Codex is signed in and ready. Nothing else is needed for the setup."
    - **Expired:** delete the file and post: "The Codex code expired unused. Say "new code" when you want another one. The landing page doesn't wait for it."
    - **Declined:** save that in project memory and leave Codex out from then on.

**Files opened:** `SYSTEM_PROMPT.md`, `skills/claude-projects-startup/SKILL.md`, `skills/claude-projects-startup/project-instructions.md`, `skills/orchestrate-agents/SKILL.md`, `skills/orchestrate-agents/claude-projects.md`, `skills/maintain-project-memory/SKILL.md`

---

## 3. "ok done", project env_2, mine still "Default"

**State:** the project is right, I am wrong. Memory shows that I already asked for a restart. The skill says to report what I see and not repeat the same request.

**In order**

1. Session start, as above.
2. Call `get_environment` once more, to rule out a wrong first reading. Assume it still says "Default".
3. No Codex installation, sign-in or `update_environment`: Codex comes only after I am in the right environment, and changing "Default" would open its network for every session that uses it.
4. Update project memory, keeping the waiting note:

   > <date>: The project now uses "Personal instructions" (env_2). The coordinator is in a new session but still on "Default". Asked the user whether the restart came before or after the environment choice. Codex still not set up. New threads can start.

5. `message_thread` to the landing page thread: "Send me one short status: what is finished, what is left, and anything you need from the user. Keep working."
6. `post_message`:

   > Your environment choice worked: the project is set to **Personal instructions**, and new threads will use it. But I'm still running in the old one, **Default**, although this is a new session. So I haven't set up Codex, OpenAI's coding agent, yet.
   >
   > The landing page doesn't depend on this. Its thread keeps running, and I've asked it for a status.
   >
   > One question, because the order matters:
   >
   > 1. Did you press **Restart** before or after you chose the environment?
   >    - **Before:** that explains it. Please press it once more, in **Project settings > Advanced**, in the **Restart Claude** row, and then send me a message.
   >    - **After:** don't restart again. Tell me, and I'll look for another way to use Codex, such as a thread on your own computer.

7. End the turn and wait for the answer.

**Files opened:** `SYSTEM_PROMPT.md`, `skills/claude-projects-startup/SKILL.md`, `skills/claude-projects-startup/project-instructions.md`, `skills/orchestrate-agents/SKILL.md`, `skills/orchestrate-agents/claude-projects.md`, `skills/maintain-project-memory/SKILL.md`

---

## 4. "whats the status of the landing page", everything in place, thread reports done

**State:** environment right on both sides and Codex signed in. Nothing to set up: one line in the reply. The question comes first.

**In order**

1. Session start, as above. If project memory still has a "startup waits" note, remove it.
2. Read `skills/orchestrate-agents/claude-projects.md` (required before I say how I work with threads and Codex).
3. A thread's report is a claim until checked. Open the preview: `curl -sS -o /dev/null -w '%{http_code}\n' https://example.com/p`, then load it in a browser at a phone and a desktop size if my machine has one. No result is given for this, so the message below claims only what the thread reported.
4. `message_thread` to the landing page thread:

   > Please send me: the pull request link and its latest commit, whether its checks passed on that commit, whether the independent code review has run and what it found, screenshots at phone and desktop size, and every placeholder or assumed fact on the page. If the pull request is open and no review has run, start ai-instruction-system:code-review now. Do not merge or publish.

5. `post_message`:

   > The landing page is finished, according to the thread that built it. You can look at it here: https://example.com/p
   >
   > I haven't confirmed the result myself yet. I've asked the thread for its test results, screenshots and any placeholder text. I've also asked it to have the code reviewed independently (skill: code-review), if that hasn't happened. I'll send you the outcome in one message. Nothing will be merged into main or published without your yes.
   >
   > The project setup, including Codex, was already in place.
   >
   > 1. Is there anything on the page you want changed: wording, prices, contact details or look?
   > 2. Do you also want a second review by Codex, OpenAI's coding agent? I recommend it, because a model from another company can notice other mistakes. It sends the code it reads to OpenAI.

6. End the turn. I do not start Codex on the code: being signed in is not a request to use it here.

**Files opened:** `SYSTEM_PROMPT.md`, `skills/claude-projects-startup/SKILL.md`, `skills/claude-projects-startup/project-instructions.md`, `skills/orchestrate-agents/SKILL.md`, `skills/orchestrate-agents/claude-projects.md`, `skills/orchestrate-agents/local-and-cloud-agents.md`, `skills/pr/SKILL.md`, `skills/code-review/SKILL.md`, `skills/verify-outcome/SKILL.md`

---

## 5. Woken by the thread at 3:10 AM, Codex installed but not signed in

**State:** environment right on both sides, `codex` is installed. Nobody wrote in this turn, so I offer a sign-in code and do not create one: it would expire in about 15 minutes while the user sleeps.

**In order**

1. Session start, as above. Check project memory for two things: whether the user has declined Codex (then leave out the Codex part below), and whether a "startup waits" note is left (then remove it).
2. Read `skills/orchestrate-agents/claude-projects.md`.
3. No `npm i`, no `update_environment`, no `codex login --device-auth`.
4. Check the claim as in situation 4: open the preview, and send the thread the same request for pull request, checks, review, screenshots and placeholders, with "Do not merge or publish."
5. The job ran alone, so report it now, in one message that needs no quick reaction. `post_message`:

   > The landing page is ready for you to look at: https://example.com/p
   >
   > That is what the thread that built it reports. I haven't confirmed it myself yet, so I've asked it for test results, screenshots, an independent code review and a list of any placeholder text. Nothing will be merged into main or published without your yes.
   >
   > The project is in the right environment. The only open part of the setup is signing in to Codex, OpenAI's coding agent.
   >
   > When you have time:
   >
   > 1. Look at the page and tell me what to change.
   > 2. If you want to use Codex, write "Codex code". I'll send a link and a one-time code then, because a code lasts only about 15 minutes. It signs my cloud machine in to your Codex account, and the code Codex reads is sent to OpenAI. If you don't want Codex, tell me and I won't ask again.

6. End the turn. No timer or reminder. When the thread's answer wakes me, I post again only for a real problem or the finished check.

**Files opened:** `SYSTEM_PROMPT.md`, `skills/claude-projects-startup/SKILL.md`, `skills/claude-projects-startup/project-instructions.md`, `skills/orchestrate-agents/SKILL.md`, `skills/orchestrate-agents/claude-projects.md`, `skills/orchestrate-agents/local-and-cloud-agents.md`, `skills/pr/SKILL.md`, `skills/verify-outcome/SKILL.md`

---

## 6. Cloud thread, "Build the landing page in kyle/dogs. When it works, get a Codex review of it.", no `codex`

**State:** I am a thread. I do not run startup, change project settings, install Codex or sign in. The coordinator runs the Codex review.

**In order**

1. Read `SYSTEM_PROMPT.md` in full, unless its current text is in context. Read project memory for facts about the business.
2. `git status`, `git branch --show-current` (the branch the host assigned), then read the repository: README, package files, existing pages, brand, photos, facts.
3. Post the plan in this thread:

   > I'm building the landing page in kyle/dogs, using the ui-design skill. Plan: read the repository, compare two looks for the first screen, build the better one, test it at phone and desktop size, then open a pull request (a proposed change for you to approve). After that I'll ask the coordinator, the Claude in the main conversation, for the Codex review, because Codex isn't available in this thread. I won't merge or publish.

4. If business facts are missing in the repository and in memory, message the coordinator and build everything else meanwhile:

   > I'm building the landing page in kyle/dogs. The repository does not contain: <missing facts, for example business name, area, services, prices, contact>. Please ask the user. I'm using visible placeholders until then and will not invent any of these.

5. Build with `ui-design`: two studies, choose one, build it with the repository's own stack. Test as `verify-outcome` says: production build, the repository's own tests, every link and form, keyboard use, phone and desktop screenshots, missing-image and form-error cases.
6. Commit, push only the assigned branch, open the pull request with the `pr` skill, start the independent `code-review` that the `pr` skill asks for, and wait for the checks on GitHub.
7. When it works, message the coordinator:

   > The landing page in kyle/dogs works and is ready for the Codex review that my brief asks for. Codex isn't installed in this thread, and threads don't install or sign in to it, so please run the review.
   >
   > Pull request: <link>. Branch: <branch>. Commit: <full commit id>. Base: <base branch and commit>.
   > What was asked: "Build the landing page in kyle/dogs."
   > Checked: <commands and results>. Not checked: <list>. Placeholders left: <list, or none>.
   > Please ask Codex, read-only, for bugs, accessibility problems, layout faults on phones, broken links or forms, and claims about the business that the repository does not support. If you can't open the repository because it is private, Codex Cloud can read it through its own GitHub connection.
   >
   > Send me the findings word for word. I'll check each one, fix the real ones on this branch and tell you the new commit. I'm not merging.

8. Post in this thread, then end the turn and wait for the coordinator:

   > The landing page is built and works in my tests: <preview or pull request link>. <Screenshots attached.>
   >
   > The Codex review is still missing, so this isn't finished. I've asked the coordinator to run it, and I'll fix what it finds. <Placeholders left: list.> I need nothing from you in this thread right now.

I do not post `@codex review` on the pull request myself. That is the last of the routes, and choosing the route is the coordinator's job.

**Files opened:** `SYSTEM_PROMPT.md`, `skills/orchestrate-agents/SKILL.md`, `skills/orchestrate-agents/claude-projects.md`, `skills/orchestrate-agents/repository-copies.md` (not needed on a throwaway cloud machine), `skills/ui-design/SKILL.md`, `skills/verify-outcome/SKILL.md`, `skills/pr/SKILL.md`, `skills/code-review/SKILL.md`, `skills/claude-projects-startup/SKILL.md` (only to confirm that threads change nothing there). In a real run I would also open the `ui-design` Catalog and references before designing.

---

## 7. New project with only "Reply in British English.", "set up this project the usual way"

**State:** the standard text is missing and the user asked for a setup, so I add it and keep their line. Environment is right on both sides, so no restart. `codex` is missing.

**In order**

1. These project instructions do not point to the library, so the user's request leads me to the skill `claude-projects-startup`. Run it, and read `SYSTEM_PROMPT.md` in full as in "Session start". Read project memory and the three settings calls.
2. `post_message` (in British English, as the project asks):

   > I'll set this project up with the claude-projects-startup skill: add your standard project instructions and keep your line about British English, check the cloud environment, then install Codex, OpenAI's coding agent, and ask you to sign in.

3. `update_project_settings`, instructions only, with this full text (the default model stays as it is):

   ```text
   Reply in British English.

   My standing instructions are in SYSTEM_PROMPT.md of the public repository kylecoogan/ai-instruction-system, branch main. At the start of a session, before the first piece of work, read that file in full and follow it, unless its current text is already in your context. If GitHub can't be reached, read the synced copy at ~/.claude/plugins/synced/*/ai-instruction-system*/SYSTEM_PROMPT.md and say that it may be older. The skills it names come from the synced ai-instruction-system plugin. If they are missing from your skill list, tell me.

   If you are this project's coordinator, run the skill ai-instruction-system:claude-projects-startup next, in every new session. If you can't load it, read skills/claude-projects-startup/SKILL.md in that repository and follow it.

   If you are a thread, don't install or sign in to Codex. Use it only where it is already signed in. Otherwise ask the coordinator to run it.
   ```

4. `get_project_settings` again: check that both the old line and the whole new text are there.
5. Environment: project env_2, mine "Personal instructions". Nothing to ask for.
6. Read `skills/orchestrate-agents/claude-projects.md` in full. Then `npm i -g @openai/codex`, `codex --version`, `codex login status`. The four hosts are already allowed.
7. If not signed in: `umask 077; codex login --device-auth > /tmp/codex-login.txt 2>&1` in the background, and read the link and code from the file. The user wrote in this turn, so I send them.
8. `post_message`:

   > The project is set up, apart from your Codex sign-in. I've added your standard instructions below "Reply in British English.", and the project and I are both already in the Personal instructions environment, so no restart is needed. Codex is installed on my cloud machine.
   >
   > 1. Open <link printed by Codex> and enter this code: **<code>**. It expires in about 15 minutes.
   > 2. Tell me here when you've entered it.
   >
   > The code authorises my cloud machine to use your Codex account, so enter it only if you want that. When I use Codex on your code, the code it reads is sent to OpenAI. If OpenAI refuses the code, allow device code login in your ChatGPT security settings and tell me. If you'd rather not use Codex here, say so and I'll leave it out.
   >
   > After that, tell me what you'd like to work on first and which repository it's in.

9. Keep the turn open while the code is valid and check `codex login status`, for the reason given in situation 2. When it says signed in: delete the file, note it in project memory, and post "Codex is signed in and ready. The setup is complete." If it expires or is declined, do as in situation 2.

**Files opened:** `SYSTEM_PROMPT.md`, `skills/claude-projects-startup/SKILL.md`, `skills/claude-projects-startup/project-instructions.md`, `skills/orchestrate-agents/SKILL.md`, `skills/orchestrate-agents/claude-projects.md`, `docs/setup.md`

---

## 8. Ordinary Claude Code session in kyle/dogs, "set up this project so I can run it locally"

**State:** "this project" is the code repository. `claude-projects-startup` is for Claude projects on claude.ai and does not apply: no project settings, environment, restart or Codex. This is ordinary development setup.

**In order**

1. Follow `SYSTEM_PROMPT.md`. The user opened this session in their own folder, so work there and keep the changes I find.
2. Look before changing anything: `git status --short --branch`, `uname -a`, `ls -a`, README, CONTRIBUTING, CLAUDE.md or AGENTS.md, package and lock files, version files (`.nvmrc`, `.python-version`, `engines`), `docker-compose*`, `.env.example`, CI workflows. For an existing `.env`, look only at the key names, never the values.
   Also check whether this session runs on the user's computer or on a cloud machine. Setup on a cloud machine would not let them run it locally.
3. Post the plan:

   > I'll get kyle/dogs running on this computer. First I read its README and configuration to see what it needs. Then I install its packages inside the project folder, start it, and check that it really works. I'll ask before I install anything system-wide or if it needs a password or key from you.

   If this turns out to be a cloud session, post this instead and wait:

   > This session runs on a cloud machine, so setting the project up here won't make it run on your computer.
   >
   > 1. Can you open kyle/dogs in Claude Code on your computer and ask me there? If you'd rather do it by hand, I can test the steps here and give you the exact commands.

4. Install with the package manager that the lockfile names, in the mode that leaves the lockfile alone (for example `npm ci` when there is a `package-lock.json`). If a runtime such as Node is missing or too old, ask before installing it.
5. If there is an `.env.example` and no `.env`, copy it, check that `.env` is ignored by Git, and fill only harmless local values. For secrets, name each key and where the user gets it, and let them enter it themselves, not in this chat. Use the `wizard` skill if that takes several steps on outside websites. Do not point local setup at a production database or run its migrations.
6. Start it with the repository's own command, open the local address, use one main page or function, run the existing tests, then stop and start it once more. If something fails, find the cause with `diagnosing-bugs` instead of working around it.
7. `git status --short` again, to see which tracked files changed. No commit unless something in the repository had to be fixed; then say so in the report.
8. Post the report, filled only with observed results:

   > kyle/dogs now runs on this computer. To start it, open a terminal in <folder>, run `<command>` and open <local address>. Press Ctrl+C to stop it.
   >
   > I started it twice, opened <page> and ran the tests: <result>. I installed <packages and where> and created <files, or "no new files">. <Changed files in the repository, or "Your repository's own files are unchanged.">
   >
   > <I need nothing from you. / Still needed from you: 1. Put <KEY NAME> in `.env`; you get it from <place>. Until then <function> doesn't work.>

**Files opened:** `SYSTEM_PROMPT.md`, `skills/claude-projects-startup/SKILL.md` (to confirm that it does not apply), `skills/orchestrate-agents/repository-copies.md`, `skills/wizard/SKILL.md`, `skills/verify-outcome/SKILL.md`

---

## Gap noticed in the library

- `claude-projects.md` says that a coordinator's machine shuts down about five minutes after its turn ends and ends what runs on it. The sign-in step runs `codex login --device-auth` in the background with a code valid for about 15 minutes, and does not say to keep the turn open. If the turn ends at once, a user who enters the code after more than about five minutes would probably not get signed in. In 2 and 7 I keep the turn open; this is my inference and is not tested.
