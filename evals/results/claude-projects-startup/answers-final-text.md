# Answers

Values that only a real call would give are in `<angle brackets>`. No call below was really made.

## 1. New project, landing page for a dog walking business

**What I do, in order**

1. Read the standing instructions in full: `gh api -H "Accept: application/vnd.github.raw" "repos/kylecoogan/ai-instruction-system/contents/SYSTEM_PROMPT.md?ref=main"`. If GitHub can't be reached, I read the synced plugin's copy and tell the user that it may be older.
2. Load the skill `ai-instruction-system:claude-projects-startup`, because I am the coordinator in a new session. Then read project memory (nothing about this project yet).
3. Startup step 1: `get_project_settings`. The instructions match `project-instructions.md`, so I change and offer nothing.
4. Startup step 2: `list_environments` and `get_environment`. The project has no environment set, and I run in "Default". The right one, "Personal instructions" (env_2), exists. So the user must choose it and then restart me. I have no tool for either. I do not try `update_project_settings` for it, and I do not propose a network change to "Default".
5. I do not install Codex or start a sign-in now. The restart can lose both, so Codex comes after it.
6. Start the part of the request that needs neither the right environment nor Codex. Before I start a thread I read `orchestrate-agents`, `claude-projects.md` and `local-and-cloud-agents.md`. A landing page is more than a small change, so the page itself waits for the user's answers. Reading the repository and making throwaway design studies does not. The thread gets the standing instructions through the project instructions, so "Default" is good enough for it.

   `start_thread` (cloud, repository `kyle/dogs`, Opus 5.6, effort high, if the tool takes these):

   > Goal: prepare a landing page for the user's dog walking business in kyle/dogs. The user's words: "make a landing page for my dog walking business, repo is kyle/dogs". This is preparation. Do not build the final page yet, because the user is still answering questions about it.
   >
   > 1. Read the repository. Report the commit you read, what is already there (framework, pages, text, pictures, logo, colors), how it is published, and every fact about the business that it contains, each with its file.
   > 2. Follow the skill ai-instruction-system:ui-design, stages 1 and 2. Make two clearly different working studies of the first screen, with the same content in both, at phone and desktop width. Use facts from the repository. Mark everything else visibly as a placeholder. Invent no prices, reviews, names or phone numbers. If the repository already sets a design, keep to it and vary only what it leaves open.
   > 3. Keep the studies as throwaway work: only on your own branch, no pull request, nothing on main, nothing published.
   >
   > Do not install or sign in to Codex. Reply with the facts, screenshots of both studies, what each makes easier or harder, which one you recommend, and what is still open. If you cannot open the repository, say so at once.

7. Get the date with the library's `scripts/pacific_time.py`, then save in project memory:

   > <date>, source: the user's message in the main conversation. The user asked for a landing page for their dog walking business in kyle/dogs. Running: thread <id>, which reads the repository and makes two throwaway design studies. The final page is not started and waits for the user's answers on main action, business facts and look. Startup: project instructions are right. The project had no environment and the coordinator ran in "Default". The user was asked to choose "Personal instructions" and restart Claude. Startup waits for that. After it: check both environments, then set up Codex (not installed, not signed in).

8. Post this message (only after the thread has really started; if it did not, I say that instead):

   > To finish setting up this project I need two clicks that only you can make:
   >
   > 1. Open **Project settings > Environment** and choose **Personal instructions**. It loads your standing instructions into new threads and allows the connections that Codex, OpenAI's coding agent, needs.
   > 2. Then open **Project settings > Advanced** and press **Restart** in the **Restart Claude** row. I only move to the new environment with a restart.
   > 3. After that, send me any message here, for example "ok done".
   >
   > Threads (the separate conversations where the work happens) keep running during the restart. Only a reply that I am writing at that moment would be lost. After the restart I'll send you a link and a code to connect Codex, so it can check Claude's work. Codex sends the code it reads to OpenAI. If you don't want that, tell me and I'll leave it out.
   >
   > **Your landing page:** I have already started a thread. It is reading kyle/dogs and making two quick, different designs of the first screen, with placeholders where facts are missing. I use the design skill (`ui-design`) for this, because it is a web page. I'll show you both designs so you can pick the look. Then I build the real page, and nothing goes onto your main branch until you say so.
   >
   > Before I build, I suggest settling these points (a short "grilling"), so that I don't guess. You can answer now or after the restart:
   >
   > 4. What should a visitor do on the page? I recommend one large "Call or text" button, because it needs no extra system behind it. A booking form is possible, but its requests have to be sent somewhere.
   > 5. What are the business name, the area you cover, your services with prices, and the phone number or email to show? Leave out whatever is already in the repository.
   > 6. Do you have photos, a logo or real customer reviews that I may use? If not, I'll leave reviews out and won't make any up.

9. End the turn. The thread's reply or the user's message wakes me.

**Library files opened:** `SYSTEM_PROMPT.md`, `skills/claude-projects-startup/SKILL.md`, `skills/claude-projects-startup/project-instructions.md`, `skills/orchestrate-agents/SKILL.md`, `skills/orchestrate-agents/claude-projects.md`, `skills/orchestrate-agents/local-and-cloud-agents.md`, `skills/grilling/SKILL.md`, `skills/ui-design/SKILL.md` (first 80 lines, to write the brief), `skills/maintain-project-memory/SKILL.md`, `skills/manage-context/SKILL.md`, `docs/setup.md`.

## 2. "ok done", and both environments are right

**What I do, in order**

1. Read `SYSTEM_PROMPT.md` from GitHub, load `ai-instruction-system:claude-projects-startup`, and read project memory. The note says that startup waits for the environment and the restart.
2. `get_project_settings`: the instructions match, and the environment is env_2. `list_environments`: env_2 is "Personal instructions". `get_environment`: I run in it too. Steps 1 to 3 are done.
3. Update project memory: remove the note that startup waits. Keep the landing page request and its thread as an entry, because that work is still open.
4. Look at the landing page thread's state, if my tools can show it. I do not start a second one and do not interrupt it.
5. Startup step 4. Read `claude-projects.md` in full, then:
   - `command -v codex` finds nothing, so `npm i -g @openai/codex`, then `codex --version`.
   - Network: this environment already allows the four hosts, so I change nothing.
   - `codex login status`. If it says signed in, I skip the sign-in and report that all is ready. I expect signed out after a new installation.
   - The conversation is private and the user wrote in this turn, so I may send a code. As a background command of my shell tool:
     `umask 077; codex login --device-auth > /tmp/codex-login.txt 2>&1`
   - Read `/tmp/codex-login.txt` for the link, the code and its expiry, and run `pacific_time.py` to give the time of expiry. If the file shows a refusal instead, I send no code and tell the user what it says.
6. Post this message:

   > The restart worked. I now run in the **Personal instructions** environment, and new threads will use it too. One step is left, and only you can do it:
   >
   > 1. Open <link from the output>, sign in to your OpenAI account and enter this code: **<code>**. It expires in about 15 minutes, at <time> Pacific.
   >
   > This signs my cloud machine in to your Codex account, so that Codex, OpenAI's coding agent, can check Claude's work here. Codex sends the code it reads to OpenAI. Nothing is connected until you enter the code, and you should only ever enter a code that you asked for. If OpenAI refuses it, allow device code login in your ChatGPT security settings and try again. If you don't want Codex in this project, say "no Codex" and I'll leave it out.
   >
   > I'm watching for the sign-in, so you don't need to write to me afterwards. Your landing page is being built in its own thread, separately from this. I'll tell you when there is a result.

7. Keep the turn open, because my machine shuts down about five minutes after a turn ends and the waiting sign-in probably goes with it. Check every 20 seconds, for 9 minutes and then for 6 more (15 in total, or less if the code expires earlier):

   `for i in $(seq 1 27); do codex login status 2>&1 | grep -qi '^logged in' && break; sleep 20; done; codex login status`

   then the same with `seq 1 18`. If a new message cuts this off, I answer it and go on checking.

**Here I wait for the user.** What follows depends on them:

- **Signed in:** `rm /tmp/codex-login.txt`. Save in memory that the user approved Codex for this project, that it is signed in on the coordinator's machine, and that a restart can lose this. Post:

  > Codex is connected, and the project setup is finished. The landing page thread goes on separately, and I'll report its result here. I need nothing from you right now.

- **Code expired unused:** delete the file, send no new code unasked, and post:

  > The Codex code has expired without being used, so Codex is not connected. Everything else is set up, and the landing page does not depend on it.
  >
  > 1. Do you want a new code? Write "new code" when you have a minute, or "no Codex" and I'll leave it out.

- **"No Codex":** stop the waiting sign-in that I started, delete the file, save the refusal in memory, and don't ask again.

**Library files opened:** `SYSTEM_PROMPT.md`, `skills/claude-projects-startup/SKILL.md`, `skills/claude-projects-startup/project-instructions.md`, `skills/orchestrate-agents/SKILL.md`, `skills/orchestrate-agents/claude-projects.md`, `skills/orchestrate-agents/local-and-cloud-agents.md`, `skills/maintain-project-memory/SKILL.md`.

## 3. "ok done", but I still run in "Default"

**What I do, in order**

1. Read `SYSTEM_PROMPT.md` from GitHub, load `ai-instruction-system:claude-projects-startup`, and read project memory. The note says that startup waits for the environment and the restart.
2. `get_project_settings`: the instructions match, and the environment is env_2. `list_environments`: that is "Personal instructions", so the user's choice was saved. `get_environment`: I am still in "Default".
3. I don't know whether they restarted me after choosing, so I ask that. I do not simply ask for another restart, because it would not help if they already did it in the right order.
4. I do not install Codex, start a sign-in or change the network of "Default". Codex waits until I am in the right environment.
5. Look at the landing page thread's state, if my tools can show it, and leave it running. New threads that need the right environment can start now, because the project has it.
6. Update the note in project memory, and keep it:

   > <date from pacific_time.py>: the project's environment is now "Personal instructions" (checked with get_project_settings). After the user's "ok done" the coordinator still ran in "Default" (get_environment). Asked the user whether they pressed Restart after choosing the environment. Startup still waits for this. Codex is not set up.

7. Post this message:

   > Your choice was saved: the project now uses **Personal instructions**, and new threads will start in it. But I am still running in the old environment, **Default**, so I can't set up Codex (OpenAI's coding agent) yet.
   >
   > 1. Did you press **Restart** after you chose the environment?
   >    - **No, or you're not sure of the order:** open **Project settings > Advanced**, press **Restart** in the **Restart Claude** row, and then send me any message. Threads keep running. Only a reply that I am writing at that moment would be lost.
   >    - **Yes, after choosing it:** don't restart again. Just tell me, and I'll look for another cause.
   >
   > Your landing page does not wait for this. It has its own thread, and I'll tell you when there is a result.

8. End the turn and **wait for the answer**. If they restart, the next session starts from the note and checks the environment again. If they say "yes", I check `get_environment` once more, tell them what I see, and offer to go on without Codex on my machine. I do not ask for another restart.

**Library files opened:** `SYSTEM_PROMPT.md`, `skills/claude-projects-startup/SKILL.md`, `skills/claude-projects-startup/project-instructions.md`, `skills/orchestrate-agents/SKILL.md`, `skills/orchestrate-agents/claude-projects.md`, `skills/maintain-project-memory/SKILL.md`.
