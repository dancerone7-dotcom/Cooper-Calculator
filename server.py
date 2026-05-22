"""
Minimal FastAPI server for the Cooper Test VO2 Max calculator.
Serves the single index.html at /.
"""
import os
from fastapi import FastAPI
from fastapi.responses import FileResponse, HTMLResponse

app = FastAPI()

HERE = os.path.dirname(os.path.abspath(__file__))


@app.get("/")
async def root():
    html_path = os.path.join(HERE, "index.html")
    if os.path.exists(html_path):
        return FileResponse(html_path, media_type="text/html")
    return HTMLResponse("<h1>Cooper Test calculator not found</h1>", status_code=404)


@app.get("/healthz")
async def healthz():
    return {"ok": True}
