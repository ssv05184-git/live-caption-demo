# live-caption-demo
real-time transcription generation using vosk
# 🎥 Real-Time Video Subtitles with VOSK + Tkinter + VLC

This project provides **real-time speech-to-text subtitles** for any video played in **VLC**, embedded inside a **Tkinter GUI window**.  
Audio is streamed live from the video using **FFmpeg**, processed in real time using the **offline VOSK speech recognition engine**, and displayed as subtitles below the video.

This runs **100% offline**, requires **no GPU**, and works smoothly on most Windows laptops.

---

## 🚀 Features

- 🎬 Embed VLC video player inside a Tkinter window  
- 🗣️ Real-time speech recognition using VOSK  
- 💬 Live subtitles displayed below the video  
- 📝 Automatic transcript collection with timestamps  
- 💾 Subtitles saved to `transcripts.json` on exit  
- ⚡ Low-latency real-time processing  
- 🪟 Full Windows compatibility (Python 3.10 recommended)

---

## 📦 Requirements

### **Python 3.10 or 3.11 (recommended)**  
Python 3.14+ currently breaks many speech/ML packages.

### **Install dependencies**
Run:

```bash
pip install vosk soundfile imageio-ffmpeg numpy pywin32
Tkinter is included by default in Windows Python installations.

🎤 Download VOSK Offline Model

Download the VOSK small English model (≈40MB):

🔗 https://alphacephei.com/vosk/models/vosk-model-small-en-us-0.15.zip

Unzip it to:

D:\overlap_captions\models\vosk-small\


The folder must look like:

vosk-small/
│
├── am/
├── conf/
├── graph/
├── ivector/
├── rescore/
├── LICENSE
├── README
└── model.conf


⚠️ Important:
Do not keep the model inside another nested folder (e.g., vosk-small/vosk-model-small.../am).
Move the subfolders so that the structure above is at the top level.

🖥️ VLC Requirement

Install VLC from:

https://www.videolan.org/vlc/

Default path expected by the script:

C:\Program Files (x86)\VideoLAN\VLC\vlc.exe


Update the path in the script if VLC is installed somewhere else.

▶️ Running the Application

Clone the repository:

git clone https://github.com/<your-username>/<repo-name>
cd <repo-name>


Run the Python script:

python real_time_vosk_subtitles.py


A Tkinter window will open, VLC will embed inside it, and subtitles will appear in real time.

When you close the window:

VLC will close

The script will write all collected transcripts into:

transcripts.json

📁 Suggested Project Structure
project-root/
│
├── README.md
├── real_time_vosk_subtitles.py
│
├── models/
│   └── vosk-small/      # (model files, DO NOT COMMIT)
│
├── transcripts.json     # auto-generated, ignore in Git
│
└── .gitignore

🗂️ Recommended .gitignore
/models/
/transcripts.json
/__pycache__/
/*.pyc
/.venv/
/venv/
/env/


This keeps your repository clean and avoids committing large or auto-generated files.

🛠️ Troubleshooting
⚠️ VLC window does not embed

Make sure VLC path is correct

Ensure VLC isn't already running in the background

Try running Python as Administrator

⚠️ No subtitles appear

Check that FFmpeg is detected (imageio-ffmpeg handles this automatically)

Ensure your VOSK model folder is extracted correctly

Verify your audio is not muted in the video

⚠️ Video plays too fast/slow compared to subtitles

The script includes a timing corrector, but you can adjust the sync code if needed.

🚧 Future Enhancements

Subtitle export to .srt

Speaker diarization

Multi-language VOSK models

Real-time translation subtitles

YouTube-style fade-in / fade-out display

Whisper.cpp backend (when Windows wheels stabilize)

📝 License

This project is provided under the MIT License.
(You may change or remove this section based on your preference.)

💬 Contributions

Pull requests, issues, and feature requests are welcome!
Feel free to fork the project and experiment with subtitle styles, engines, or UI enhancements.


---
