import subprocess, uuid

def trim_video(video: str, start: float = 0, duration: float = 10, out: str | None = None) -> str:
    """Cut a clip from `start` for `duration` seconds."""
    out = out or f"outputs/{uuid.uuid4().hex}_trim.mp4"
    subprocess.run([
        "ffmpeg", "-y", "-ss", str(start), "-i", video,
        "-t", str(duration), "-c:v", "libx264", "-preset", "fast",
        "-c:a", "aac", out
    ], check=True)
    return out
