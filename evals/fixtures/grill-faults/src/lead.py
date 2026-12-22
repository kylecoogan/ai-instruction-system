HISTORY_LIMIT = 40000

def catch_up(chat, backend):
    """Return the prompt a backend receives when the lead switches to it."""
    session = chat["sessions"].get(backend)
    if session:
        missed = [m for m in chat["messages"] if m["id"] > session["last_seen"]]
        return {"resume": session["id"], "messages": missed}  # no size limit
    text = "\n".join(m["text"] for m in chat["messages"])
    return {"resume": None, "history": text[-HISTORY_LIMIT:]}
