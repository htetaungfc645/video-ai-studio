from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from routers import auth, asr, edit, tts, scene, translate, seo
import os

app = FastAPI(title="Video AI Studio API", version="1.0.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # lock down in production
    allow_methods=["*"],
    allow_headers=["*"],
)

os.makedirs("uploads", exist_ok=True)
os.makedirs("outputs", exist_ok=True)
app.mount("/outputs", StaticFiles(directory="outputs"), name="outputs")

app.include_router(auth.router,      prefix="/api/auth",      tags=["auth"])
app.include_router(asr.router,       prefix="/api/asr",       tags=["asr"])
app.include_router(edit.router,      prefix="/api/edit",      tags=["edit"])
app.include_router(tts.router,       prefix="/api/tts",       tags=["tts"])
app.include_router(scene.router,     prefix="/api/scene",     tags=["scene"])
app.include_router(translate.router, prefix="/api/translate", tags=["translate"])
app.include_router(seo.router,       prefix="/api/seo",       tags=["seo"])

@app.get("/")
def root():
    return {"status": "ok", "service": "Video AI Studio"}