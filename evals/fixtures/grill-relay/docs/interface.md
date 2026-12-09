# Relay interface notes

The existing custom interface shows local and hosted threads, has a task queue, and can reopen a saved local conversation using Relay's checkpoint files. It displays token totals from the importer. The current notification bridge runs only while the desktop process is alive. The experimental evaluation panel shows a manual rating but has no replay executor. These notes are the project's design and implementation inventory, not an end-to-end test report.
