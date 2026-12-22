def handoff_note(chat):
    """Summary plus saved decisions; used when a long chat restarts."""
    return {"summary": chat.get("summary", ""), "decisions": chat.get("decisions", [])}
