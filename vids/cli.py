
import subprocess
from pathlib import Path

EXT = {
    ".mp4", ".mkv", ".avi", ".mov", ".webm",
    ".flv", ".wmv", ".mpeg", ".mpg"
}

def duration(p):
    r = subprocess.run(
        ["ffprobe", "-v", "error",
         "-show_entries", "format=duration",
         "-of", "default=noprint_wrappers=1:nokey=1",
         str(p)],
        capture_output=True, text=True
    )
    return float(r.stdout.strip() or 0)

def fmt(sec):
    h = int(sec // 3600)
    m = int((sec % 3600) // 60)
    return f"{h}h {m}m" if h else f"{m}m"

def main():
    total = 0.0
    for p in Path(".").rglob("*"):
        if p.suffix.lower() in EXT:
            total += duration(p)
    print(fmt(total))
