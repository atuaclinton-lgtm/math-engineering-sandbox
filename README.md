# Math & Engineering Sandbox

An open-source, interactive learning web sandbox focused on practical math, logic, and engineering fundamentals for **Mechatronics, Robotics, and Electrical & Electronics** students.

## What's Inside
- **Compartmented Topic Bank (`topics/`)**: Structured JSON lessons across:
  - General Math & Logic (including engineering & robotics math bridges)
  - Mechatronics & Robotics
  - Electrical & Electronics
- **Manifest Builder (`app/build_manifest.py`)**: Scans `topics/` and generates `topics/manifest.json` so the web front-end loads topics automatically.
- **Interactive Web Front-End (`web/index.html`)**: Compartment tabs, search, random topic selection, instant answer checking, hints, deeper breakdowns, and post-help follow-up checks.

## Run Locally
1. Start a local static server from the project root:
   ```powershell
   python -m http.server 8000

