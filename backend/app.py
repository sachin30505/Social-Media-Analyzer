from pathlib import Path
from uuid import uuid4

from fastapi import FastAPI, File, HTTPException, UploadFile
from fastapi.middleware.cors import CORSMiddleware

from analyzer import analyze_content
from config import ALLOWED_EXTENSIONS, MAX_UPLOAD_SIZE, UPLOAD_FOLDER
from ocr import extract_image_text
from pdf_parser import extract_pdf_text

app = FastAPI(title="Social Media Content Analyzer")
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173", "http://127.0.0.1:5173"],`r`n    allow_origin_regex=r"https://.*\.vercel\.app",
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
UPLOAD_FOLDER.mkdir(parents=True, exist_ok=True)


@app.get("/")
def home():
    return {"message": "Social Media Content Analyzer API is running"}


@app.post("/analyze")
async def analyze(file: UploadFile = File(...)):
    if not file.filename:
        raise HTTPException(status_code=400, detail="Choose a PDF or image to upload.")
    extension = Path(file.filename).suffix.lower()
    if extension not in ALLOWED_EXTENSIONS:
        raise HTTPException(status_code=415, detail="Supported files: PDF, PNG, JPG, JPEG, and WEBP.")

    path = UPLOAD_FOLDER / f"{uuid4().hex}{extension}"
    try:
        contents = await file.read()
        if not contents:
            raise HTTPException(status_code=400, detail="The uploaded file is empty.")
        if len(contents) > MAX_UPLOAD_SIZE:
            raise HTTPException(status_code=413, detail="Files must be 10 MB or smaller.")
        path.write_bytes(contents)
        text = extract_pdf_text(path) if extension == ".pdf" else extract_image_text(path)
        return {"success": True, "filename": file.filename, "text": text, "analysis": analyze_content(text)}
    except HTTPException:
        raise
    except ValueError as error:
        raise HTTPException(status_code=422, detail=str(error)) from error
    except Exception as error:
        raise HTTPException(status_code=500, detail="Unable to analyze this file. Please try another document.") from error
    finally:
        await file.close()
        path.unlink(missing_ok=True)
