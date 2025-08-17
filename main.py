from fastapi import FastAPI
from datetime import datetime, timezone

app = FastAPI()  # <-- This must be defined at the top level

_memory_last_updated = None

@app.post("/save")
def save_timestamp():
    global _memory_last_updated
    _memory_last_updated = datetime.now(timezone.utc).isoformat()
    return {"message": "Data saved", "last_updated": _memory_last_updated}

@app.get("/last-updated")
def get_last_updated():
    return {"last_updated": _memory_last_updated}
