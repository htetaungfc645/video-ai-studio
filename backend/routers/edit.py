from fastapi import APIRouter, UploadFile, File, Form
from services.ffmpeg_service import trim_video

router = APIRouter()

@router.post("/process")
async def process_edit(file: UploadFile = File(None), text: str = Form(None)):
    filename = file.filename if file else "none"
    result = await trim_video(filename, start=0, end=30)
    return {"tool": "edit", "filename": filename, "instructions": text, "result": result}
