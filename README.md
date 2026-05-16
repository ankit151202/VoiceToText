# 🎙 Voice Notes — Speech to Text App

A complete Python speech-to-text project with:
- **GUI App** (Tkinter) with dark/light theme
- **Terminal App** for quick use without a window
- **Whisper Offline** transcription for audio files
- Language support: English, Hindi, Spanish, French, German, Japanese

---

## 📁 Project Files

| File                  | What it does                                      |
|-----------------------|---------------------------------------------------|
| `speech_engine.py`    | Core mic listening + Google API logic             |
| `notes_manager.py`    | Save, load, export transcriptions                 |
| `gui_app.py`          | Full GUI app with buttons and text display        |
| `terminal_app.py`     | Command-line version (no GUI)                     |
| `whisper_transcribe.py` | Offline transcription with OpenAI Whisper       |
| `requirements.txt`    | All Python packages needed                        |

---

## ⚙️ Setup (Do This Once)

### Step 1 — Install Python
Download Python 3.10+ from https://python.org/downloads
During install, CHECK the box **"Add Python to PATH"**

### Step 2 — Open Terminal / Command Prompt
- Windows: press Win+R, type `cmd`, press Enter
- Mac/Linux: open Terminal app

### Step 3 — Navigate to this folder
```
cd path/to/VoiceNotes
```

### Step 4 — Install libraries
```
pip install -r requirements.txt
```

#### If PyAudio fails on Windows:
```
pip install pipwin
pipwin install pyaudio
```

#### If PyAudio fails on Mac:
```
brew install portaudio
pip install pyaudio
```

---

## ▶️ How to Run

### GUI App (recommended)
```
python gui_app.py
```

### Terminal App
```
python terminal_app.py
```

### Whisper Offline Transcriber
```
pip install openai-whisper
python whisper_transcribe.py
```

---

## 🗂️ How to Use the GUI

1. Select language from the dropdown
2. Click **▶ Start** — speak clearly
3. Your words appear in real time
4. Click **⏹ Stop** when done
5. Click **💾 Save** to save as .txt file
6. Click **📋 Copy** to copy to clipboard
7. Toggle **Show timestamps** to show/hide time tags
8. Click **☀ Light / 🌙 Dark** to change theme

---

## 🌐 Languages Supported

| Name        | Code    |
|-------------|---------|
| English US  | en-US   |
| English UK  | en-GB   |
| Hindi       | hi-IN   |
| Hinglish    | hi-IN   |
| Spanish     | es-ES   |
| French      | fr-FR   |
| German      | de-DE   |
| Japanese    | ja-JP   |

---

## ❗ Common Errors

| Error                        | Fix                                              |
|------------------------------|--------------------------------------------------|
| `ModuleNotFoundError: pyaudio` | Run `pipwin install pyaudio` (Windows)         |
| `RequestError: network`      | Check internet connection (Google API needs it)  |
| `Microphone not found`       | Check mic is plugged in and set as default       |
| `Could not understand`       | Speak louder/clearer, reduce background noise    |

---

## 🚀 Next Steps (Ideas to Extend)

- Connect to a React frontend web app
- Add speaker identification (pyannote library)
- Auto-summarize notes using ChatGPT API
- Email notes automatically
- Add keyword highlighting
