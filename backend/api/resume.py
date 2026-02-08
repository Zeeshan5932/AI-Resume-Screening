from fastapi import APIRouter, UploadFile
from services.resume_parser import parse_resume
from services.keyword_extractor import extract_keywords




router = APIRouter()

@router.post("/upload-resume")
async def upload_resume(file: UploadFile):
    path = f"backend/data/resumes/{file.filename}"
    with open(path, "wb") as f:
        f.write(await file.read())

    text = parse_resume(path)
    keywords = extract_keywords(text)

    return {
        "keywords": keywords,
        "proceed_to_interview": True
    }
