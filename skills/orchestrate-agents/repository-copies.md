# Repository copies on the user's computer

For an agent that needs a repository on a computer the user works on, and for whoever briefs one. A new clone or worktree for every job writes the whole repository and its packages to disk again, gives antivirus software all of it to scan, and tends to stay behind afterwards. So each repository keeps a few permanent **copies** for agents, each a clone or a worktree, and jobs take turns in them.

Steps 1 to 6 do not apply in these cases:

- **A cloud machine that is thrown away afterwards:** clone as usual.
- **The user opened your session in their own folder of the repository, or the app made a worktree for this chat:** work there as they ask, keep the changes you find, and take the care with ignored files that step 4 describes.
- **An experiment, or a skill that asks for a disposable copy:** make a throwaway copy, and delete it yourself once nothing in it is needed.

## Take a copy

1. **Find one.** Use the copy your brief names. Otherwise look in project memory and in the folder where agents keep their work; `git worktree list` shows the other worktrees of a clone. If you know no such folder, ask whoever briefed you, or the user, before you clone. The user's own folder, worktrees that an app made for other chats, and folders that an app or tool runs from are not agents' copies: leave them alone.
2. **Claim it** before you change anything: create the file `agent-job.txt` in the folder that `git rev-parse --absolute-git-dir` prints, with your job, branch and the time. Use a command that fails when the file exists, because then another job has the copy. When you are to continue that very job, replace its claim once whoever briefed you confirms that it has stopped. One agent writes in a copy at a time; agents that only read may share it.
3. **Check for unsaved work** with `git status --long --untracked-files=normal --show-stash` and `git log --oneline --decorate HEAD --branches --not --remotes` (commits on no remote branch).
   - Changed or untracked files, an unfinished operation such as a merge or rebase, or such commits on a detached HEAD: when your job is to continue exactly that work, go on with it as it stands instead of switching in step 4, and give commits on a detached HEAD a branch first. Otherwise remove your claim, leave everything else as it is and take another copy. If your brief named this one, report back instead.
   - Stashes, and such commits on a named branch, survive a switch. Leave them there and carry on.
4. **Switch to the job's branch:** a new one from the current base on the remote (with `--no-track`, so that a push cannot go to the base), or the existing one brought up to date. Git silently replaces an ignored local file, such as `.env`, that the other branch tracks. Give `git switch` and `git merge --ff-only` the option `--no-overwrite-ignore`, which makes them refuse; before any other merge, a rebase or a pull, look for such a file yourself. When Git refuses or you find one, never force it: if this copy cannot serve the job, free it as step 6 says, use another copy and say why in your report. Install packages only when they are missing or the lockfile changed.
5. **When no copy is free, add one permanent copy** where agents keep their work, claim it and go on with step 4. Make it a worktree (`git worktree add --detach`) of a clone that belongs to agents, even one in use, or a new clone when there is none or worktrees fail there. Never attach it to the user's own clone. Give it a lasting name such as `<repository>-2`, not the job's name. Record its path in project memory, never in the repository, or report it to whoever briefed you. For a worktree, record its clone too: it stops working when that clone is deleted.
6. **Leave it ready.** Commit and push as far as you are authorized, stop the programs you started and remove temporary files you made. When everything is committed on a branch, run `git switch --detach --no-overwrite-ignore origin/<default branch>`, so that the next check finds the copy free and your branch can be used elsewhere; if Git refuses, stay on your branch. Remove your claim and keep the copy.

In your report, say what unsaved work or old claim keeps a copy from being used, and ask what should happen to it. Delete a permanent copy, or unsaved work in it or in the user's own folder, only after the user says yes to exactly that.

## Brief several writers

Name a different copy in each brief that writes at the same time. Each agent claims its own, so release yours before you hand a copy over. For a worker that cannot write to `.git`, such as Codex in its sandbox, claim, switch, commit and release for it, and say so in its brief. Where a skill such as [implement-spec](../implement-spec/SKILL.md) asks for a worktree per writer, such a copy on a new branch from the right commit is that worktree. Use worktrees of one clone when that commit or the writers' branches are not pushed.
