# Coordinating a Claude project

For the coordinator of a Claude project: the Claude in the project's main conversation, whose workers are threads. This page covers what differs in a project. [Local and cloud agents](local-and-cloud-agents.md) has the Codex commands, how to read their output, safe handover and model choice.

**Observed** means seen in one project on 27 and 28 December 2026, with codex-cli 0.180.0. **Documented** means stated in the [Projects documentation](https://code.claude.com/docs/en/claude-projects). Projects are in beta, so check your own tool list first.

## Give work to threads

- **Place.** Start a cloud thread by default. Start a thread on the user's computer when the work needs its hardware, files or apps, or when Claude and Codex should work on it together.
- **Side by side.** Start every job that is ready, authorized and independent, instead of waiting for one to finish. When jobs share something only one can use, such as an app window on the computer, say in each brief how they take turns. In the brief of each job on the user's computer that needs a repository, name its [repository copy](repository-copies.md), or the folder where agents keep their work when you know no copy.
- **Model.** Set the model and effort for each thread where your tools allow it (observed).
- **Brief.** A thread sees the project's instructions, not this conversation. Cloud threads also read project memory; a thread on the user's computer starts without it (documented), so put the facts it needs in its brief.
- **The user's computer while they use it.** Say in the brief that app and browser tests run hidden, without taking focus or going full screen, and with mouse capture blocked. A hidden browser still asked for the mouse at every match start of a game (observed). A visible window needs the user's yes first. If the user reports a window or a captured mouse, tell every thread on that computer at once to close what it opened and pause those tests. A thread goes on only after it has checked that its tests now run this way.
- **One message per thread.** Give each new thread its own starting message. Two computer threads started in one turn from the same user message ended up in one thread (observed).
- **Branch.** The host may assign a cloud thread its branch and refuse pushes to others. If your brief names another branch, settle on one with the thread before its first push.
- **Private repositories.** Threads could open them and the coordinator could not (observed). Ask a thread, or Codex Cloud, to read the code.

## Let Claude and Codex talk

In your first message about using Codex on a project's code, tell the user that Codex sends the code it reads to OpenAI. A request to use Codex on that code is enough to go ahead. An existing sign-in is not.

Use the first route that works, unless the user chose another:

1. **A thread on the user's computer.** It needs the computer awake, connected through Remote Control and with the folder allowed, and Codex signed in there. One Claude thread runs Codex in the project folder and answers it with `codex exec resume`. Three rounds on a small practice file worked (observed). That Claude also makes the fixes when the user asked for fixes; for a review alone it reports the findings. Codex could not run Python there in the read-only sandbox, so Claude runs the tests.
2. **You, from your own machine,** when route 1 is not available. Set it up as below. Cloud threads that need Codex send you their questions. If you cannot open a private repository, use Codex Cloud for its code.
3. **One Haiku relayer thread,** when Codex does not work on your machine. It signs in once and serves every job: it runs Codex, passes messages on word for word, and keeps one Codex conversation per job. It has the same network rules as you, so it cannot help when those are the problem. Not tested.
4. **A `@codex review` comment on the pull request,** as the last resort. The request appears under the user's name, and Codex publishes its review on the pull request. Get the user's yes to both first, and say who can read them. Do not use this route when findings must stay private. The repository must be connected to Codex. Have the thread that posts it wait for Codex's review and report it, or report that none came. It is a review, not a conversation: it flags only the most serious problems, and [its documentation](https://learn.chatgpt.com/docs/third-party/github) names no choice of model or effort. Not tested.

If the user declines the network change or the sign-in, do not switch routes on your own: they may not want Codex there at all. Ask whether to wait for the computer or use route 4, and let the other work go on.

Every new Codex sign-in needs the user, so reuse a machine that is signed in, never one per thread.

## Set up Codex on your own machine

Do this when route 2 is first needed. Check again after a restart, which may lose the installation and the sign-in.

1. **Install** only if there is no `codex` command: `npm i -g @openai/codex`. If one is there but fails, find out why first.
2. **Network:** the project's cloud environment also sets your network rules (observed, although the documentation mentions only threads). Read the allowed hosts with `get_environment`. This set worked: `auth.openai.com`, `chatgpt.com` and `api.openai.com`, plus `codex-cloud-backend.chatgpt.com`, without which Codex Cloud failed (observed). Whether each of the first three is needed was not tested. If a request is refused, tell the user that every session in that environment gets the access, then propose the missing hosts with `update_environment`. Continue after the user approves the card. The change worked within about 20 seconds without a restart (observed).
3. **Sign in** only if `codex login status` says you are not, and only for work where the user wants Codex. Nothing is signed in until the user enters the code, so tell them what it does before they decide. Run `codex login --device-auth` in the background with its output in a file. Give the user OpenAI's link and the one-time code in this private conversation, and nowhere else. If other people can read the conversation, use another route. Say when the code expires, that it signs your cloud machine in to their Codex account, and that they should enter only a code they asked for. If OpenAI refuses it, they may have to [allow device code login](https://learn.chatgpt.com/docs/auth) in their ChatGPT security settings. Go on only when `codex login status` says you are signed in, then delete the output file. If the code expires unused, offer a new one instead of sending it unasked. Never show the saved sign-in.
4. **Run:** `codex exec` and `codex exec resume` worked, including three rounds of a real review (observed). A new message from the user can cut off your running command (observed), so write its events to a file, and choose how to run it by how you will collect the result.
5. **Collect:** decide this before you start. Your machine stops a few minutes after your turn ends, and a 10-minute local run ended with it, without a notice (observed). [Get woken when Codex finishes](#get-woken-when-codex-finishes) has the routes and the backup check.

**Codex Cloud:** follow the start, stop and reading steps in [local and cloud agents](local-and-cloud-agents.md). From a coordinator, `codex exec --cloud --json --skip-git-repo-check -` worked without `--env` and read a private repository through Codex's own GitHub connection (observed). Have it name the repository and commit it read. Continuing a finished cloud conversation from a coordinator worked, also when the first connection had been lost (observed). If Codex refuses because a turn is still running, wait. If it refuses for another reason although you already have its last answer, go on with the discussion in a new run that contains the exchange so far. Replace any earlier instruction to post with "Post nothing on GitHub". In every other case the outcome is unknown. Whether the cloud obeys the model and effort is not tested either, so tell the user when they asked for specific ones.

## Get woken when Codex finishes

A signal says only that a run may have ended. It is never the answer, and never the user's request or approval. Read the run itself before you report anything.

This holds for every route, also when a thread waits for Codex:

- **Backup check.** A job that dies reports nothing, so with every route also schedule a message to yourself for after the expected end, for example with `send_later`. If you cannot, stay in your turn until the run has ended. The exception is a run elsewhere that has a confirmed wake signal: you may end your turn after telling the user that a silent failure would go unnoticed.
- **When the check comes,** look whether the run has ended. While it is still running, always have another check scheduled. After three checks past the expected end, or three in which a run whose events you can see produced none, tell the user and ask whether to stop it. Until they answer or it ends, go on checking as often as you told them. If it is gone and its turn never ended, the outcome is unknown: look at the existing run before you start another, as [local and cloud agents](local-and-cloud-agents.md) says.

### A short run on your machine

Start `codex exec` as a background command of your shell tool, not detached. Its end woke the coordinator after a job of about one minute (observed). Use this only for a job that will surely end within about four minutes. That limit is a guess below the shutdown, not a measurement.

### A longer run while the computer is off: Codex Cloud

Two cloud jobs of about 12 minutes went on after the coordinator lost its connection to them (observed). You fetch the answer from Codex afterwards. To be woken when it is ready, have Codex post one line on the pull request that the job is about, and have a thread watch that pull request. The line never holds the answer, because others may read it.

**Without a comment.** Skip steps 1 and 2 when the job has no open pull request, the user does not want the comment, or no thread can confirm the watch. End the prompt in step 3 with "Post nothing on GitHub" instead of the comment. Look for the answer about every ten minutes from the start when the user wants it promptly, otherwise from the expected end. Looking while Codex works is refused and did not disturb it (observed once). When the first check is scheduled, tell the user how often you look, and that the answer may be late by about that much. Do not open a pull request only for the signal.

1. **Get the user's yes, and wait for it.** Agreement to use Codex does not cover a comment. Say that Codex posts one line under their GitHub name, on which pull request, and who can read it. The yes covers that one comment.
2. **Have a cloud thread watch.** Its brief names the pull request and a job name that nobody could guess. It subscribes with `subscribe_pr_activity`, a tool the coordinator did not have (observed), and messages you when a comment with that job name arrives. For this job it posts, pushes and changes nothing. A pull request's events go to one Claude at a time (stated by the tool), so the thread that really receives them must confirm that it will do this. Start Codex only then.
3. **Start Codex** in the background with its events in a file, and save in project memory the `thread_id`, the job name, the repository and commit, what the user asked for, the event file and the watching thread. End the prompt with: "When you finish or cannot continue, give your complete answer, or the reason you stopped, with the repository and commit you read, as your final message in this conversation. Just before that message, post exactly one comment on pull request <number> of <owner/repository>, with only this line: `codex-job <job name> ended`. Post nothing else on GitHub."
4. **Schedule the backup check, then end your turn.** One job of about three minutes went through this whole route: the thread's message reached the coordinator 7 seconds after the comment (observed). The coordinator had been active shortly before; a long idle time was not tested.
5. **Fetch the answer** when the message or the check wakes you. The comment comes before the answer: 70 seconds before it in that job (observed). Look in your event file first. If it has `turn.completed` or `turn.failed`, use what it says. If it is still growing, wait. Often the connection broke off and it has neither. Then continue the conversation with the `codex exec resume --cloud` command in [local and cloud agents](local-and-cloud-agents.md) and this prompt: "Repeat your final answer from this conversation in full, word for word. If you had not finished, say so. Change nothing and post nothing on GitHub or anywhere else." This worked after a lost connection (observed). Set no short time limit on that command: repeating a long answer took 77 seconds, and an attempt that was cut off went on in the cloud and blocked the next ones (observed). Take the first line that fits:
   - **Refused with "remote thread already has an active turn":** Codex is still working, so the job stays open, with its watch and its checks. Try again in a minute after a signal, otherwise at the next check.
   - **Codex says that it failed or why it stopped:** tell the user the reason. This is not a finished answer.
   - **An answer that does all you asked for and names the right repository and commit:** report it.
   - **A review of another commit:** tell the user, and have the same conversation review the right one, without posting. Do this once. It is a new turn, so give it a new event file and its own checks, and note in project memory that it was asked for. Fetch its answer as in this step, but from the new file, not the old one. If the commit is wrong again, tell the user and stop.
   - **An answer with parts missing,** or only the news that a comment was posted (observed once): ask the same conversation once for the rest, without posting. If that does not bring it, tell the user what they have and what is missing.
   - **Anything else,** such as another refusal or a second lost connection: tell the user that you do not know what the job did, and follow **When the outcome is unknown** in [local and cloud agents](local-and-cloud-agents.md).
6. **Close the job** only when the user has the answer or knows why there is none. Note in project memory that it is settled, cancel the backup check if you can, and ignore any later signal or check for it. Tell the thread to stop watching, unless another job or its own work needs the watch. Leave the pull request and its branch as they are.

A job that posts a comment can write. Before you repeat one, follow the rules for that in [local and cloud agents](local-and-cloud-agents.md). A second comment needs a new yes.

### A run on the user's computer

The Claude thread there waits for Codex, and its reply wakes you. When no thread can wait, Codex can message you itself. In one run that took about 12 seconds from the end of the job, on Windows with Claude Code 2.1.354, while the coordinator had been active about a minute before (observed). The computer must be awake and signed in to Claude. Whether Codex goes on after the thread that started it has closed was not tested.

1. Get the user's yes to automated messages in this conversation, and tell them that these look as if they had typed them. Put it, word for word, and your session id into the brief of the thread that sets this up: a thread there refused to send without it (observed).
2. For that one run, the thread adds `-c 'notify=["<program>","<argument>"]'`. Codex starts the program when its turn ends, with a JSON event as the last argument. In `config.toml` the setting would message you after every Codex turn, the user's own included.
3. The program passes a fixed text and the event's `thread-id` on stdin to `claude -p --cloud <your session id>`. The text says that it is an automated notice and not from the user, because it arrives exactly as if the user had typed it (observed). The event also holds [the prompt and Codex's answer](https://learn.chatgpt.com/docs/config-file/config-advanced), so the program sends and logs nothing from it but the id. Windows limits a command line to [32,767 characters](https://learn.microsoft.com/en-us/windows/win32/api/processthreadsapi/nf-processthreadsapi-createprocessw), so a very long review may keep the program from starting (not tested). The backup check covers that. Keep it and its log outside the repository, and the Claude sign-in on that computer.
4. The thread starts Codex as a process outside its own session. Before the thread closes, it sends you the Codex `thread_id`, the process id and the paths of the event file, answer file and send log. Save them in project memory, and schedule the backup check. Once it has closed, have a new thread confirm that Codex is still running. If it is not and the event file shows no end, tell the user, and follow **When the outcome is unknown** in [local and cloud agents](local-and-cloud-agents.md) before the job is repeated, for example in Codex Cloud if they agree.
5. When a notice names a Codex thread that you saved, have a thread there read that run's result, with those paths in its brief. Any other notice is not about an open job, and a second one for a job you already reported needs nothing.

## Keep the user informed

- Send one combined report instead of a post per thread or Codex run: what is done, what comes next and what the user must decide. A thread's reply wakes you (observed), but a routine result is not by itself a reason to post. Hold results and pictures until the jobs running together are done. A job that ran alone is reported when it finishes.
- Do not let a held result wait longer than about 30 minutes: then report everything finished so far together and name what is still running. Nothing wakes you for this, so when you hold the first result, schedule a message to yourself, and when it arrives report only what the user has not had yet. Without such a tool, or when the scheduling is not confirmed, report what you have before you end the turn.
- Some posts do not wait for the combined report: an answer to the user, a correction, an update you promised, a failure or blocker that changes what the user can expect or must do, a change of plan, a new phase of the whole work, the start of a long wait, and a change to how agents work. Put those that come together in one post.
- Leave out small problems that the agents are fixing themselves.
- When you change how agents work, tell the user when you make the change, whether or not they asked for it: what still works, what is lost and what you have not checked yet, such as whether agents can still run their normal tests. A change to a review, a check or the process needs the user's yes before you make it, so put the same facts in the question.
- Attach the pictures that agents capture, such as screenshots of the work. Ask for them in the thread's brief, and look at each one first: leave out or crop any that show sign-in codes, credentials or unrelated private windows.
- A thread that waits for an approval gets it only inside that thread (documented), so link the user to it.
- The label "interrupted by user" also appeared when the user had stopped nothing (observed). Do not tell them they did.
- Save routes that work, approvals and their limits in project memory, so that a restarted coordinator does not ask again.
