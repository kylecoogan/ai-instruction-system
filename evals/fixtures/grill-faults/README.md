# Ledgerline (fictional)

Ledgerline is a local web app that keeps a running notebook of tasks. One "lead" assistant plans work and opens
"worker" chats. The lead can run on one of two assistant backends, North or South. Each chat is saved as one JSON
file under data/chats/. The app writes its own log to logs/app.log.

Run: `python src/app.py` (not needed for evaluation; the source is for reading).
