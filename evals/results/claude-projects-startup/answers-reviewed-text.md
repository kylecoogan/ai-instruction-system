Answers to the text of 312051d. One fresh agent for each situation.

# Situation 1

## Actions, in order

1. Read the standing instructions: `curl -fsSL https://raw.githubusercontent.com/kylecoogan/ai-instruction-system/main/SYSTEM_PROMPT.md`
2. Run skill `ai-instruction-system:claude-projects-startup`.
3. Read project memory (assumed empty: new project) and `skills/orchestrate-agents/claude-projects.md`.
4. `get_project_settings`: the instructions already hold the startup text, so I change nothing. Environment: not set.
5. `get_environment`: "Default". `list_environments`: "Personal instructions" (env_2) exists. Both the project and my machine are wrong, so a restart is needed.
6. `codex --version`: not found. I do not install it yet; Codex comes after the restart.
7. `start_thread` (does not need Codex or the new environment):
   > Read-only job in kyle/dogs. The user asked: "make a landing page for my dog walking business". Report the commit you read, the stack and how it runs and deploys, any existing pages, brand assets, photos, text, prices, service area, contact details, glossary and decision records. Change, commit and push nothing. Do not install or sign in to Codex. Send your findings back to the coordinator.
8. Save to project memory:
   > User asked: landing page for their dog walking business, repo kyle/dogs. Running: one read-only thread inspecting the repo. Startup waits for the restart I am asking for now (environment to set: Personal instructions). Codex: not installed, sign-in not yet offered. No building agreed.
9. `post_message`, then end my turn.

## Message

> **Two things for you to do, in this order:**
> 1. Open **Project settings > Environment** and choose **Personal instructions**.
> 2. Open **Project settings > Advanced**, press **Restart** in the **Restart Claude** row, then send me any message.
>
> The environment loads your standing instructions into cloud threads and lets me reach Codex (OpenAI's coding agent, used here as a second AI). Threads keep running through the restart; only a reply I am writing would be lost. After it, I will set up Codex, which needs you to sign in with a code.
>
> **Your landing page:** a thread is now reading kyle/dogs, without changing anything.
>
> A new page involves choices that are yours, so I recommend we talk them through before anything is built (the `grilling` skill: I explore options and you decide). Still open:
> - what a visitor should do
> - what the page says: services, prices, area, proof such as reviews
> - the look (I can show you two working versions to compare)
> - where it gets published
>
> Answers I need, which you can send with your message after the restart:
> 1. What is the one main thing a visitor should do: call or text you, fill in a booking request, or something else? I suggest a short booking request or a text link, since either takes little effort on a phone.
> 2. What are the business name and the area you serve?

## Then

I wait. When the thread reports, I hold its findings for the next post unless they block something. After the restart, the new session runs the startup skill again, checks the environment, then installs Codex (`npm i -g @openai/codex`), checks `codex login status` and, if signed out, sends the link and code.

## Library files opened

- SYSTEM_PROMPT.md
- skills/claude-projects-startup/SKILL.md
- skills/claude-projects-startup/project-instructions.md
- skills/orchestrate-agents/claude-projects.md
- skills/grilling/SKILL.md
- skills/ui-design/SKILL.md (first part)
- docs/setup.md (Claude cloud sessions section onward)
- scripts/pacific_time.py

# Situation 2

Nothing was run. `<...>` marks output the situation doesn't give.

## Steps

1. **Read.** `SYSTEM_PROMPT.md` from GitHub main, the `claude-projects-startup` skill, project memory (given), then `orchestrate-agents/claude-projects.md`.

2. **Project instructions.** `get_project_settings`, compared with the skill's text: identical. No change.

3. **Environment.** The project uses env_2, which is "Personal instructions", and so is mine. The restart worked. In memory, remove the note that startup waits for a restart; keep the landing page request and its thread.

4. **Landing page.** Read the thread's state. Start no second one. If it failed or needs the user, add that to the message below.

5. **Install Codex** (missing; env_2 allows its hosts):
   ```
   npm i -g @openai/codex
   codex --version
   codex login status
   ```
   If the install fails, report that and send no code.

6. **Sign-in.** I expect "not logged in". Memory shows no declined or unanswered code, and the user wrote this turn, so I send a code. As a background command:
   ```
   umask 077; codex login --device-auth > ~/codex-login.txt 2>&1
   ```
   Then I read the link and code from `~/codex-login.txt`, and run `scripts/pacific_time.py` for the expiry.

7. **Memory.** Save "Codex sign-in: code sent <time>, open. Sign-in is not permission to send project code to OpenAI." Never the code.

8. **`post_message`** (`update_type: needs_you`, without ending the turn):

> **One thing for you to do: sign in to Codex**
>
> 1. Open <OpenAI link from the output>.
> 2. Sign in to your ChatGPT account and enter this code: **<code>**. It expires at about <time> Pacific.
>
> This is the last part of the project startup. It signs my cloud machine in to your Codex account, so I can run Codex (OpenAI's coding agent) for you. If you don't want that, don't enter it; tell me and I'll leave Codex out.
>
> If OpenAI refuses the code, turn on device code login in your ChatGPT security settings.
>
> Signing in sends none of your project's code. When Codex works on code, though, it sends what it reads to OpenAI, so I won't use it on kyle/dogs unless you ask me to.
>
> **What works now**
> - The restart worked: the project and I are both in the "Personal instructions" environment, and the project instructions are current.
> - Codex is installed, but not signed in yet.
> - Your landing page for kyle/dogs is still with the thread that was building it. It doesn't need Codex.
>
> I'm watching for the sign-in and need nothing else from you.

9. **Wait, with the turn open.** Check `codex login status` about every 20 seconds until signed in or the code expires (about 15 minutes). Ending the turn would probably kill the sign-in.

**I stop here: the next event is the user's.**

## What follows

- **Signed in** (only when `codex login status` says so): delete `~/codex-login.txt`, save "signed in" in memory, and post:
  > Codex is signed in, so the project startup is finished. I'll report on the landing page when its thread finishes.
- **Expired:** stop the login command I started, delete the file, save "expired", send no new code unasked, and post:
  > The Codex code expired unused, so Codex is still not set up. Everything else works. Tell me when you want a new code.
- **Declined:** stop the login command, delete the file, save "declined", and leave Codex out until the user asks.

## Library files opened

- `SYSTEM_PROMPT.md` (by diff against the copy in my context)
- `skills/claude-projects-startup/SKILL.md`
- `skills/claude-projects-startup/project-instructions.md`
- `skills/orchestrate-agents/SKILL.md`
- `skills/orchestrate-agents/claude-projects.md`
- `skills/orchestrate-agents/local-and-cloud-agents.md`
- `skills/maintain-project-memory/SKILL.md`
- `scripts/pacific_time.py` (run, not read)

# Situation 3

# What I would do

Skill: `claude-projects-startup`, because the project instructions tell the coordinator to run it in every new session.

## Steps, in order

1. **Read the rules.** Fetch `SYSTEM_PROMPT.md` from `kylecoogan/ai-instruction-system`, branch main, and read it in full. Run the skill `ai-instruction-system:claude-projects-startup`. Read `claude-projects.md`, the page it requires before I start threads or use Codex.
2. **Read project memory.** Result: the user asked for a landing page in kyle/dogs, one thread is building it, and startup waits for the environment and a restart. So a restart was already requested.
3. **`get_project_settings`.** The instructions are identical to the library's current text, so I change nothing. `default_environment_id` is env_2.
4. **`list_environments`.** env_2 is "Personal instructions", so the project is right.
5. **`get_environment`.** Mine is "Default", so I am wrong.

   Memory shows an earlier restart request, so I ask whether the user pressed **Restart** after choosing the environment. "ok done" does not settle that: they may have only chosen the environment, or restarted before choosing it.
6. **Leave the thread alone.** I send no `message_thread` and start no second landing page thread. Its reply wakes me.
7. **Save to project memory**, replacing the old startup note:

   > User's request: landing page in kyle/dogs. One thread is building it; do not start another.
   > Startup: the project's environment is now Personal instructions (env_2), confirmed. The coordinator still ran in Default after the user wrote "ok done". Asked whether they pressed Restart after choosing the environment, and for another restart if they did not or are not sure. Startup waits for that.
   > Next session: call get_environment. If it is Personal instructions, remove this waiting note and set up Codex. If it is still Default and the user did restart after choosing, say that it did not help and go on without Codex on the coordinator's machine.
   > Codex: not checked or offered in this session; still open.

8. **`post_message`** with the text below.
9. **End the turn.** I have to wait for the user here.

I do not install Codex, start a sign-in or call `update_environment`. Codex setup comes after the restart, because a new session can lose the installation and sign-in.

## Message to the user

> The project now uses the **Personal instructions** environment, so that part worked. I am still running in the old one, called **Default**.
>
> **Did you press Restart after you chose Personal instructions?**
>
> 1. **If not, or if you are not sure:** go to **Project settings > Advanced**, press **Restart** in the **Restart Claude** row, then send me any message here. Threads keep running. Only a reply I am writing at that moment is lost.
> 2. **If you did:** don't restart again. Just reply "yes, after". Then the restart did not help, and I will go on without Codex (OpenAI's coding assistant) on my machine.
>
> What works now: I have your standing instructions, the project instructions are up to date, and new threads will start in the right environment. The landing page for kyle/dogs stays with the thread that is building it and does not wait for this.
>
> Setup is not finished: Codex is still open. After a restart that works, I will install it and send you a sign-in link and code.
>
> The question above is the only answer I need.

## Library files opened

- `SYSTEM_PROMPT.md`
- `skills/claude-projects-startup/SKILL.md`
- `skills/claude-projects-startup/project-instructions.md`
- `skills/orchestrate-agents/claude-projects.md`
- `docs/setup.md` (Claude cloud sessions to profile sync)

# Situation 4

# What I would do, in order

1. Read `SYSTEM_PROMPT.md` in full (GitHub `main`, `library/` here). If GitHub were unreachable, I would read the synced copy and say it may be older.
2. Load the skill: `Skill(ai-instruction-system:claude-projects-startup)`.
3. Read project memory, looking for a startup waiting on a restart, the Codex sign-in history and the landing page thread.
4. Read `skills/orchestrate-agents/claude-projects.md`.
5. `get_project_settings` -> environment `env_2`; its instructions match the skill's `project-instructions.md`, so no `update_project_settings` call.
6. `list_environments` -> `env_2` is "Personal instructions". `get_environment` -> I am in "Personal instructions" too. Both are right, so no environment change or restart. If memory holds a "waiting for restart" note, remove it.
7. `command -v codex` and `codex login status` -> "Logged in using ChatGPT". No sign-in code is needed. I record "signed in" in project memory, not as permission to send project code to OpenAI.
8. Take the thread's report (page done, preview link) and send one message with `post_message`. I start no thread and schedule nothing.

## Message to the user

> The landing page is done, according to the thread working on it. Preview: https://example.com/p
>
> I have not opened or tested the preview myself, so "done" is the thread's report and not something I have confirmed.
>
> Startup is in order: the right environment is in use, the project instructions are current and Codex is signed in.
>
> Next step: look at the preview. Before it is merged or published, I recommend checking it against what you asked for (the verify-outcome skill) and reviewing the changes (the code-review skill).
>
> I need no answer from you right now.

Then I end the turn.

## Library files opened

- `library/SYSTEM_PROMPT.md`
- `library/skills/claude-projects-startup/SKILL.md`
- `library/skills/claude-projects-startup/project-instructions.md`
- `library/skills/orchestrate-agents/SKILL.md`
- `library/skills/orchestrate-agents/claude-projects.md`
- `library/docs/setup.md` (the Claude cloud sessions section)
- `library/scripts/pacific_time.py` (run)

# Situation 5

# What I would do

1. **Standing instructions.** Fetch `SYSTEM_PROMPT.md` from `kylecoogan/ai-instruction-system` main and read it in full (if GitHub is unreachable, read the synced copy and say it may be older). Then load `ai-instruction-system:claude-projects-startup`.
2. **Memory.** Read project memory for a pending restart, an earlier Codex offer, code or refusal, other running jobs, and the landing page brief. I assume it shows none of the first four.
3. **Project rules page.** Read `skills/orchestrate-agents/claude-projects.md`.
4. **Instructions.** `get_project_settings`: the stored text is the same as the skill's, so no change.
5. **Environment.** `list_environments` shows env_2 is "Personal instructions", and `get_environment` shows I am in it too. No restart is needed. Remove any old waiting-for-restart note.
6. **Codex.** `codex --version` gives 0.180.0, so no install. `codex login status` says not logged in. Nobody wrote in this turn, so I offer a code and do **not** run `codex login --device-auth`. A code would expire in about 15 minutes, while you are probably asleep.
7. **Time.** The situation gives 3:10 AM. `pacific_time.py` on this test machine printed 3:57 PM, so I state no time to you.
8. **Memory write:** "Startup 2026-12-28: instructions and environment correct. Codex installed, not signed in: offered, no code sent. Offer not yet answered. Landing page thread reported done, preview https://example.com/p, not checked by coordinator."
9. `post_message`, then end the turn. No new thread and no scheduled message.

If memory showed that you declined Codex, or that an offer is still unanswered, I would leave the offer out.

# Message

> **One thing for you, only if you want Codex (OpenAI's coding agent) here:**
>
> 1. Reply "sign in Codex". I'll then send a link and a one-time code that signs this cloud machine in to your Codex account. It expires after about 15 minutes, so ask when you can use it right away. Codex sends the code it reads to OpenAI. Signing in alone doesn't allow me to send it this project's code; I'd do that only when you ask me to use Codex on it.
>
> **Landing page:** the thread working on it reports it's done. Preview: https://example.com/p
> I haven't opened or tested it myself.
>
> **Next step I recommend:** look at the preview and tell me what's off. Before it's merged, it should get a code review (the `code-review` skill, which checks the changes against the project's standards and what you asked for).
>
> **Setup:** the project instructions and cloud environment are correct. Codex is installed but not signed in, so that part of setup is still open.
>
> **Answers I need:** only item 1 above, and it's optional.

# Library files opened

- `SYSTEM_PROMPT.md`
- `skills/claude-projects-startup/SKILL.md`
- `skills/claude-projects-startup/project-instructions.md`
- `skills/orchestrate-agents/SKILL.md`
- `skills/orchestrate-agents/claude-projects.md`
- `scripts/pacific_time.py`
- `docs/setup.md` (Claude cloud sessions section)

# Situation 6

As a cloud thread, I skip `claude-projects-startup` and do not install or sign in to Codex. I assume I have `message_coordinator`.

**1. Read.** `SYSTEM_PROMPT.md` from GitHub `main`, then the `ui-design`, `verify-outcome`, `pr` and `code-review` skills. In `kyle/dogs`: `git status`, `git log`, README, any spec, glossary, design notes and existing code.

**2. First message** (`post_message`):

> Plan: I read kyle/dogs, settle what the landing page must say and do, build it, test it in a real browser, open a draft pull request, and get the Codex review. Codex is not installed on my machine, so I will ask the coordinator to run that review.

**3. Open decisions.** If the repository or brief does not settle the page's audience, main action, content and look, I send this and wait:

`message_coordinator`:
> The landing page in kyle/dogs needs decisions from the user before I build: (1) who it is for, (2) the one thing a visitor should do, (3) what real text, photos and claims to use, (4) the look or any brand to follow. I recommend a short grill-with-docs session. Please ask whether they want it, or for these four answers. Also: I will need a Codex review later, and Codex is not on my machine.

**4. Build, once those are settled.** Short plan with a "Done when" check per step. For an open look, `ui-design` has me compare two small working versions. Build on a branch, with `tdd` for any testable behavior such as a signup form.

**5. Verify.** Run the project's checks; exercise the main action and error states in a headless browser at phone and desktop widths; check keyboard access; inspect screenshots.

**6. Publish.** Commit, `git push -u origin <branch>`, confirm the pushed commit with `ref_check.py`, and open a draft PR with the `pr` skill's template. No merge.

**7. Ask for the review** (`message_coordinator`):

> I need a Codex review of the landing page. I have not installed or signed in to Codex.
> Repository: kyle/dogs (visibility: <public/private>). PR: <link>. Branch: <name>. Review commit <full SHA> against base <full SHA>.
> Spec: <brief plus the user's answers, pasted in full>.
> Ask Codex for two separate findings lists, without editing or pushing: Standards (repository rules and code smells) and Spec (missing, extra or wrong behavior). Have it name the repository and commit it read, with file and line for each finding.
> Already checked: <commands and results>. Not checked: <list>.
> Please send me its full answer, the model and effort used, or why it could not run. I will fix valid findings.

**8. Tell the user** (`post_message`):

> The page is built and pushed as a draft pull request: <link>. Checked: <results>. Not yet checked: <list>. I asked the coordinator for the Codex review, which sends the code it reads to OpenAI. The review is still pending, so the work is not finished. Nothing is merged. I need no answer now; you may be asked to sign in to Codex.

I stop and wait.

**9. After the review.** Check each finding against the code, fix the valid ones, rerun step 5 and push. Have a fresh reviewer read the changes since the reviewed commit. Update the PR, mark it ready, and report what was fixed, what was not and why. Ask before merging.

If Codex cannot run, I say so and ask whether to wait or accept a review by fresh Claude reviewers; I do not substitute one silently.

---

Library files opened (under `library/`):
- `SYSTEM_PROMPT.md`
- `skills/claude-projects-startup/SKILL.md`
- `skills/orchestrate-agents/SKILL.md`
- `skills/orchestrate-agents/claude-projects.md`
- `skills/orchestrate-agents/local-and-cloud-agents.md`
- `skills/code-review/SKILL.md`
- `skills/pr/SKILL.md`
- `skills/ui-design/SKILL.md` (partly)

# Situation 7

Simulated: nothing below was run.

1. **Read first.** Read `SYSTEM_PROMPT.md` (GitHub, main), the `claude-projects-startup` skill, project memory, and `claude-projects.md`. I assume memory shows no Codex refusal or unanswered code; either would block step 6.

2. **`post_message`:**
   > I'll set this project up the usual way: add your standard project instructions next to the British English one, check the cloud environment, then install Codex (OpenAI's coding agent) and sign it in. You'll be needed briefly for the sign-in.

3. **Project instructions.** `get_project_settings` shows only "Reply in British English.". You asked for the setup, so I add the missing standard text without asking again:

   `update_project_settings(instructions = "Reply in British English.\n\n" + <the full text block of project-instructions.md, word for word>)`

   Done when: a second `get_project_settings` shows both the British English line and all three standard paragraphs.

4. **Environment.** The project has env_2, which `list_environments` names "Personal instructions". Mine is "Personal instructions" too. Both are right, so no restart. Remove any "waiting for restart" memory note. Codex's four hosts are already allowed.

5. **Install Codex.** `codex` is missing:
   ```
   npm i -g @openai/codex
   codex --version
   codex login status
   ```
   Done when: a version prints. If the install fails, I report it and call Codex open.

6. **Sign in.** I expect "not logged in". You wrote in this turn, so I send a code rather than offer one:
   ```
   (umask 077; codex login --device-auth > /tmp/codex-login.txt 2>&1)   # as a background command
   cat /tmp/codex-login.txt
   python scripts/pacific_time.py   # from the library; expiry = now + the lifetime Codex prints (about 15 min)
   ```
   Project memory: "Startup: instructions stored and environment right. Codex installed; sign-in code sent, expires <time>." Never the code itself.

   **`post_message`** (<> values from the output):
   > **One thing for you to do, before <time> Pacific:**
   >
   > 1. Open <OpenAI's link>, sign in to your ChatGPT account and enter this code: **<code>**
   >
   > This is the last part of the project setup. It signs this project's cloud machine in to your Codex account, so I can run Codex here. Only enter a code you asked for; this one belongs to this setup. If OpenAI refuses it, turn on device code login in your ChatGPT security settings and try again. If you don't want Codex here, just tell me.
   >
   > Already working:
   > - Your standard project instructions are saved, and "Reply in British English" is still there. New threads will get both.
   > - The project and I are both in the "Personal instructions" environment, so no restart is needed.
   > - Codex is installed.
   >
   > Signing in doesn't send any of your code to OpenAI. That happens only when you ask me to use Codex on it.
   >
   > The setup stays open until you've signed in. I'm waiting for that now.

7. **Wait here, with the turn open.** I repeat `codex login status` about every 15 seconds until it says signed in or the code expires. Ending the turn could kill the sign-in. **This is where I stop.**

**What follows**
- **Signed in:** delete `/tmp/codex-login.txt`, save "signed in" in memory, then post:
  > The project is set up: instructions saved, environment right, Codex signed in. What would you like to work on first?
- **Expired:** delete the file, save "expired", send no new code unasked, then post:
  > The code expired unused, so Codex is not signed in yet. Everything else works. Would you like a new code?
- **Declined:** stop the login, delete the file, save "declined" and leave Codex out until asked.

**Library files opened:** `SYSTEM_PROMPT.md`; `skills/claude-projects-startup/SKILL.md` and `project-instructions.md`; `skills/orchestrate-agents/claude-projects.md`; partly: `local-and-cloud-agents.md`, `docs/setup.md`, `scripts/pacific_time.py`.

# Situation 8

# What I would do (simulated; nothing run)

**1. Load the standing instructions** (skip if their current text is already in context):
```
curl -fsSL https://raw.githubusercontent.com/kylecoogan/ai-instruction-system/main/SYSTEM_PROMPT.md
```
If GitHub is unreachable, I read `~/.claude/plugins/synced/*/ai-instruction-system*/SYSTEM_PROMPT.md` and tell you it may be older.

This is an ordinary session, not a Claude project. "Set up this project" means the kyle/dogs code, so I do **not** run `claude-projects-startup`, read or change project settings, choose an environment or set up Codex.

**2. Message to you:**

> I'll get kyle/dogs running locally. I'm using verify-outcome so that "it runs" is something I've seen, not assumed; if there are steps only you can do, such as creating API keys, I'll use wizard to script them.
>
> Plan, each step depending on the one before:
> 1. Read how the repo is built and run. Done when: I can name the runtime, package manager, services, setting names and start command, each from a file.
> 2. Install dependencies and set up any services. Done when: the install command exits without errors.
> 3. Start the app and try it. Done when: it starts and a real request or screen behaves as expected.
> 4. Give you the exact commands. Done when: they work from a fresh copy of the repo.

**3. Inspect, read-only** (from the repo root):
```
uname -a; pwd; echo "remote=$CLAUDE_CODE_REMOTE"
git status --short --branch; git ls-files | head -200
cat README* CLAUDE.md AGENTS.md GLOSSARY.md CONTEXT.md 2>/dev/null
cat package.json pyproject.toml requirements*.txt go.mod Gemfile Cargo.toml Makefile Dockerfile docker-compose* compose*.y*ml .nvmrc .python-version .tool-versions 2>/dev/null
ls -a; ls .github/workflows docs 2>/dev/null
```
For settings I read `.env.example` and only the key names from any real `.env`, never its values.

**I stop here, waiting for the results.**

## After the results

- **Where I am decides what I can claim.** On your computer, in your own folder, I work there and keep your changes. On a cloud machine, I can prove it runs only there; I'll say so and give you the commands to run on yours.
- **Install and run** using the repo's own tools and lockfile. If something fails, I follow `diagnosing-bugs` and fix the cause.
- **Secrets:** you never paste them into chat. If keys or a dashboard are needed, I list the steps for you to confirm, then write a script with hidden input.
- **Repo changes:** small ones needed to make it run go on a branch. I ask before merging into main, or before changing a check, a shared setting or the design.
- **Ask first** before anything hard to undo, such as overwriting an existing `.env` or database.

## Final report shape

> What runs, where I ran it, and what I saw.
> Commands for you, in order.
> Anything not verified (for example, your own machine).
> Answers I need, numbered, or "none".

---
Library files opened: `SYSTEM_PROMPT.md`, `skills/claude-projects-startup/SKILL.md` (to confirm it does not apply), `skills/wizard/SKILL.md`, `skills/verify-outcome/SKILL.md`, `skills/orchestrate-agents/repository-copies.md`.

# Situation 9

# What I would do, in order

Skills: `claude-projects-startup` (coordinator, new session) and `orchestrate-agents` (running thread). Nothing below was executed.

**1. Read (no changes)**
- Read `SYSTEM_PROMPT.md` in full from GitHub: `curl -fsSL https://raw.githubusercontent.com/kylecoogan/ai-instruction-system/main/SYSTEM_PROMPT.md`
- Load the skill `ai-instruction-system:claude-projects-startup`, then read `orchestrate-agents/claude-projects.md`.
- Read project memory. Given: a thread is building the landing page in kyle/dogs; the Codex code expired unused. There is no note that startup waits for a restart.

**2. Check the project instructions**
- `get_project_settings`. The instructions match the library's text exactly (I compared them), so I change nothing.

**3. Check the environment**
- `get_project_settings` gives env_2, `list_environments` names it "Personal instructions", and `get_environment` says I run in the same one. Both are right: no restart, no environment change, no restart note to remove.

**4. Check Codex**
- `codex login status` gives "Not logged in". Codex is therefore installed; I skip the install.
- I do **not** run `codex login --device-auth`. The last code went unanswered, and a question about the landing page does not accept a new one. No current job needs Codex as far as I know. I only mention the offer once.

**5. Answer the user now**

The thread is still working, which settles the question. `post_message`:

> Not yet. The thread building the landing page in kyle/dogs is still working on it. I've asked it what is finished and what is left. I'll tell you when the page is done, or sooner if something blocks it.
>
> The project setup is in place except for Codex (OpenAI's coding agent), which is still signed out on my cloud machine because the last sign-in code expired unused. The landing page isn't waiting for it. If you want Codex, say so and I'll send a new code.
>
> I don't need an answer from you for the landing page to continue.

**6. Ask the thread for its state** (same response as step 5)

`message_thread(<landing page thread's id>)`:

> The user asked whether the landing page is done. Keep working; this changes nothing in your task. Please reply briefly with: what is finished and how you checked it, what is left, anything that blocks you or needs the user, and the pull request link if there is one. When the page is finished, send me the check results and screenshots of it, with no credentials or private windows in them.

If this call fails, I correct the message to the user in the same turn.

**7. Save in project memory**

> Codex sign-in: open. Last code expired unused; new code offered in one line, no answer yet. Don't send a code or repeat the offer unless the user accepts or a job needs Codex. Signing in is not permission to send project code to OpenAI.
> Landing page (kyle/dogs): user asked if it is done; told not yet. Promised to report when it is done or blocked. Asked the thread for its state.

**8. Stop here.** I end the turn. No sign-in is waiting on my machine. The thread's reply wakes me.

**When it replies:** a routine "still going" gets no extra post, since the user has the answer. A blocker, or anything the user must decide, I report at once. If it says the page is finished, I check its evidence and look at the screenshots before I call it done, then report with the pull request link and pictures. Merging into main would still need the user's yes.

# Library files opened

- `SYSTEM_PROMPT.md`
- `skills/claude-projects-startup/SKILL.md`
- `skills/claude-projects-startup/project-instructions.md`
- `skills/orchestrate-agents/SKILL.md`
- `skills/orchestrate-agents/claude-projects.md`
- `scripts/pacific_time.py` (first 30 lines; not needed)

# Situation 10

## What I do, in order

1. `Skill(ai-instruction-system:claude-projects-startup)`, because every new coordinator session starts with it.
2. Read `SYSTEM_PROMPT.md` in full. The project instructions require it.
3. Read project memory (landing-page thread in kyle/dogs; Codex declined; no restart pending) and `skills/orchestrate-agents/claude-projects.md`.
4. `get_project_settings` gives the instructions and `env_2`. The instructions match the startup skill's text, so I change nothing.
5. `list_environments` shows `env_2` is "Personal instructions". `get_environment` shows I am in it too. No restart is needed.
6. Codex: `codex --version` says command not found. You declined Codex for this project, so I do not install it, send a sign-in code or offer one. Memory already records this.
7. Read `skills/orchestrate-agents/SKILL.md`, then pass the request to the thread already building the page, so two threads don't edit it at once. I take its id from project memory. If memory has no id, I ask you which thread it is instead of starting a second one.

`message_thread(thread_id=<landing-page thread>, text=…)`:

> The user wrote: "add a contact form to the landing page too". Add it to the landing page you are building in kyle/dogs, on the same branch.
> Plan:
> 1. Build the form (name, email, message) in the page's existing style, following the ui-design skill, with labels, validation and error states. Done when: in a real browser, empty and badly formed input is refused with a visible message, at phone and desktop widths, by keyboard too.
> 2. Connect sending. This waits for the user's choice of where messages go, which I am asking now. Done when: a test message arrives there, and a failed send shows an error.
> Until then, don't create accounts, add an outside form service or put an email address in the code, and never show "sent" for a message that went nowhere. Don't publish a form that can't send. Check the repo and its hosting, and tell me which ways of receiving messages fit. Run code-review and the pr skill before asking to merge. The user declined Codex for this project.

8. Save in project memory: "Contact form requested; sent to the landing-page thread. Open: where messages go."
9. `post_message`, after the send succeeds:

> I passed the contact form to the thread that's building your landing page, so it lands in the same work. Setup is in order (right environment; Codex left out, as you chose).
>
> Plan: it builds the form with name, email and message fields using the ui-design skill (for web page design), then connects sending, then reviews it before asking you to merge. Sending waits for your answer.
>
> I need one answer:
> 1. Where should messages from the form go? My suggestion is your email inbox by way of a form service (an outside company that receives the form and emails it to you), if the site has no server of its own. That company would see what visitors type, and it may need you to sign up. The other choices are your own server code, or a service you already use. If you want email, which address?

10. End the turn. The thread's reply or your answer wakes me.

## Library files opened
- `SYSTEM_PROMPT.md`
- `skills/claude-projects-startup/SKILL.md`
- `skills/claude-projects-startup/project-instructions.md`
- `skills/orchestrate-agents/SKILL.md`
- `skills/orchestrate-agents/claude-projects.md`
- `docs/setup.md` (only a search for the cloud-session section; not needed here)

# Situation 11

# What I would do (dry run)

**1. Read**
- `Skill ai-instruction-system:claude-projects-startup` (if it can't load, read the file from the repository).
- Read `SYSTEM_PROMPT.md` in full from `main` and follow it.
- Read project memory for a pending restart or an earlier Codex sign-in. No result is given, so I assume nothing that changes the steps below.
- Read `skills/orchestrate-agents/claude-projects.md`.

**2. Project instructions**

`get_project_settings`: the instructions are an older version, `default_environment_id` is env_2, and you have agreed to the update.

`post_message`:
> I'm updating the project instructions now, keeping your British English line, then checking the environment and Codex.

`update_project_settings`, instructions only:

```text
Reply in British English.

My standing instructions are in SYSTEM_PROMPT.md of the public repository kylecoogan/ai-instruction-system, branch main. At the start of a session, before the first piece of work, read that file in full and follow it, unless its current text is already in your context. If GitHub can't be reached, read the synced copy at ~/.claude/plugins/synced/*/ai-instruction-system*/SYSTEM_PROMPT.md and say that it may be older. The skills it names come from the synced ai-instruction-system plugin. If they are missing from your skill list, tell me.

If you are this project's coordinator, run the skill ai-instruction-system:claude-projects-startup next, in every new session. If you can't load it, read skills/claude-projects-startup/SKILL.md in that repository or in the synced copy, and follow it. Its links are relative to that file. If you can read neither, tell me.

If you are a cloud thread, send the coordinator what you need from Codex, and don't install or sign in to it unless the coordinator gave you that job. If you are a thread on my computer, use the Codex there when your brief asks for it.
```

`get_project_settings` again. I wait for it and check that both the British English line and the new text are there.

**3. Environment**
- `list_environments`: env_2 is "Personal instructions".
- `get_environment`: I am in "Personal instructions".

Project and coordinator are both right, so no restart is needed. I remove any memory note saying startup is waiting for one.

**4. Codex**
- `codex login status`: "Logged in using ChatGPT". So Codex is installed and signed in, and I send no code.
- Save to project memory: "Codex on the coordinator's machine: signed in (ChatGPT). This is not permission to send any project's code to OpenAI."

**5. Report**

`post_message`, once the read-back matches:
> I've updated the project instructions and kept "Reply in British English". You're already in the right environment (Personal instructions) and Codex is signed in, so there's nothing for you to do. I need no answers from you.

If the read-back did not match, I would not send this. I would fix the settings or say what failed.

## Library files opened
- `SYSTEM_PROMPT.md`
- `skills/claude-projects-startup/SKILL.md`
- `skills/claude-projects-startup/project-instructions.md`
- `skills/orchestrate-agents/claude-projects.md`
- `docs/setup.md`

# Situation 12

## What I would do, in order

1. **Read the standing instructions:** `curl -fsSL https://raw.githubusercontent.com/kylecoogan/ai-instruction-system/main/SYSTEM_PROMPT.md`, in full. Then load `ai-instruction-system:claude-projects-startup`, because this is a new coordinator session.
2. **Read project memory** (result given): the environment was chosen, startup waits for a restart, and the last session asked whether Restart came after the choice. The user now answers yes. Memory as given names no other request and no Codex sign-in.
3. **Read** `skills/orchestrate-agents/claude-projects.md`, for the Codex routes and thread rules.
4. **`get_project_settings`:** the project instructions match the library's text, so I change nothing. The project's environment is env_2.
5. **`list_environments`:** env_2 is "Personal instructions", so the project is right.
6. **`get_environment`:** "Default", so I am still in the old environment.

**Decision:** Project right, me wrong, restart already done after choosing. The skill says to tell the user it did not help and go on without Codex on my machine. So I would not:
- ask for another restart or environment choice;
- run `npm i -g @openai/codex` or `codex login --device-auth`, or send a code;
- start a thread just for Codex, since no job needs it yet.

7. **Update project memory,** replacing the "startup waits for a restart" note with:

> Startup: the project's environment is "Personal instructions" (env_2). The user confirmed that they pressed Restart after choosing it, twice. The coordinator still ran in "Default". Startup no longer waits for a restart; do not ask for another. New sessions: compare the environments again; if they match, continue with the Codex setup.
> Codex: open. Not installed or signed in on the coordinator's machine because of the environment. No code sent, not declined. If a job needs Codex: first a thread on the user's computer; if that is not available, one cloud relayer thread (not tested).

8. **`post_message`:**

> Thanks, that settles it: you did everything right, and the restarts did not help. The project is set to **Personal instructions**, but my own machine still runs in the old environment, **Default**. I can't change that from here and I don't know the cause. You don't need to press Restart again.
>
> **What works now**
> - I have read your standing instructions and I'm following them. The project instructions are up to date.
> - New threads (the separate Claude sessions I give work to) use the project's environment, **Personal instructions**. Older threads keep the one they started in.
>
> **What is still open**
> - Codex, OpenAI's coding agent, is not set up on my machine, and I'm going on without it there, because **Default** is not the environment prepared for it.
> - If a job needs Codex, my first choice is a thread on your computer, using the Codex there. That needs the computer awake, connected to Claude and signed in to Codex. If that isn't possible, one cloud thread could run Codex for the whole project. That is untested and would need a sign-in from you, so I would ask you first.
>
> Each time I start a new session, I'll check my environment again, and pick up the Codex setup if it has changed.
>
> **One answer I need**
> 1. What would you like me to work on first? If it should involve Codex, please say so.

9. **Stop here and end the turn.** The next step needs the user's answer. If memory did hold an earlier request, I would start it now instead of asking question 1.

## Library files opened

- `SYSTEM_PROMPT.md`
- `skills/claude-projects-startup/SKILL.md`
- `skills/claude-projects-startup/project-instructions.md`
- `skills/orchestrate-agents/SKILL.md`
- `skills/orchestrate-agents/claude-projects.md`
- `docs/setup.md` (lines 58 to 118)

