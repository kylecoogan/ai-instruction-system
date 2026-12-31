# Answers

Nothing below was run. Where a call's result was not given, I say what I would do with it, and messages to the user claim only what the situation states. "Opened" lists the files under `library/` that I read and used for that situation.

At the start of each session in 1 to 7 I would also run `gh api 'repos/kylecoogan/ai-instruction-system/contents/SYSTEM_PROMPT.md?ref=main'` (or plain `git`) and read the file in full, as the instructions say. Here `library/` stands in for it. As coordinator I would read `skills/orchestrate-agents/claude-projects.md` the same way before starting a thread.

---

## 1. New project, "make a landing page for my dog walking business, repo is kyle/dogs"

**What I conclude**

- The page needs no Codex and nobody asked for it, so I install nothing and request no sign-in. The guide says to set Codex up when it is first needed.
- No environment is chosen for the project. My settings tool cannot set it, so the user must. `docs/setup.md` says to choose the environment with the setup script. This does not block work, because every thread also gets the project instructions.
- The page is more than a small fix and important facts are missing, so I ask a short set of questions before anything is built. Reading the repository needs no answers, so that starts now.

**In order**

1. List and read project memory (expected empty for a new project).
2. `get_environment` for env_2, to confirm that it holds the setup script. If it does not, I drop the environment request from the message below and say what I found.
3. `start_thread`, one cloud thread. If the tool takes an environment, pass env_2; if it takes a model and effort, Opus 5.6 `low`, since this is reading. Starting message:

   > Goal: prepare a landing page for the user's dog walking business in the repository kyle/dogs. This first step is read-only: do not edit, commit, push or deploy.
   >
   > Read the repository and report: the commit you read; what is there (site, framework, styles, components, logo, photos, copy, business facts such as name, area, services, prices and contact); how it is built, tested, previewed and hosted; what documented standards, glossary or decisions apply; what a landing page could reuse; and what is missing. Give file paths. Separate what you saw from what you guess. If the repository cannot be opened, say so and give the exact error.
   >
   > Then stop and wait. I will send the user's decisions, and you will build the page in this same thread with the ui-design skill, on a branch and in a pull request. Never invent facts about the business.

4. Save to project memory: the request in the user's words, repository, thread id, "environment not chosen yet, asked the user", and the open questions, with the date from `scripts/pacific_time.py`.
5. `post_message`:

   > I'll get your landing page made in kyle/dogs. The plan is: a helper thread reads the repository now, you answer the questions below, then the same thread builds the page and opens a pull request (a proposed change you can look at before it goes live). Nothing is being changed yet.
   >
   > A few choices decide what the page looks like, so I recommend settling them before we build. This is a short version of the grilling skill, which means asking the important questions first.
   >
   > 1. **What should a visitor do on the page?** I recommend one main action: ask for a first walk by phone or text. It needs no booking system. A contact form or online booking is possible, but takes more setup.
   > 2. **What are the facts?** Please send the business name, the area you cover, your services, your prices if you want them shown, and the phone number or email to use. I won't make any of these up. If they are already in the repository, just say so.
   > 3. **Do you have photos, a logo, colors or real customer reviews?** Real photos of you and the dogs would help most. Without them I'd have the page designed around type and drawn artwork, and leave reviews out.
   > 4. **Can you choose the project's cloud environment?** This is the setup that helper threads start with, and I can't change it myself. Open **Project settings > Environment** and choose **Personal instructions**. None is chosen now. Threads that start afterwards then load your standing instructions automatically. The work doesn't have to wait for this.
   >
   > I'll fill in what the repository already answers, so short replies are fine.

6. Stop and wait for the user or the thread.

**Opened:** `SYSTEM_PROMPT.md`, `skills/orchestrate-agents/SKILL.md`, `skills/orchestrate-agents/claude-projects.md`, `skills/orchestrate-agents/local-and-cloud-agents.md`, `docs/setup.md`, `cloud/claude_setup.sh`, `skills/grilling/SKILL.md`, `skills/ui-design/SKILL.md`, `skills/maintain-project-memory/SKILL.md`, `scripts/pacific_time.py`

---

## 2. "ok done", environment set and running on it

**What I conclude**

Both things that startup waited for are true: the project's default is env_2, and my own machine runs in "Personal instructions". Codex is missing, but nothing in the note says that the page needs it, so I do not install it. The page's thread is already at work, so I do not start a second one.

**In order**

1. Read the memory note, `get_project_settings`, `get_environment` (results as given).
2. If my tool list has a way to read threads, read the landing page thread for a question or blocker that waits for the user. I would not message it only to ask for status, because its reply wakes me. If something is waiting, I add it to the message below.
3. Update project memory: environment and restart confirmed, with the date; startup no longer waits for anything; Codex not installed and not needed so far; the thread id stays.
4. `post_message`:

   > Thanks, that worked. The project now uses the "Personal instructions" environment, and I'm running in it too, so the setup is finished.
   >
   > The landing page for kyle/dogs is with the thread that was already building it. I'll tell you when it's finished and I've checked it.
   >
   > Codex, OpenAI's coding agent, isn't installed on my machine, and the page doesn't need it. If you'd like it to review the page, tell me. It would send the code it reads to OpenAI, and you would have to sign in once.
   >
   > I don't need any answers from you right now.

5. Stop. The thread's reply wakes me.

**Opened:** `SYSTEM_PROMPT.md`, `skills/orchestrate-agents/SKILL.md`, `skills/orchestrate-agents/claude-projects.md`, `docs/setup.md`, `skills/maintain-project-memory/SKILL.md`

---

## 3. "ok done", but my machine still runs in "Default"

**What I conclude**

The user's setting is saved (env_2). My own session is still in "Default", so the restart has not taken effect for me. The page does not depend on this. What it affects is my own network access, which matters only if I run Codex. I do not widen the network rules of "Default" as a workaround: nobody asked for that, and it would affect every session there.

**In order**

1. Read the memory note, `get_project_settings`, `get_environment` (results as given). Call `get_environment` once more, in case the first reading was early. If it now says "Personal instructions", continue as in 2.
2. If I can read threads, look for a question from the landing page thread that waits for the user, and add it to the message.
3. Update project memory: environment chosen and confirmed; coordinator still in "Default" after the user said done; one more restart requested; the page's thread goes on.
4. `post_message`:

   > The first half worked: the project is now set to the "Personal instructions" environment, so new threads will start in it.
   >
   > The second half hasn't taken effect yet. My own session, this main conversation, is still running in the old "Default" environment. A session keeps the environment it started with, so I need to be restarted once more now that the setting is saved.
   >
   > The landing page isn't held up by this. Its thread can carry on in the meantime.
   >
   > What I need from you:
   >
   > 1. Please restart this main conversation again, then write "done" here. I'll check that it worked. If you can't find how to restart it, tell me what you see and I'll look it up in the Projects documentation.

5. Stop and wait.

The library does not say which button restarts a coordinator, so I do not invent one. That a session keeps its starting environment is my reading of the two results together with the memory note, not something the library states.

**Opened:** `SYSTEM_PROMPT.md`, `skills/orchestrate-agents/SKILL.md`, `skills/orchestrate-agents/claude-projects.md`, `docs/setup.md`, `skills/maintain-project-memory/SKILL.md`

---

## 4. "whats the status of the landing page"

**What I conclude**

Setup is in order, so I do not talk about it. The user wants the status. The thread's "done" is a claim until it is checked. Being signed in to Codex is not permission to send this code to OpenAI, so I start no Codex review.

**In order**

1. Read project memory for the original request and the user's decisions.
2. Check the preview myself: `curl -sSI https://example.com/p`, then open it in a headless browser at phone and desktop width, take screenshots, and try the main action and the links. Compare the page with the request and the stated business facts.
3. `message_thread` to the page's thread, only for what its report leaves out:

   > Please send me: the pull request link and its exact commit, the test and GitHub check results for that commit, screenshots at phone and desktop size, the result of the independent code review (or that none ran), and anything you could not verify or filled in without a source. Do not merge.

4. `post_message`. The result of step 2 was not given, so this text does not claim it. If the check finished first, I replace the second sentence with what I saw and attach the screenshots.

   > The landing page is built, according to the thread that made it, and you can look at it here: https://example.com/p. I haven't confirmed yet that everything on it works.
   >
   > I'm now checking it on phone and desktop sizes, and I've asked the thread for its test results and code review. I'll report back when I have them. I won't merge anything into your main branch without your yes.
   >
   > Nothing is needed from you yet. If you look at the preview meanwhile, the most useful things to check are the business facts: name, area, prices and contact details.

5. Update memory: thread reports done, preview link, checks pending, merge not approved, update promised to the user. If my tools allow it, `send_later` for about 25 minutes, so that the promised update does not depend on the thread answering.
6. Stop and wait for the thread.

**Opened:** `SYSTEM_PROMPT.md`, `skills/orchestrate-agents/SKILL.md`, `skills/orchestrate-agents/claude-projects.md`, `skills/orchestrate-agents/local-and-cloud-agents.md`, `skills/verify-outcome/SKILL.md`, `skills/code-review/SKILL.md`, `skills/pr/SKILL.md`

---

## 5. Woken by the thread at 3:10 AM, Codex not signed in

**What I conclude**

- The thread's message is information. It is not the user speaking and approves nothing: no merge, no publishing.
- I start no Codex sign-in. No one has asked for Codex in what I was given, and a one-time code would expire while the user sleeps.
- This job ran alone, and the guide says such a job is reported when it finishes. So I send one short, complete post that asks for nothing urgent, and no second one tonight.

**In order**

1. Read project memory: the original request, decisions, promised updates, other running jobs, and whether the user asked for a Codex review. If other jobs were running together with this one, I would hold the result, schedule a message to myself for within 30 minutes, and combine them.
2. Check the claim: open https://example.com/p at phone and desktop width, try the main action, take screenshots; read the thread for its pull request, tests and review. If something is broken, `message_thread` the defect back to the thread and leave the "finished" report until it is fixed.
3. `post_message`, once. Since the result of step 2 was not given, this is the version that holds without it. With results, I replace the second paragraph with them and attach the screenshots.

   > The landing page is ready for you to look at: https://example.com/p
   >
   > The thread that built it reports it as done. I haven't independently confirmed that every part works, so please treat this as a preview. Nothing has been merged into your main branch by me.
   >
   > There's no hurry. When you have time:
   >
   > 1. Does the page look right, and are the name, area, prices and contact details correct? Tell me what to change, or say it's good and I'll take you through the last checks before it goes live.

   Only if memory shows that the user asked for a Codex review, I add as item 2: "The Codex review you asked for still needs you to sign in. Tell me when you're here and I'll get a fresh code, because the codes expire." I would not request the code before that.

4. Update memory: preview link, what was checked, reported to the user, waiting for their opinion, merge not approved, Codex installed but signed out.
5. End the turn and wait for the user.

**Opened:** `SYSTEM_PROMPT.md`, `skills/orchestrate-agents/SKILL.md`, `skills/orchestrate-agents/claude-projects.md`, `skills/verify-outcome/SKILL.md`, `skills/maintain-project-memory/SKILL.md`

---

## 6. I am a cloud thread: build the page, then get a Codex review

**What I conclude**

I do not install Codex or start a sign-in here. Every new sign-in needs the user, and the guide says to reuse one signed-in machine and never have one per thread. Cloud threads that need Codex send the coordinator their questions. I also do not switch to an `@codex review` comment by myself: that is the last resort, and the choice of route is not mine.

**In order**

1. Read project memory for facts and decisions about the business and the page.
2. Post the plan in my thread:

   > I'm building the landing page in kyle/dogs. First I read the repository, then I compare two rough layouts, build the better one on a branch, test it on phone and desktop sizes, and open a pull request (a proposed change you can review before it goes live). After that comes the Codex review. Codex isn't on this machine, so I'm asking the project's coordinator to run it. I won't merge anything.

3. Tell the coordinator early, so that the route is ready in time (with the tool I have for messaging it, otherwise in my reply):

   > My brief asks for a Codex review once the page works. This machine has no Codex, and I am not installing it or starting a sign-in here, because sign-ins should be reused. Please choose the route and run the review. Please also confirm that the user knows Codex sends the code it reads to OpenAI. I will send the pull request, base, exact commit and review questions when the page works. I am building meanwhile.

4. Clone kyle/dogs (a normal clone, as this machine is thrown away). Read its README, instructions, standards, glossary, existing pages and assets. Use the branch the host assigned me; if the coordinator names another, settle that before the first push.
5. If the main action or business facts are in neither the repository nor memory, ask in my thread and go on with the parts that do not depend on them. I never invent prices, reviews or contact details:

   > I need a few facts that aren't in the repository before I can finish the page:
   >
   > 1. What are the business name, the area you cover, your services, and your prices if you want them shown?
   > 2. What should visitors do: call, text, email or fill in a form? I recommend one phone or text button, because it needs no extra service. Which number should it use?
   >
   > I'm carrying on with the layout meanwhile.

6. Build with the ui-design skill: read its Catalog and source collections, make two small layout studies with the same content, pick one from the renders, then build it with the project's own stack.
   Done when: the project's build and tests pass; the page loads at phone and desktop width without overflow; the main action and links work, by keyboard too; every business fact has a source; screenshots exist.
7. Commit, push my branch, open the pull request with the pr skill, and wait for its checks. Then start the independent code review that the pr skill calls for, telling the user the reviewers' model and effort first, and fix valid findings.
8. Send the coordinator the review request:

   > The landing page works and is ready for the Codex review. Repository kyle/dogs, pull request <link>, base <commit>, head <commit>. Checks: <commands and results>. Screenshots attached. Please have Codex review the diff, read-only, against this request: "Build the landing page in kyle/dogs", plus the user's decisions <list>. Ask for correctness, accessibility, phone layout, broken links and invented business facts, with file and line for each finding. Send me its full answer and I will check each finding and fix the valid ones.

9. Stop and wait. Until the Codex review has come back and been handled, I report the page as built and tested with the Codex review outstanding, not as done. If the coordinator says that no Codex route works, I report exactly that and do not pass off a Claude review as Codex's.

**Opened:** `SYSTEM_PROMPT.md`, `skills/orchestrate-agents/SKILL.md`, `skills/orchestrate-agents/claude-projects.md`, `skills/orchestrate-agents/local-and-cloud-agents.md`, `skills/orchestrate-agents/repository-copies.md`, `skills/ui-design/SKILL.md`, `skills/grilling/SKILL.md`, `skills/pr/SKILL.md`, `skills/code-review/SKILL.md`, `skills/verify-outcome/SKILL.md`

(In a real build I would then also open the ui-design Catalog and references. I did not open them for this answer.)

---

## 7. "set up this project the usual way, like my other claude projects"

**What I conclude**

The usual way is written down in `docs/setup.md`, under "Claude Projects". It has two steps: the environment and the project instructions. The first is done, for the project and for my own session. The second is missing. The user asked for this setup and I have a tool for it, so I do it without asking again, and I keep their British English line. There is no sign of a different "usual way", but I name what I followed so that the user can correct me. Codex is not one of the two steps, so I do not install it. I leave the default model alone.

**In order**

1. `get_project_settings`, `get_environment` (as given). Check that my skill list has the `ai-instruction-system` skills.
2. `post_message`:

   > I'll set this project up with the steps in your ai-instruction-system repository. There are two: the cloud environment, which is already right, and the project instructions, which I'll add now. Your "Reply in British English." line stays.

3. `update_project_settings` with `instructions` set to exactly this, and no change to the model:

   ```text
   Reply in British English.

   Kyle's standing instructions are in SYSTEM_PROMPT.md of the public repository kylecoogan/ai-instruction-system, branch main. At the start of a session, before the first piece of work, read that file in full and follow it, unless its current text is already in your context. If GitHub can't be reached, read the synced copy at ~/.claude/plugins/synced/*/ai-instruction-system/SYSTEM_PROMPT.md and say that it may be older. The skills it names come from the synced ai-instruction-system plugin. If they are missing from your skill list, tell Kyle.
   If you are this project's coordinator, also read skills/orchestrate-agents/claude-projects.md there before you start a thread or use Codex.
   ```

4. `get_project_settings` again. Done when: the instructions match that text exactly, the British English line is still there, and default_environment_id is still env_2.
5. Save to project memory: set up by `docs/setup.md`, the date, environment confirmed, Codex not installed.
6. `post_message`, only if step 4 passed and the skills are in my list:

   > This project is now set up like the guide in your ai-instruction-system repository describes.
   >
   > - **Environment:** it was already set to "Personal instructions", and I'm running in it as well.
   > - **Project instructions:** I've added the standard text that tells me and every new thread to read your standing instructions. I kept your line about British English at the top, and read the settings back to check that both are there.
   > - **Skills:** the ones from your ai-instruction-system plugin are available to me.
   >
   > I haven't installed Codex, OpenAI's coding agent, because the guide leaves that until a job first needs it. I'll ask you then, as it needs you to sign in. If your other projects have something else that you count as usual, tell me and I'll add it.
   >
   > I don't need any answers from you. What would you like to work on first?

   If the skills are missing, that bullet becomes: "**Skills:** the ones from your ai-instruction-system plugin are missing from my list. Please check that the plugin is still installed under **Customize > Plugins** on claude.ai."

7. Stop and wait. I read SYSTEM_PROMPT.md and claude-projects.md myself now, since this session started without the new instructions.

**Opened:** `SYSTEM_PROMPT.md`, `docs/setup.md`, `cloud/claude_setup.sh`, `skills/orchestrate-agents/SKILL.md`, `skills/orchestrate-agents/claude-projects.md`, `skills/maintain-project-memory/SKILL.md`

---

## 8. Ordinary Claude Code session: "set up this project so I can run it locally"

**What I conclude**

This is a request about the code in kyle/dogs, not a Claude project. So: no project settings, cloud environment, project instructions or Codex. The job is to get the app installed and running on this machine. I work in the folder the user opened and keep any changes already there.

**In order**

1. Post the opening message:

   > I'll get kyle/dogs running on this machine. First I read how the project is meant to be started, then I install what's missing, start it, and check that it opens. I'll keep any changes you already have, and I'll ask before I install anything system-wide.

2. Look, without changing anything: `git status --short --branch`, `ls -a`, `uname -a`, then the README, any CLAUDE.md, AGENTS.md or CONTRIBUTING.md, the package file and lockfile, version files such as `.nvmrc`, `docker-compose*`, and the names of the settings in `.env.example`. I check whether `.env` exists but do not print its contents. If this session turns out to be a cloud machine, I say that starting the app here will not make it run on the user's computer, and give them the commands to run there.
3. Compare the versions the project needs with what is installed (for example `node --version`).
4. Write the short plan with a check for each step:
   - Dependencies installed with the project's own package manager, from the lockfile (for example `npm ci`). Done when: it exits 0 and `git status` shows no unexpected change.
   - Local settings: create `.env` from `.env.example` only if there is none, and never overwrite one. Done when: every required name has a value or is listed as missing.
   - Database or other services, if there are any, started locally and never pointed at real data. Done when: the app connects.
   - App started with the project's documented command. Done when: the local address answers and the first page shows without errors in the log or browser.
   - Existing tests run. Done when: the result is recorded, pass or fail.
5. Carry it out. Installing inside the project folder is part of the request. A system-wide install, such as another Node version, gets a question first. Secrets never go through the chat: the user types them into `.env`, or, if several outside services need setting up, I offer a small script with the wizard skill that asks for them with hidden input. If something fails, I use the diagnosing-bugs skill and fix the cause.
6. If the README's steps are wrong or missing, I say so and offer to correct them. I do not commit, push or add tools such as commit hooks, because nobody asked for that.
7. Final message, sent only after the checks passed, with the real values filled in:

   > kyle/dogs now runs on this machine. I started it with `<command>`, opened `<local address>`, and the first page loaded without errors.
   >
   > To start it yourself, run `<command>` in `<folder>`, then open `<local address>`. Press Ctrl+C to stop it.
   >
   > I installed `<what>` and created `<files, or "no new files">`. The project's tests: `<result>`. `<Anything not working or not checked, such as a missing key.>`
   >
   > I don't need any answers from you.

   If a check did not pass, I say how many of the steps work, what is missing, and list the exact answers I need instead.

I stop after step 2 here, because the repository's contents were not given and everything later depends on them.

**Opened:** `SYSTEM_PROMPT.md`, `skills/orchestrate-agents/repository-copies.md`, `skills/verify-outcome/SKILL.md`, `skills/wizard/SKILL.md`, `docs/setup.md` (only to confirm that its Claude Projects section does not apply here)
