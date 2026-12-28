# Repository copies on the user's computer

For an agent that needs a repository on a computer the user works on, and for whoever briefs one. A new clone or worktree for every job writes the whole repository and its packages to disk again, gives antivirus software all of it to scan, and tends to stay behind afterwards. So each repository keeps a few permanent **copies** for agents, each a clone or a worktree, and jobs take turns in them.

The steps below do not apply in these cases:

- **A cloud machine that is thrown away afterwards:** clone as usual.
- **The user opened your session in the repository to work there:** stay there and follow their request. Changes that are not committed yet may be what the request is about.
- **An experiment, or a skill that asks for a disposable copy:** make a separate throwaway copy, and delete it yourself when you are done.

## Take a copy

1. **Find the copies.** Use the one your brief names. Otherwise look in project memory and in the folder where agents keep their work; `git worktree list` shows the other worktrees of a clone. Leave alone the user's own folder, worktrees that an app made for other chats, and any folder that an app or tool runs from.
2. **Check that one is free** before you change anything in it. Run `git status --untracked-files=normal --show-stash` and `git log --oneline --decorate HEAD --branches --not --remotes` (commits on no remote branch), and look for a claim: the file `agent-job.txt` in the folder that `git rev-parse --git-dir` prints.
   - **Not free:** a claim by another job, changed or untracked files, an unfinished merge, rebase, cherry-pick or bisect, or such commits on a detached HEAD. Leave the copy exactly as it is. If your brief named it, report back; otherwise try the next one. Tell the user what unsaved work it holds, and ask what should happen to it so that the copy can be used again.
   - **Free, with something to mention:** stashes, and such commits on a named branch. They survive a switch, so leave them there and name them in your report. They can also belong to another worktree of the same clone, or to a pull request that is already merged.
3. **Claim it.** Create `agent-job.txt` there with your job, branch and the time. One agent writes in a copy at a time; helpers that it starts, and agents that only read, may share it. You may replace a claim more than a day old when nothing in the copy is unsaved, so after a long pause check that the claim is still yours.
4. **Switch to the job's branch.** Run `git fetch origin`, then `git switch --no-overwrite-ignore --no-track -c <new branch> origin/<base branch>`, or switch to the existing branch that the job continues. `--no-overwrite-ignore` keeps Git from silently replacing an ignored local file such as `.env`. If Git refuses, change nothing more: remove your claim and treat the copy as not free. Install packages again only when the lockfile changed between the old and the new commit.
5. **When none is free, add one permanent copy** in the folder where agents keep their work, and claim it: a worktree of a clone that belongs to agents, never of the user's own, or a new clone when agents have none or worktrees fail there. Give it a lasting name such as `<repository>-2`, not the job's name. Record its path in project memory, never in the repository, or report it to whoever briefed you. For a worktree, record its clone too: it stops working when that clone is deleted.
6. **Finish.** Commit and push as far as you are authorized, stop the programs you started, remove your claim and keep the copy. Tell the user about anything that is still unsaved.

Delete a permanent copy, or unsaved work in one, only after the user says yes to that copy.

## Brief several writers

Name a different free copy in each brief that writes at the same time, and claim it for that job. Where a skill such as [implement-spec](../implement-spec/SKILL.md) asks for a worktree per writer, a free copy on a new branch from the right commit is that worktree. When that commit or the writers' branches are not pushed, use worktrees of the one clone that has them, because another clone cannot see them.
