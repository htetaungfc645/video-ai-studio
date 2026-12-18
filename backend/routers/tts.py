from fastapi import APIRouter
from pydantic import BaseModel
from gtts import gTTS
import uuid

router = APIRouter()

class TTSBody(BaseModel):
    text: str
    lang: str = "en"
    slow: bool = False

@router.post("/speak")
def speak(body: TTSBody):
    out = f"outputs/{uuid.uuid4().hex}.mp3"
    gTTS(text=body.text, lang=body.lang, slow=body.slow).save(out)
    return {"file": f"/outputs/{out.split('outputs/')[1]}"}