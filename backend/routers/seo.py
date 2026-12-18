from fastapi import APIRouter
from pydantic import BaseModel
import os, httpx

router = APIRouter()

class SEOBody(BaseModel):
    transcript: str
    topic: str = ""

PROMPT = """You are an SEO expert for YouTube.
Given this transcript, return STRICT JSON with keys:
title (max 70 chars), description (max 500 chars),
tags (array of 10), chapters (array of {time, title}).
Transcript: {t}
Topic: {topic}"""

@router.post("/generate")
async def gen(body: SEOBody):
    api_key = os.getenv("OPENAI_API_KEY")
    if not api_key:
        return {"error": "OPENAI_API_KEY not set"}
    async with httpx.AsyncClient(timeout=60) as c:
        r = await c.post(
            "https://api.openai.com/v1/chat/completions",
            headers={"Authorization": f"Bearer {api_key}"},
            json={
                "model": "gpt-4o-mini",
                "messages": [{"role": "user",
                    "content": PROMPT.format(t=body.transcript[:4000], topic=body.topic)}],
                "response_format": {"type": "json_object"}
            }
        )
        data = r.json()
        return data["choices"][0]["message"]["content"]