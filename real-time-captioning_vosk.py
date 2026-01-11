import subprocess
import time
import tkinter as tk
from tkinter import Label
import win32gui
import win32con
import win32process
import ctypes
import threading
import numpy as np
import os
import json
import imageio_ffmpeg
from vosk import Model, KaldiRecognizer

# =====================================================
# PATH CONFIG
# =====================================================
player_path = r"C:\Program Files (x86)\VideoLAN\VLC\vlc.exe"
video_path = r"C:\Users\Srividya V\Downloads\AI Agents Explained_ A Comprehensive Guide for Beginners.mp4"

model_path = r"D:\overlap_captions\models\vosk-small"   # <-- set your path here

ffmpeg_path = imageio_ffmpeg.get_ffmpeg_exe()

# =====================================================
# VALIDATE
# =====================================================
if not os.path.exists(player_path):
    raise FileNotFoundError("VLC not found.")

if not os.path.exists(video_path):
    raise FileNotFoundError("Video not found.")

if not os.path.exists(model_path):
    raise FileNotFoundError("VOSK model not found.")

# =====================================================
# LAUNCH VLC
# =====================================================
player = subprocess.Popen([player_path, video_path])
time.sleep(1)

# =====================================================
# FIND WINDOW BY PID
# =====================================================
def find_window_by_pid(pid):
    hwnds = []
    def cb(hwnd, extra):
        _, p = win32process.GetWindowThreadProcessId(hwnd)
        if p == pid and win32gui.IsWindowVisible(hwnd):
            hwnds.append(hwnd)
        return True
    win32gui.EnumWindows(cb, None)
    return hwnds[0] if hwnds else None

hwnd = find_window_by_pid(player.pid)
if not hwnd:
    player.terminate()
    raise Exception("Could not find VLC window.")

# =====================================================
# TKINTER
# =====================================================
root = tk.Tk()
root.title("Real-time Subtitles (VOSK)")
root.geometry("1000x700")
root.attributes("-topmost", True)

def on_close():
    global running
    running = False
    try: player.terminate()
    except: pass
    
    # Export transcripts to JSON
    if transcripts:
        output_file = "transcripts.json"
        with open(output_file, "w", encoding="utf-8") as f:
            json.dump(transcripts, f, indent=2, ensure_ascii=False)
        print(f"✓ Transcripts exported to {output_file}")
    
    root.destroy()

root.protocol("WM_DELETE_WINDOW", on_close)

frame_video = tk.Frame(root, width=1000, height=600, bg="black")
frame_video.pack(fill="both", expand=False)
frame_video.pack_propagate(False)

frame_subs = tk.Frame(root, height=100, bg="black")
frame_subs.pack(fill="x", side="bottom")
frame_subs.pack_propagate(False)

root.update()

# =====================================================
# EMBED VLC WINDOW
# =====================================================
SetParent = ctypes.windll.user32.SetParent
SetParent(hwnd, frame_video.winfo_id())

style = win32gui.GetWindowLong(hwnd, win32con.GWL_STYLE)
style &= ~win32con.WS_CAPTION
win32gui.SetWindowLong(hwnd, win32con.GWL_STYLE, style)

def resize_player():
    try:
        win32gui.MoveWindow(hwnd, 0, 0, frame_video.winfo_width(), frame_video.winfo_height(), True)
    except:
        pass
    root.after(100, resize_player)

resize_player()

# =====================================================
# SUBTITLE LABEL & TRANSCRIPT STORAGE
# =====================================================
subtitle_label = Label(
    frame_subs, text="Loading VOSK model...",
    fg="white", bg="black",
    font=("Segoe UI", 12, "bold"), wraplength=900, justify="center"
)
subtitle_label.pack(pady=10, padx=20)

# Storage for all transcriptions
transcripts = []

# =====================================================
# REAL-TIME TRANSCRIPTION (VOSK)
# =====================================================
running = True

def start_vosk():
    global running

    subtitle_label.config(text="Loading VOSK model...")
    root.update()

    model = Model(model_path)
    rec = KaldiRecognizer(model, 16000)

    subtitle_label.config(text="Model ready. Transcribing...")
    root.update()

    cmd = [
        ffmpeg_path,
        "-i", video_path,
        "-vn",
        "-ac", "1",
        "-ar", "16000",
        "-f", "s16le",
        "-"
    ]

    process = subprocess.Popen(cmd, stdout=subprocess.PIPE, stderr=subprocess.DEVNULL)

    # Timing control for sync
    start_time = time.time()
    audio_time = 0.0  # Track audio playback time in seconds
    AUDIO_CHUNK_SIZE = 4000  # bytes
    SAMPLE_RATE = 16000
    BYTES_PER_SAMPLE = 2  # 16-bit audio
    seconds_per_chunk = AUDIO_CHUNK_SIZE / (SAMPLE_RATE * BYTES_PER_SAMPLE)

    while running:
        data = process.stdout.read(AUDIO_CHUNK_SIZE)
        if not data:
            break

        # Advance audio timeline
        audio_time += seconds_per_chunk

        # Calculate how long we should have been running
        expected_time = audio_time
        actual_time = time.time() - start_time

        # If we're running too fast, sleep to catch up with real-time playback
        time_diff = expected_time - actual_time
        if time_diff > 0:
            time.sleep(time_diff * 0.5)  # 0.5 factor to slightly speed up catch-up

        if rec.AcceptWaveform(data):
            result = json.loads(rec.Result())
            text = result.get("text", "").strip()

            if text:
                print(f"[{audio_time:.1f}s] {text}")
                # Store transcript with timestamp
                transcripts.append({"time": audio_time, "text": text})
                # Show only current subtitle
                root.after(0, lambda t=text: subtitle_label.config(text=t))
        else:
            partial = json.loads(rec.PartialResult()).get("partial", "")
            if partial:
                # Show partial (intermediate) text
                root.after(0, lambda t=partial: subtitle_label.config(text=t))

    process.terminate()
    root.after(0, lambda: subtitle_label.config(text="Stopped."))

threading.Thread(target=start_vosk, daemon=True).start()

# =====================================================
# RUN APP
# =====================================================
root.mainloop()
