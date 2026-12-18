from fastapi import APIRouter, UploadFile, File, Depends, HTTPException
from sqlalchemy.orm import Session
from database import get_db
from models import User, Job
from auth import get_current_user
from services.whisper_service import transcribe
import shutil, uuid, json, os

router = APIRouter()

def save_upload(file: UploadFile) -> str:
    fname = f"uploads/{uuid.uuid4().hex}_{file.filename}"
    with open(fname, "wb") as f:
        shutil.copyfileobj(file.file, f)
    return fname

def charge(db: Session, user: User, amount: int):
    if user.credits < amount:
        raise HTTPException(402, "Not enough credits")
    user.credits -= amount
    db.commit()

@router.post("/transcribe")
async def do_asr(
    file: UploadFile = File(...),
    db: Session = Depends(get_db),
    user: User = Depends(lambda: None)  # replace with real dep
):
    path = save_upload(file)
    charge(db, user, 5)
    job = Job(user_id=user.id, tool="asr", status="running", input_path=path, cost=5)
    db.add(job); db.commit(); db.refresh(job)
    try:
        result = transcribe(path)
        job.result_json = json.dumps(result)
        job.status = "done"
        db.commit()
        return {"job_id": job.id, **result}
    except Exception as e:
        job.status = "failed"; db.commit()
        raise HTTPException(500, str(e))