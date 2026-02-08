from fastapi import APIRouter, UploadFile, File
from services.face_analyzer import analyze_video

router = APIRouter()

@router.post("/upload-interview")
async def upload_video(file: UploadFile = File(...)):
    path = f"data/videos/{file.filename}"

    with open(path, "wb") as f:
        f.write(await file.read())

    score = analyze_video(path)
    return {"interview_score": score}
