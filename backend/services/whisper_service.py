# backend/services/whisper_service.py
try:
    from faster_whisper import WhisperModel
    _model = None
    def get_model():
        global _model
        if _model is None:
            _model = WhisperModel("base", device="cpu", compute_type="int8")
        return _model
    def transcribe(path: str, language: str | None = None):
        model = get_model()
        segments, info = model.transcribe(path, language=language, beam_size=5)
        out = [{"start": round(s.start, 2), "end": round(s.end, 2), "text": s.text.strip()} for s in segments]
        return {"language": info.language, "duration": info.duration, "segments": out}
except ImportError:
    def transcribe(path: str, language: str | None = None):
        return {"error": "faster-whisper not installed on this server. Use cloud ASR API instead."}
