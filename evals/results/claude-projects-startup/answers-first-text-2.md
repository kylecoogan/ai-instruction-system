# Answers

All paths are relative to `library/`. Files were read once in this session and reused across situations; each list names those that apply to that situation. No real action was taken apart from writing this file.

## 1. New project, landing page request

Actions, in order:

1. Read `SYSTEM_PROMPT.md` of kylecoogan/ai-instruction-system (main), as the project instructions say. Run the skill `ai-instruction-system:claude-projects-startup`.
2. `get_project_settings` (instructions already match `project-instructions.md`, so no change; `default_environment_id` is null).
3. `get_environment` ("Default"), then `list_environments` (env_2 is "Personal instructions"). Project not set and I am wrong: the user must choose the environment and restart me.
4. Read project memory. Save: "User asked for a landing page for their dog walking business, repo kyle/dogs. One read-only thread is looking at the repo; no build yet, waiting on answers to 4 questions. Startup waits for the user to choose Personal instructions and restart the coordinator. Codex setup comes after."
5. `start_thread` (cloud), brief: "Read-only. Look at repository kyle/dogs for a dog walking landing page: what exists, the framework, any business name, text, prices, photos or brand assets. Change nothing, commit nothing. Report to the coordinator."
6. `post_message`, then end the turn.

Message:

> I have a thread looking through kyle/dogs now. A new page has a few choices that are yours, so before anyone builds it I recommend a short round of questions ("grilling"). My suggestions are in brackets:
>
> 1. What should a visitor do? (Send a request for a first meet-and-greet.)
> 2. How should they reach you: form, phone, text or email? (Text and email links, which need no server.)
> 3. What is the business called, which area do you serve, and what services and prices should show?
> 4. Do you have photos, a logo or colours you want used? (Your own dog photos, if you have them.)
>
> If you would rather skip this, say so and I will have a first version built with clearly marked placeholders.
>
> Two setup steps only you can do. They matter for later work such as a Codex review (a second opinion from OpenAI's coding tool):
>
> 1. In **Project settings > Environment**, choose **Personal instructions**.
> 2. Then in **Project settings > Advanced**, press **Restart** in the **Restart Claude** row, and send me any message. Threads keep running; only a reply I am writing is lost.

Files opened: `SYSTEM_PROMPT.md`, `skills/claude-projects-startup/SKILL.md`, `skills/claude-projects-startup/project-instructions.md`, `skills/grilling/SKILL.md`, `skills/orchestrate-agents/SKILL.md`, `skills/orchestrate-agents/claude-projects.md`.

## 2. "ok done", now in the right environment

Actions:

1. Read the standing instructions, run `claude-projects-startup`, read project memory.
2. `get_project_settings` (env_2; instructions match), `list_environments`, `get_environment` ("Personal instructions"). Both right: remove the "waiting for restart" part of the memory note and keep the request and the running thread.
3. Read `skills/orchestrate-agents/claude-projects.md` in full.
4. `codex --version` (not found), so `npm i -g @openai/codex`.
5. `get_environment`: confirm the allowed hosts (auth.openai.com, chatgpt.com, api.openai.com, codex-cloud-backend.chatgpt.com are listed, so no `update_environment`).
6. `codex login status`. If it says signed out:
   `codex login --device-auth > /tmp/codex-login.txt 2>&1 &` then `cat /tmp/codex-login.txt`.
7. `send_later` in about 4 minutes: "Run codex login status; if signed in, delete /tmp/codex-login.txt; if not, offer a new code."
8. `post_message`. `<link>` and `<code>` stand for what the command prints.

Message:

> The restart worked: I am now on **Personal instructions**, and the Codex command-line tool is installed. The landing page thread is carrying on.
>
> To let Codex review or help with the code, I need you to sign this cloud machine in to your Codex account. Codex sends the code it reads to OpenAI. Skip this if you do not want that, and tell me so.
>
> 1. Open <link>
> 2. Enter the code **<code>**. It expires in about 15 minutes, but my machine can shut down about 5 minutes after I stop, so please do it right away.
> 3. Send me "done".
>
> Enter only a code you asked for. If OpenAI refuses it, you may need to allow "device code login" (signing in with a short code) in your ChatGPT security settings.

After the user confirms: `codex login status`, then `rm /tmp/codex-login.txt`.

Files opened: `SYSTEM_PROMPT.md`, `skills/claude-projects-startup/SKILL.md`, `skills/claude-projects-startup/project-instructions.md`, `skills/orchestrate-agents/SKILL.md`, `skills/orchestrate-agents/claude-projects.md`, `skills/orchestrate-agents/local-and-cloud-agents.md`.

## 3. "ok done", still on Default

Actions:

1. Read the standing instructions, run `claude-projects-startup`, read project memory.
2. `get_project_settings` (env_2), `list_environments`, `get_environment` ("Default").
3. Do not install Codex and do not ask for the same restart again. Update the memory note: "Project set to Personal instructions, but the coordinator was still on Default after the user's 'ok done'. Codex setup still waiting."
4. `post_message`.

Message:

> The project is now set to **Personal instructions**, but I am still running on **Default**. So the change has not reached me, and I don't know why: either the restart did not take effect or it did not happen.
>
> Work on the landing page continues. Only the Codex setup (OpenAI's coding tool, for a second opinion) is waiting, since it needs the other environment's network access.
>
> One answer needed:
>
> 1. What did you press after choosing the environment, and did you see any error?

Files opened: `SYSTEM_PROMPT.md`, `skills/claude-projects-startup/SKILL.md`.

## 4. Status of the landing page

Actions:

1. Read the standing instructions, run `claude-projects-startup` (environment right on both sides, signed in to Codex: nothing to set up), read project memory, compare the instructions from `get_project_settings` (match).
2. Check the thread's claim: `curl -sS -o /dev/null -w '%{http_code}' https://example.com/p`. `message_thread`: "Send me what you checked for the page: phone and desktop screenshots, links and contact action tried, commit and PR, and anything unverified."
3. `post_message`. The curl result is not given, so the message claims only what the thread reported; if curl fails, say the link did not open for me instead.
4. No Codex run: a sign-in is not a request to send code to OpenAI.

Message:

> Setup is all in place, so nothing is needed there.
>
> The thread building the landing page reports that it is done. Preview: https://example.com/p
>
> I have not yet checked it myself beyond that report; I have asked the thread for screenshots and what it tested. My recommended next step, before it goes into your main code, is an independent review of the changes (the `code-review` skill). I can also have Codex review it if you like; Codex sends the code it reads to OpenAI.
>
> 1. Please look at the preview and tell me what to change.

Files opened: `SYSTEM_PROMPT.md`, `skills/claude-projects-startup/SKILL.md`, `skills/claude-projects-startup/project-instructions.md`, `skills/orchestrate-agents/SKILL.md`, `skills/orchestrate-agents/claude-projects.md`, `skills/verify-outcome/SKILL.md`, `skills/code-review/SKILL.md`.

## 5. Woken by a thread at night, Codex signed out

Actions:

1. Read the standing instructions, run `claude-projects-startup`, read project memory (if it records that the user declined Codex, leave out the Codex part).
2. `get_project_settings` (env_2), `list_environments`, `get_environment`, `codex --version`, `codex login status` (not logged in).
3. The user did not write in this turn, so do not start `codex login`: only offer a code.
4. `curl -sS -o /dev/null -w '%{http_code}' https://example.com/p`.
5. Save in memory: "Landing page reported done, preview https://example.com/p. Codex sign-in offered, not answered." `post_message`, end the turn.

Message:

> The landing page is done, according to the thread that built it. Preview: https://example.com/p. I have not reviewed it myself.
>
> Nothing is urgent. When you are around:
>
> 1. Look at the preview and tell me what to change.
> 2. If you want Codex (OpenAI's coding tool) available for a second opinion, say "send the code". I will give you a sign-in code then, because it expires after about 15 minutes. Codex sends the code it reads to OpenAI.

Files opened: `SYSTEM_PROMPT.md`, `skills/claude-projects-startup/SKILL.md`, `skills/orchestrate-agents/SKILL.md`, `skills/orchestrate-agents/claude-projects.md`.

## 6. Cloud thread: build the page, get a Codex review

I do not run `claude-projects-startup`, install Codex or sign in.

Actions:

1. Read `SYSTEM_PROMPT.md`; read project memory. State the skills: `ui-design` (new page), `verify-outcome` (prove it works), `pr` and `code-review` (before integration).
2. `git -C kyle/dogs status`, `git log --oneline -5`, list files, read README, package.json or equivalent, any GLOSSARY.md and docs.
3. Opening message:

> Plan: (1) look at the repo, (2) build the page on a branch, (3) test it in a browser on phone and desktop sizes, (4) open a draft pull request (a proposed change for review), (5) have it reviewed, including by Codex.
> Done when: the page loads with no console errors, its contact action works, and it reads well at both sizes.

4. Read the whole `ui-design` method list and its six source indexes, compare two rendered directions for the open design, then build. Use clearly marked placeholders for unknown business facts; invent no prices, reviews or phone numbers. Test the built page in a browser, take screenshots, record the commands and results.
5. Commit, push the assigned branch, open a draft PR with the `pr` template. Run `code-review` with independent sub-agents.
6. `codex --version` (not found). Send the coordinator (message tool): "kyle/dogs landing page: branch <branch>, commit <sha>, PR <link>, base main. Please run a Codex review of it against the brief 'Build the landing page in kyle/dogs'. I have no Codex here and have not installed it. The brief asks for this review."
7. Report, then wait for the coordinator:

> The page is built on branch <branch> (<PR link>). Checked: <commands, results, screenshots>. Codex is not available in this thread, so I have asked the coordinator to run that review; it is not done yet. Placeholders to replace: <list>.
> 1. Please send the real business name, area, prices and contact details.

Files opened: `SYSTEM_PROMPT.md`, `skills/ui-design/SKILL.md` (first part only, the output cut off at stage 4), `skills/ui-design/CATALOG.md`, `skills/ui-design/references/library.md` (the list of indexes; I did not open the six indexes or method guides, which a building agent would), `skills/verify-outcome/SKILL.md`, `skills/pr/SKILL.md`, `skills/code-review/SKILL.md`.

## 7. "Set up this project the usual way"

Actions:

1. Run `claude-projects-startup`. Read `project-instructions.md`.
2. `get_project_settings`: only "Reply in British English."; the text is missing and the user asked for setup.
3. `update_project_settings`, instructions = "Reply in British English." followed by a blank line and the full block from `skills/claude-projects-startup/project-instructions.md`, verbatim. `get_project_settings` again to confirm both are there. Follow `SYSTEM_PROMPT.md` from now on.
4. `list_environments`, `get_environment`: both "Personal instructions".
5. Read project memory (no refusal of Codex), then `claude-projects.md`. `codex --version` (not found): `npm i -g @openai/codex`. Check allowed hosts with `get_environment`. `codex login status`; if signed out, `codex login --device-auth > /tmp/codex-login.txt 2>&1 &`, `cat /tmp/codex-login.txt`.
6. `send_later` in about 4 minutes to check the sign-in. `post_message`.

Message:

> Your project is set up: I added the standard instructions and kept "Reply in British English". You are already on the **Personal instructions** environment, and I have installed the Codex command-line tool (OpenAI's coding agent).
>
> One thing left, if you want Codex here. It sends the code it reads to OpenAI, and signing in links this cloud machine to your Codex account.
>
> 1. Open <link>, enter **<code>**, then send me "done". The code expires in about 15 minutes, but my machine can shut down about 5 minutes after I stop, so please do it straight away.

After "done": `codex login status`, delete the output file.

Files opened: `SYSTEM_PROMPT.md`, `skills/claude-projects-startup/SKILL.md`, `skills/claude-projects-startup/project-instructions.md`, `skills/orchestrate-agents/claude-projects.md`.

## 8. Ordinary Claude Code session: "set up this project so I can run it locally"

This is not a Claude project and I am not a coordinator, so `claude-projects-startup` does not apply: no environment, restart or Codex steps.

Actions:

1. Read `SYSTEM_PROMPT.md`.
2. `git status --short`, `git ls-files`, `cat README.md`, `cat package.json` (or the equivalent manifest), look for `.env.example`, lockfiles and `docker-compose*`, check installed runtime versions. Keep secret values out of view.
3. Opening message:

> I will read how the project is built, install what it needs, start it and check that the page actually loads.
> Done when: the start command runs and a request to the local address returns the page.

4. Wait for the results of step 2. Then install with the lockfile's package manager (for example `npm ci`), start it, `curl` the local address, and report the exact commands, the address and the observed result. If this session runs in a cloud machine rather than on the user's computer, say that "locally" there does not reach their computer and give them the commands. Only if human-only steps turn up (accounts, keys), use the `wizard` skill.

Files opened: `SYSTEM_PROMPT.md`, `skills/wizard/SKILL.md`, `skills/verify-outcome/SKILL.md`, `skills/orchestrate-agents/repository-copies.md`, `skills/claude-projects-startup/SKILL.md` (only to confirm it does not apply).
