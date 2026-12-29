"""Account status placeholders; no login or session handling is enabled."""

def status():
    return {"module": "account", "ready": False, "message": "Not configured"}
