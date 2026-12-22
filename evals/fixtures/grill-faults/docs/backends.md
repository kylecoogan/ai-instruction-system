# Backends

- North and South are both supported for the lead chat.
- The prompt bar has a backend picker. Each backend keeps its own session id in the chat file.
- When the lead switches back to a backend it used before, that backend resumes its old session and receives every
  message it missed, with no size limit (src/lead.py, catch_up()).
- A backend that was never used gets the raw chat history cut at HISTORY_LIMIT characters. Saved decisions are not
  included.
- A "hand-off note" (summary + saved decisions) already exists and is used when a long chat restarts (src/handoff.py).
