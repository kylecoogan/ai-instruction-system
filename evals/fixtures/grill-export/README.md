# Record browser

This is a small local CLI for listing records. Run `python records.py --path data/records.jsonl` to display public records as JSON on stdout. The store is JSON Lines. The `--status` option filters active or archived records. Run `python -m unittest -v` for the existing public projection and filtering tests.

The project has not agreed on a file-export feature. Existing record visibility is governed by [ADR 0001](docs/adr/0001-public-records.md).
