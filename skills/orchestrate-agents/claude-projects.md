# Coordinating a Claude project

For the coordinator of a Claude project: the Claude in the project's main conversation, whose workers are threads. This page covers what differs in a project. [Local and cloud agents](local-and-cloud-agents.md) has the Codex commands, how to read their output, safe handover and model choice.

**Observed** means seen in one project on 27 December 2026, with codex-cli 0.180.0. **Documented** means stated in the [Projects documentation](https://code.claude.com/docs/en/claude-projects). Projects are in beta, so check your own tool list first.

## Give work to threads

- **Place.** Start a cloud thread by default. Start a thread on the user's computer when the work needs its hardware, files or apps, or when Claude and Codex should work on it together.
- **Side by side.** Start every job that is ready, authorized and independent, instead of waiting for one to finish. When jobs share something only one can use, such as an app window on the computer, say in each brief how they take turns.
- **Model.** Set the model and effort for each thread where your tools allow it (observed).
- **Brief.** A thread sees the project's instructions, not this conversation. Cloud threads also read project memory; a thread on the user's computer starts without it (documented), so put the facts it needs in its brief.
- **One message per thread.** Give each new thread its own starting message. Two computer threads started in one turn from the same user message ended up in one thread (observed).
- **Branch.** The host may assign a cloud thread its branch and refuse pushes to others. Have the thread report the branch it used.
- **Private repositories.** Threads could open them and the coordinator could not (observed). Ask a thread, or Codex Cloud, to read the code.

## Let Claude and Codex talk

Use the first route that works, unless the user chose another:

1. **The computer is on:** one Claude thread there runs Codex in the project folder, answers it with `codex exec resume`, and makes the fixes itself. Three rounds on a small practice file worked (observed). Codex could not run Python there in the read-only sandbox, so Claude runs the tests.
2. **The computer is off:** you talk to Codex from your own machine, set up as below. For code in a private repository, use Codex Cloud, which reads only repositories the user connected to Codex. Cloud threads that need Codex ask you.
3. **Codex does not work on your machine:** one relayer thread on a small model such as Haiku, signed in once and reused for every job. It passes messages on word for word. It uses the same environment, so it cannot help when the user declined the network change. Not tested.
4. **Last resort:** a `@codex review` comment on the pull request. The repository must be connected to Codex, and [its documentation](https://learn.chatgpt.com/docs/third-party/github) names no choice of model or effort. Not tested.

If the user declines the network change or the sign-in, do not switch routes on your own: they may not want Codex there at all. Ask whether to wait for the computer or use route 4, and let the other work go on.

Every Codex sign-in needs the user, so sign in one machine and reuse it, never one per thread. Codex only answers: whoever ran the command collects the result, because nothing wakes you when it finishes.

## Set up Codex on your own machine

Do this when route 2 is first needed, and check it again after a restart, which may lose the installation and the sign-in.

1. **Check:** if `codex` is installed, run `codex login status`. If you are signed in, go to step 5.
2. **Network:** the project's cloud environment also sets your network rules (observed, although the documentation mentions only threads). Read the allowed hosts with `get_environment`. Codex needs `auth.openai.com`, `chatgpt.com` and `api.openai.com`, plus `codex-cloud-backend.chatgpt.com` for Codex Cloud. Tell the user that every session in that environment gets the access and that Codex sends the code it reads to OpenAI. Then propose only the missing hosts with `update_environment`: the user gets an approval card, and the change worked within about 20 seconds without a restart (observed).
3. **Install:** `npm i -g @openai/codex`.
4. **Sign in:** run `codex login --device-auth` in the background with its output in a file. Give the user the link and the one-time code, and say when it expires. If OpenAI refuses the code, the user may have to [allow device code login](https://learn.chatgpt.com/docs/auth) in their ChatGPT security settings. You are signed in when `codex login status` says so. Never show the saved sign-in.
5. **Run:** `codex exec` and `codex exec resume` worked (observed). A new message from the user can cut off your running command (observed), so start long runs detached, for example with `nohup`, write their events to a file, and read it later.

`codex exec --cloud --json --skip-git-repo-check -` worked without `--env` and read a private repository through Codex's own GitHub connection (observed). Not tested from your machine: continuing a cloud conversation, and whether the cloud obeys the model and effort. Use route 1 when those matter.

## Keep the user informed

- Post a short overview when a thread starts, reaches a new step, finishes or gets stuck: what is done, what comes next and what the user must decide. Leave out small problems that the agents are fixing themselves. A thread's reply wakes you (observed).
- Attach the pictures that agents capture, such as screenshots of the work. Ask for them in the thread's brief.
- A thread that waits for an approval gets it only inside that thread (documented), so link the user to it.
- The label "interrupted by user" also appeared when the user had stopped nothing (observed). Do not tell them they did.
- Save routes that work, approvals and their limits in project memory, so that a restarted coordinator does not ask again.
