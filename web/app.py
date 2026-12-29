"""Small public web entrypoint for the PULSE connection UI.

This serves only the static prototype. It deliberately does not collect Telegram
phone numbers, login codes, passwords, or session strings.
"""
from pathlib import Path

from fastapi import FastAPI
from fastapi.responses import FileResponse, JSONResponse

app = FastAPI(title="PULSE SELFBOT", docs_url=None, redoc_url=None)
PAGE = Path(__file__).with_name("connection.html")


@app.get("/", include_in_schema=False)
async def home():
    if not PAGE.is_file():
        return JSONResponse({"status": "unavailable"}, status_code=503)
    return FileResponse(PAGE, media_type="text/html; charset=utf-8")


@app.get("/healthz", include_in_schema=False)
async def health():
    return {"status": "ok", "service": "pulse-selfbot-web"}
