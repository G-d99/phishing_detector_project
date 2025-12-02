from fastapi import FastAPI, File, UploadFile
from fastapi.responses import FileResponse, HTMLResponse
from fastapi.staticfiles import StaticFiles
from pathlib import Path
from models import DetectionRequest, DetectionResponse
from detector import detect_threat

app = FastAPI(title="Threat Detection API")

# React 빌드 파일 서빙
frontend_build = Path(__file__).parent.parent / "frontend" / "build"
app.mount("/static", StaticFiles(directory=frontend_build / "static"), name="static")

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

