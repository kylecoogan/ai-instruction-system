# Repository copies on the user's computer

For an agent that needs a repository on a computer the user works on, and for whoever briefs one. A new copy for every job writes thousands of files, installs the packages again and is left behind afterwards, and antivirus software scans every file written. So each repository keeps a few permanent **copies** for agents, each a clone or a worktree, and jobs take turns in them.

On a cloud machine that is thrown away afterwards, clone as usual. For an experiment that must be cut off from the real repository, still make a separate throwaway copy.

1. **Find one.** If your session was opened in a copy of the repository, or your brief names one, use that. Otherwise look in project memory, then in the folder where agents keep their work; `git worktree list` shows the other worktrees of a clone. Leave alone the folder the user works in, and any folder an installed app or another tool runs from, unless the user names it for this job.
2. **Take one that is free.** One agent works in a copy at a time. A coordinator names a different copy in each brief that runs at the same time. Without a brief, a copy counts as taken when another session is running in it or it fails the check in step 3.
3. **Check for unsaved work** before you switch branches: `git status --short`, `git stash list` and `git log --oneline HEAD --branches --not --remotes` (commits on no remote branch).
   - Uncommitted or untracked files, or such commits on a detached HEAD: leave the copy exactly as it is, take another one and tell the user what is in it.
   - Such commits on a named branch, or stashes: they survive a switch, so you may use the copy. Leave them there and mention them in your report.
4. **Start fresh:** `git fetch origin`, then `git switch --no-track -c <new branch> origin/<base branch>`. Install packages again only when the lockfile differs from what is installed.
5. **When no copy is free, add one more permanent copy** beside the others: a worktree of an existing clone, or a clone where worktrees do not work. Give it a lasting name such as `<repository>-2`, not the job's name, and record where it is in project memory. For a worktree, record the clone it came from too: it stops working when that clone is deleted.
6. **Leave it ready for the next job:** commit and push your work as far as you are authorized, stop the programs you started there, and tell the user about anything still unsaved. Keep the copy.

A skill that gives each writer its own worktree, such as [implement-spec](../implement-spec/SKILL.md), can use these copies: a free one on a new branch from the right commit is a fresh worktree. Delete a copy, or unsaved work in one, only after the user says yes to that copy.
