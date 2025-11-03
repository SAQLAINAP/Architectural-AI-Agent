"""FastAPI backend for Architectural AI Agent.

Provides endpoints:
- GET  /api/generate      -> returns PNG image (generated plan)
- POST /api/estimate      -> accepts image file, returns estimation JSON
- POST /api/compliance    -> accepts image file, returns compliance JSON

Run with: uvicorn ui.backend:app --reload
"""
from fastapi import FastAPI, UploadFile, File
from fastapi.responses import Response, JSONResponse
from fastapi.middleware.cors import CORSMiddleware
import tempfile
import shutil
import os

from src.generation.infer import generate_plan
from src.estimation.estimator import estimate_materials
from src.compliance.checker import check_compliance

import cv2

app = FastAPI(title="Architectural AI Agent API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/api/health")
def health():
    return {"status": "ok"}


@app.get("/api/generate")
def api_generate():
    """Generate a plan and return PNG bytes."""
    img = generate_plan()
    # encode as PNG
    ok, buf = cv2.imencode(".png", img)
    if not ok:
        return JSONResponse({"error": "failed to encode image"}, status_code=500)
    return Response(content=buf.tobytes(), media_type="image/png")


def _save_upload_file_tmp(upload_file: UploadFile) -> str:
    suffix = os.path.splitext(upload_file.filename)[1] if upload_file.filename else ".png"
    with tempfile.NamedTemporaryFile(delete=False, suffix=suffix) as tmp:
        shutil.copyfileobj(upload_file.file, tmp)
        return tmp.name


@app.post("/api/estimate")
async def api_estimate(file: UploadFile = File(...)):
    path = _save_upload_file_tmp(file)
    try:
        result = estimate_materials(path)
        return JSONResponse(result)
    finally:
        try:
            os.remove(path)
        except Exception:
            pass


@app.post("/api/compliance")
async def api_compliance(file: UploadFile = File(...)):
    path = _save_upload_file_tmp(file)
    try:
        result = check_compliance(path)
        return JSONResponse(result)
    finally:
        try:
            os.remove(path)
        except Exception:
            pass
