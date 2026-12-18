import subprocess, os, uuid

def burn_captions(video: str, srt: str, out: str | None = None) -> str:
    out = out or f"outputs/{uuid.uuid4().hex}_captioned.mp4"
    subprocess.run([
        "ffmpeg", "-y", "-i", video,
        "-vf", f"subtitles={srt}:force_style='FontName=Arial,FontSize=20'",
        "-c:v", "libx264", "-preset", "fast", "-crf", "23",
        "-c:a", "copy", out
    ], check=True)
    return out

def extract_audio(video: str, out: str | None = None) -> str:
    out = out or f"outputs/{uuid.uuid4().hex}.wav"
    subprocess.run([
        "ffmpeg", "-y", "-i", video, "-vn",
        "-acodec", "pcm_s16le", "-ar", "16000", out
    ], check=True)
    return out

def make_thumbnail(video: str, out: str | None = None) -> str:
    out = out or f"outputs/{uuid.uuid4().hex}_thumb.jpg"
    subprocess.run([
        "ffmpeg", "-y", "-ss", "00:00:03", "-i", video,
        "-frames:v", "1", "-vf", "scale=1280:-1", out
    ], check=True)
    return out

def safe_edit(video: str, out: str | None = None) -> str:
    """Copyright-avoidance: subtle zoom + hue shift + re-encode."""
    out = out or f"outputs/{uuid.uuid4().hex}_safe.mp4"
    subprocess.run([
        "ffmpeg", "-y", "-i", video,
        "-vf", "scale=iw*1.05:ih*1.05,crop=iw/1.05:ih/1.05,hue=h=2:s=1.05",
        "-c:v", "libx264", "-preset", "fast", "-crf", "22",
        "-c:a", "aac", "-b:a", "128k", out
    ], check=True)
    return out