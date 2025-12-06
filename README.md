🔥 Local YouTube Downloader — Private & Offline Web UI

A beautiful iOS liquid-glass style Web UI for downloading YouTube videos (MP4) and audio (MP3) — fully offline, private, and portable.

No servers, no external API, no history saved — everything runs only on your device, even without internet.

✨ Features
Feature	Status
Web UI for Phone + Desktop	✔

Download MP4 & MP3	✔
Quality Control (144p → 4K / 64kbps → 320kbps)	✔
Supports multiple links / playlists	✔
Auto-detect FFmpeg	✔
No Python installation of yt-dlp required	✔
100% Offline & Private	✔
🔒 Why this project is special

Unlike online YouTube download sites:

They track your video links

Show ads / malware

Save history on servers

This project:

Works offline

Saves nothing

No analytics / logging

Fully private

📁 Folder Structure
📦 project-root
├─ app.py
├─ templates/
│   └─ index.html
├─ yt_dlp/                 ← yt-dlp Python module (required)
├─ ffmpeg-2025-.../        ← FFmpeg folder (required)
└─ downloads/             ← Output folder (auto-created)

⚠️ Important

Do not install yt-dlp via pip

Just copy the yt_dlp folder beside app.py

Do not move anything inside the FFmpeg folder

🚀 How to Run
1️⃣ Install the only dependency
pip install flask

2️⃣ Start backend
python app.py

3️⃣ Open browser
http://127.0.0.1:5000


Paste YouTube links → Select MP4 or MP3 → Choose Quality → Download

⚙️ Supported Platforms
Platform	Status
Windows	✔
Linux	✔
Termux Android	✔
Pydroid Android	✔
macOS	✔ (tested with local FFmpeg folder)
📝 Notes

Playlists and multiple URLs separated by space or newline are supported

If 4K video has no sound, FFmpeg auto-merges audio and video

Output files are saved in the downloads/ folder automatically

🤝 Credits
Project	Link
yt-dlp	https://github.com/yt-dlp/yt-dlp

FFmpeg	https://ffmpeg.org/

This project simply wraps them into a modern, mobile-friendly and fully private UI.

⭐ Future Improvements (Planned)

Live download progress bar (%)

Thumbnail + title preview before downloading

Dark / Light theme toggle

Multi-download queue with history

Windows standalone .exe version

Android .apk build

If you like this project, please give a ⭐ on GitHub — it motivates further development 🙌