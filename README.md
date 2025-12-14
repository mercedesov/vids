# vids

Minimal CLI tool that prints the total duration of all video files in the current directory and its subdirectories.

Example:

$ vids
1h 15m

---

## Requirements

- Python ≥ 3.8
- ffprobe available in PATH

macOS:
brew install ffmpeg

Debian / Ubuntu / Kali:
sudo apt install ffmpeg

---

## Installation

Recommended (CLI tool, isolated):

brew install pipx
pipx ensurepath
pipx install git+https://github.com/USERNAME/vids.git

Local development:

git clone https://github.com/USERNAME/vids.git
cd vids
pipx install .

---

## Usage

Run inside any directory containing videos:

vids

The tool recursively scans the current directory and sums durations of:

.mp4 .mkv .avi .mov .webm .flv .wmv .mpeg .mpg

Output format:

<Nh> <Nm>

If total duration is under one hour, only minutes are shown.

---

## Notes

- Uses ffprobe for accurate duration detection
- Ignores non-video files
- No configuration
- No flags
- No output noise

---

## License

MIT
