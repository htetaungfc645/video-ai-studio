from fastapi import APIRouter, UploadFile, File, Depends
from scenedetect import detect, ContentDetector
from routers.asr import save_upload
import os, subprocess, uuid

router = APIRouter()

@router.post("/detect")
async def detect_scenes(file: UploadFile = File(...)):
    path = save_upload(file)
    scenes = detect(path, ContentDetector())
    result = [{"start": s.get_seconds(), "end": e.get_seconds()} for s, e in scenes]
    # Extract one keyframe per scene
    frames = []
    for i, (s, e) in enumerate(scenes[:10]):
        mid = (s.get_seconds() + e.get_seconds()) / 2
        out = f"outputs/{uuid.uuid4().hex}_kf{i}.jpg"
        subprocess.run([
            "ffmpeg", "-y", "-ss", str(mid), "-i", path,
            "-frames:v", "1", "-vf", "scale=640:-1", out
        ], check=True)
        frames.append(out)
    return {"scenes": result, "keyframes": frames}