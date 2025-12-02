from fastapi import FastAPI, File, UploadFile
from fastapi.responses import FileResponse, HTMLResponse
from fastapi.staticfiles import StaticFiles
from fastapi.middleware.cors import CORSMiddleware
from pathlib import Path
import os

from models import DetectionRequest, DetectionResponse
from detector import detect_threat

app = FastAPI(title="Threat Detection API")

# 프론트엔드 build 경로 (Render에서도 동작)
frontend_build = Path(__file__).parent.parent / "frontend" / "build"

# static 디렉토리 mount (없으면 mount 안 함)
static_dir = frontend_build / "static"
if static_dir.exists():
    app.mount("/static", StaticFiles(directory=static_dir), name="static")

@app.get("/", response_class=HTMLResponse)
async def root():
    index_file = frontend_build / "index.html"
    return FileResponse(index_file)

# JSON 탐지 API
@app.post("/detect", response_model=DetectionResponse)
async def detect_json(request: DetectionRequest):
    return detect_threat(input_text=request.input_text)

# 파일 업로드 탐지 API
@app.post("/detect-file", response_model=DetectionResponse)
async def detect_file(file: UploadFile = File(...)):
    content = await file.read()
    return detect_threat(input_text=content.decode(errors="ignore"))

# CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Render 포트 적용
if __name__ == "__main__":
    import uvicorn
    port = int(os.environ.get("PORT", 8000))
    uvicorn.run(app, host="0.0.0.0", port=port)
