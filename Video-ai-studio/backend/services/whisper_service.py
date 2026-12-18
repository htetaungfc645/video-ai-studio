from faster_whisper import WhisperModel
import os

_model = None

def get_model():
    global _model
    if _model is None:
        # "base" = fast, "medium" = balanced, "large-v3" = best (needs GPU)
        _model = WhisperModel("base", device="cpu", compute_type="int8")
    return _model

def transcribe(path: str, language: str | None = None):
    model = get_model()
    segments, info = model.transcribe(path, language=language, beam_size=5)
    out = []
    for s in segments:
        out.append({
            "start": round(s.start, 2),
            "end":   round(s.end, 2),
            "text":  s.text.strip()
        })
    return {"language": info.language, "duration": info.duration, "segments": out}