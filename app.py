import os
import sys
from flask import Flask, render_template, request, jsonify

# --- Setup folder paths ---
base_dir = os.path.dirname(os.path.abspath(__file__))
from yt_dlp import YoutubeDL   # import from pip

app = Flask(__name__, template_folder=os.path.join(base_dir, "templates"))

# downloads folder
download_path = os.path.join(base_dir, "downloads")
os.makedirs(download_path, exist_ok=True)

# detect ffmpeg folder automatically
ffmpeg_path = None
for d in os.listdir(base_dir):
    full = os.path.join(base_dir, d)
    if d.startswith("ffmpeg") and os.path.isdir(full):
        win_ffmpeg = os.path.join(full, "bin", "ffmpeg.exe")
        nix_ffmpeg = os.path.join(full, "ffmpeg")
        if os.path.exists(win_ffmpeg):
            ffmpeg_path = win_ffmpeg
        elif os.path.exists(nix_ffmpeg):
            ffmpeg_path = nix_ffmpeg
        break


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/api/download", methods=["POST"])
def api_download():
    data = request.get_json(force=True)
    links_raw = (data.get("links") or "").strip()
    mode = data.get("mode") or "video"      # "video" or "audio"
    quality = data.get("quality") or "auto" # "auto", or 720p/1080p/128k etc.

    if not links_raw:
        return jsonify({"success": False, "message": "No links provided"}), 400

    url_list = links_raw.split()
    downloaded = []
    errors = []

    # base FFmpeg config
    ydl_opts = {
        "ffmpeg_location": ffmpeg_path,
        "outtmpl": os.path.join(download_path, "%(title)s.%(ext)s"),
        "merge_output_format": "mp4",
    }

    # -------------------- AUDIO (MP3) --------------------
    if mode == "audio":
        ydl_opts["format"] = "bestaudio/best"
        if quality == "auto":
            ydl_opts["postprocessors"] = [{"key": "FFmpegExtractAudio", "preferredcodec": "mp3"}]
        else:
            ydl_opts["postprocessors"] = [{
                "key": "FFmpegExtractAudio",
                "preferredcodec": "mp3",
                "preferredquality": quality.replace("k", ""),  # e.g. 128k → "128"
            }]

    # -------------------- VIDEO (MP4) --------------------
    else:
        if quality == "auto":
            ydl_opts["format"] = "bestvideo+bestaudio/best"
        else:
            # e.g. 720p → best video with height <= 720 + best audio
            height = quality.replace("p", "")
            ydl_opts["format"] = f"(bestvideo[height<={height}]+bestaudio)/best"

    try:
        with YoutubeDL(ydl_opts) as ydl:
            for url in url_list:
                try:
                    ydl.download([url])
                    downloaded.append(url)
                except Exception as e:
                    errors.append({"url": url, "error": str(e)})
    except Exception as e:
        return jsonify({"success": False, "message": str(e)}), 500

    return jsonify({
        "success": True,
        "downloaded_count": len(downloaded),
        "downloaded": downloaded,
        "errors": errors,
        "download_folder": download_path,
    })


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000, debug=True)
