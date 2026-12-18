from fastapi import APIRouter
from pydantic import BaseModel
from deep_translator import GoogleTranslator

router = APIRouter()

class TrBody(BaseModel):
    text: str
    target: str = "my"   # Burmese
    source: str = "auto"

@router.post("/")
def translate(body: TrBody):
    tr = GoogleTranslator(source=body.source, target=body.target)
    return {"translated": tr.translate(body.text)}