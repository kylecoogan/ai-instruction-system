# Source provenance

[The migration inventory](upstream.json) identifies the original Pocock Git revision, reviewed files, local destinations and intentional exclusions. [The MIT notice](LICENSE-mattpocock) accompanies the derived work. The [ongoing review register](source-reviews.json) records later reviews, including materials from other publishers. The package uses local skill files at runtime.

## Reproduce the historical migration audit

Use a local Git checkout containing the revision named in the migration inventory. Run `python scripts/validate.py --source-checkout "/path/to/reviewed-source"` from the instruction repository. To inspect the original count, fingerprint and license blob directly, run the following in Python from the same directory.

```python
from pathlib import Path
import json
from scripts.validate import git_blobs, inventory_fingerprint, scoped

archive = json.loads(Path("provenance/upstream.json").read_text(encoding="utf-8"))
tree = git_blobs(Path("/path/to/reviewed-source"), archive["revision"])
skill_files = {name for name in tree if scoped(name)}
companions = {"LICENSE", "docs/engineering/ask-matt.md", "docs/productivity/handoff.md"}
reviewed = {name: tree[name] for name in skill_files | companions}
print(len(reviewed), len(skill_files), sum(name.endswith("/SKILL.md") for name in skill_files))
print(inventory_fingerprint(reviewed), tree["LICENSE"])
```

The fingerprint covers 120 path/blob pairs: the 117 files in the 40 locked skill directories, both companion guides and the license. It detects a dropped, added or substituted record even when the count stays the same. Keep the recorded revision, inventory and license identity available for reproducibility.

## Review a later revision or another source

Use [integrate-instructions](../skills/integrate-instructions/SKILL.md) and its [record procedure](../skills/integrate-instructions/references/source-reviews.md). Compare an update with the appropriate previous revision, examine changed procedures, invocation restrictions, supporting files and licenses, and append the disposition and evidence to the ongoing register. Review additions and removals, including supporting material outside skill folders. Run the offline validator, regression tests and affected [behavioral cases](../evals/README.md). Before committing, run `python scripts/validate.py --base-ref HEAD` to compare the proposed register with the current commit. For a branch under review, supply its comparison commit instead. The prior records must be an unchanged prefix in the same order; new decisions can supersede earlier rows. Omitting the flag checks the current register offline without looking at Git history. Record the scope actually verified.
