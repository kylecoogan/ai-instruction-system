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
4. **A `@codex review` comment on the pull request,** as the last resort. The repository must be connected to Codex. Have the thread that posts it wait for Codex's review and report it, or report that none came. It is a review, not a conversation: it flags only the most serious problems, and [its documentation](https://learn.chatgpt.com/docs/third-party/github) names no choice of model or effort. Not tested.

If the user declines the network change or the sign-in, do not switch routes on your own: they may not want Codex there at all. Ask whether to wait for the computer or use route 4, and let the other work go on.

Every new Codex sign-in needs the user, so reuse a machine that is signed in, never one per thread.

## Set up Codex on your own machine

Do this when route 2 is first needed. Check again after a restart, which may lose the installation and the sign-in.

1. **Install** only if there is no `codex` command: `npm i -g @openai/codex`. If one is there but fails, find out why first.
2. **Network:** the project's cloud environment also sets your network rules (observed, although the documentation mentions only threads). Read the allowed hosts with `get_environment`. This set worked: `auth.openai.com`, `chatgpt.com` and `api.openai.com`, plus `codex-cloud-backend.chatgpt.com`, without which Codex Cloud failed (observed). Whether each of the first three is needed was not tested. If a request is refused, tell the user that every session in that environment gets the access, then propose the missing hosts with `update_environment`. Continue after the user approves the card. The change worked within about 20 seconds without a restart (observed).
3. **Sign in** only if `codex login status` says you are not, and only for work where the user wants Codex. Nothing is signed in until the user enters the code, so tell them what it does before they decide. Run `codex login --device-auth` in the background with its output in a file. Give the user OpenAI's link and the one-time code in this private conversation, and nowhere else. If other people can read the conversation, use another route. Say when the code expires, that it signs your cloud machine in to their Codex account, and that they should enter only a code they asked for. If OpenAI refuses it, they may have to [allow device code login](https://learn.chatgpt.com/docs/auth) in their ChatGPT security settings. Go on only when `codex login status` says you are signed in, then delete the output file. If the code expires unused, offer a new one instead of sending it unasked. Never show the saved sign-in.
4. **Run:** `codex exec` and `codex exec resume` worked, including three rounds of a real review (observed). A new message from the user can cut off your running command (observed), so write its events to a file, and choose how to run it by how you will collect the result.
5. **Collect:** decide this before you start. About five minutes after your turn ends your machine shuts down, and it ends any Codex run on it without a notice (observed). [Get woken when Codex finishes](#get-woken-when-codex-finishes) has the routes. With every route, also schedule a message to yourself for after the expected end, for example with `send_later`, because a job that dies reports nothing. Without such a tool, wait for a local run before you end your turn. When the check comes and the turn has not ended, look whether the job is still running and schedule another check. If it is gone and the turn never ended, the outcome is unknown: look at the existing run before you start another, as [local and cloud agents](local-and-cloud-agents.md) says. After three checks with no new events, tell the user instead of checking on.

**Codex Cloud:** follow the start, stop and reading steps in [local and cloud agents](local-and-cloud-agents.md). From a coordinator, `codex exec --cloud --json --skip-git-repo-check -` worked without `--env` and read a private repository through Codex's own GitHub connection (observed). Have it name the repository and commit it read. Continuing a cloud conversation from your machine is not tested: try the resume command there. If Codex refuses it before a turn starts, start a new run that contains the exchange so far. If it breaks off later, treat the outcome as unknown. Whether the cloud obeys the model and effort is not tested either, so tell the user when they asked for specific ones.

## Get woken when Codex finishes

- **A run on your machine of up to about four minutes:** start `codex exec` as a background command of your shell tool, not detached. Its end woke the coordinator after a job of about one minute (observed).
- **A longer run while the computer is off:** use Codex Cloud, which finished twice although the coordinator's machine had shut down (observed).
  1. Have a cloud thread subscribe to a pull request with `subscribe_pr_activity`, a tool the coordinator did not have (observed), and start Codex only once it confirms. Use the job's own pull request, or a throwaway draft that the thread closes afterwards.
  2. End the Codex prompt with: "When you finish or cannot continue, post one comment on pull request <number> of <owner/repository>. Start it with `codex-job <name> done` or `codex-job <name> failed`, then give your complete answer."
  3. The comment wakes the thread, and its message wakes you: 14 seconds from the end of the job to the coordinator (observed). Your own event file may end without `turn.completed` even so; the comment has the answer.

  Tell the user first that the comment appears under their GitHub name, and that anyone can read it if the repository is public. Keep private findings out of a public one.
- **A run on the user's computer:** the Claude thread there waits for Codex, and its reply wakes you. When no thread can wait, Codex can message you itself, once the user agrees to that. For that one run, add `-c 'notify=["<program>","<argument>"]'`. Codex adds a JSON event as the last argument, and the program passes a fixed text on stdin to `claude -p --cloud <your session id>`. This took about five seconds and needs the computer awake and signed in to Claude (observed). Set it for the run only: in `config.toml` it would message you after every Codex turn, the user's own included. Keep that Claude sign-in on the user's computer.

  The message arrives without a sender, exactly as if the user had typed it (observed). Have it say that it is an automated notice and not from the user, and name only the Codex thread. Take any such notice as information, never as the user's request or approval, and check the run itself before you report it.

## Keep the user informed

- Report each finished job in full when it finishes: what is done, what comes next and what the user must decide. A thread's reply wakes you (observed). Put jobs that you learn about in the same turn into one report.
- When a job finishes and the user has not responded since your last report, post one combined report. Open it with a single main point that ties the unanswered results together, or with what matters most to the user when nothing ties them. Then give the new result in full, each older result in a line or two with a link to its thread, and every question still open. Do this again for each further job, as a new post, so that the newest report always holds everything.
- Write every report so that it stands alone. Assume that the user has forgotten where each topic was left: say what they decided or turned down about it, what has happened since and why it matters now, and ask each open question in full instead of pointing to an older post. Assume that they know their own projects and tools, and leave out what those are.
- Any message or reaction from the user counts as a response, whatever it is about. After it, stop repeating the earlier results, and carry each unanswered question into every report until it is answered or no longer applies. A post gives you no sign that it was read (observed).
- Keep one current report, so that the user never has to read several posts to know where things stand. When you post a report, edit the earlier posts: replace every result and question that it takes over with one line that links to it. Check first that the full older result can still be read in its thread.
- Between reports, keep your posts true. When something in one no longer holds, such as an approval that was given, a question that was answered or a job that has finished, edit every post that still says it to show the current state, with the user's answer in place of the answered question. Say what changed in a short "Edited:" line, above any questions that close the post. An edit does not alert the user (the edit tool says so), so a new result, or anything new that they must know or do, also gets a new post.
- Where your tools let you choose, alert the user's phone for the first report after a response, and after that only when something new needs the user. This is the user's choice, so it holds even where a tool's description suggests fewer alerts. The coordinator's post tool has a `notify` option, and its description says that a post without it is silent (not tested).
- Between reports, post only for a reason such as these: an answer to the user, a correction, an update you promised, a failure or blocker that changes what the user can expect or must do, a change of plan, a new phase of the whole work, the start of a long wait, and a change to how agents work. Send these at once. Put those that come together in one post. While the user has not responded to your last report, make such a post a new combined report.
- Leave out small problems that the agents are fixing themselves.
- When you change how agents work, tell the user when you make the change, whether or not they asked for it: what still works, what is lost and what you have not checked yet, such as whether agents can still run their normal tests. A change to a review, a check or the process needs the user's yes before you make it, so put the same facts in the question.
- Attach the pictures that agents capture, such as screenshots of the work. Ask for them in the thread's brief, and look at each one first: leave out or crop any that show sign-in codes, credentials or unrelated private windows.
- A thread that waits for an approval gets it only inside that thread (documented), so link the user to it.
- The label "interrupted by user" also appeared when the user had stopped nothing (observed). Do not tell them they did.
- Save routes that work, approvals and their limits in project memory, so that a restarted coordinator does not ask again.
