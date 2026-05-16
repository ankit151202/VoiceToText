"""
advanced_whisper_transcribe.py
------------------------------
Advanced Offline Speech Recognition using OpenAI Whisper

Features:
✔ Offline transcription
✔ Multiple Whisper models
✔ Record microphone audio
✔ Real-time progress messages
✔ Auto language detection
✔ Export TXT / JSON
✔ Colored terminal UI
✔ Better error handling
✔ Audio file support
✔ Transcript statistics

Supported formats:
.wav .mp3 .m4a .ogg .flac

Install:
    pip install openai-whisper
    pip install sounddevice scipy numpy

Run:
    python advanced_whisper_transcribe.py
"""

import os
import sys
import json
import time
import datetime

# ─────────────────────────────────────────────
# OPTIONAL IMPORTS
# ─────────────────────────────────────────────
try:
    import whisper
except ImportError:
    print("Install whisper first:")
    print("pip install openai-whisper")
    sys.exit(1)

try:
    import sounddevice as sd
    import scipy.io.wavfile as wav
    import numpy as np

    MIC_AVAILABLE = True

except ImportError:

    MIC_AVAILABLE = False


# ─────────────────────────────────────────────
# TERMINAL COLORS
# ─────────────────────────────────────────────
class Colors:
    GREEN = "\033[92m"
    RED = "\033[91m"
    YELLOW = "\033[93m"
    CYAN = "\033[96m"
    BLUE = "\033[94m"
    MAGENTA = "\033[95m"
    RESET = "\033[0m"
    BOLD = "\033[1m"


# ─────────────────────────────────────────────
# CLEAR SCREEN
# ─────────────────────────────────────────────
def clear():
    os.system("cls" if os.name == "nt" else "clear")


# ─────────────────────────────────────────────
# BANNER
# ─────────────────────────────────────────────
def banner():

    clear()

    print(
        Colors.CYAN
        + Colors.BOLD
        + "\n"
        + "═" * 65
    )

    print("        🤖 ADVANCED WHISPER TRANSCRIBER")

    print("═" * 65)

    print(
        Colors.RESET
        + "Offline AI Speech Recognition using OpenAI Whisper\n"
    )


# ─────────────────────────────────────────────
# RECORD AUDIO
# ─────────────────────────────────────────────
def record_audio(
    duration=10,
    sample_rate=16000
):

    if not MIC_AVAILABLE:

        print(
            Colors.RED
            + "sounddevice/scipy not installed."
            + Colors.RESET
        )

        print(
            "Run:\n"
            "pip install sounddevice scipy numpy"
        )

        return None

    print(
        Colors.GREEN
        + f"\nRecording for {duration} seconds..."
        + Colors.RESET
    )

    print("Speak now...\n")

    recording = sd.rec(
        int(duration * sample_rate),
        samplerate=sample_rate,
        channels=1,
        dtype="float32"
    )

    sd.wait()

    print(
        Colors.YELLOW
        + "Recording complete."
        + Colors.RESET
    )

    path = "temp_recording.wav"

    wav.write(
        path,
        sample_rate,
        recording
    )

    return path


# ─────────────────────────────────────────────
# LOAD MODEL
# ─────────────────────────────────────────────
def load_model(model_size="base"):

    print(
        Colors.YELLOW
        + f"\nLoading Whisper model: {model_size}"
        + Colors.RESET
    )

    print(
        "(First time may download model files)"
    )

    model = whisper.load_model(model_size)

    print(
        Colors.GREEN
        + "Model loaded successfully."
        + Colors.RESET
    )

    return model


# ─────────────────────────────────────────────
# TRANSCRIBE FILE
# ─────────────────────────────────────────────
def transcribe_file(
    model,
    file_path
):

    if not os.path.exists(file_path):

        return {
            "success": False,
            "error": "Audio file not found."
        }

    try:

        print(
            Colors.CYAN
            + f"\nTranscribing:\n{file_path}"
            + Colors.RESET
        )

        start = time.time()

        result = model.transcribe(
            file_path,
            fp16=False
        )

        end = time.time()

        return {
            "success": True,
            "text": result["text"].strip(),
            "language": result.get("language", "unknown"),
            "time_taken": round(end - start, 2)
        }

    except Exception as e:

        return {
            "success": False,
            "error": str(e)
        }


# ─────────────────────────────────────────────
# SAVE TXT
# ─────────────────────────────────────────────
def save_txt(text, path):

    with open(
        path,
        "w",
        encoding="utf-8"
    ) as file:

        file.write(text)

    return path


# ─────────────────────────────────────────────
# SAVE JSON
# ─────────────────────────────────────────────
def save_json(data, path):

    with open(
        path,
        "w",
        encoding="utf-8"
    ) as file:

        json.dump(
            data,
            file,
            indent=4,
            ensure_ascii=False
        )

    return path


# ─────────────────────────────────────────────
# SHOW STATS
# ─────────────────────────────────────────────
def show_stats(text):

    words = len(text.split())
    chars = len(text)

    print(
        Colors.MAGENTA
        + "\nStatistics"
        + Colors.RESET
    )

    print(f" Words      : {words}")
    print(f" Characters : {chars}")


# ─────────────────────────────────────────────
# MODEL MENU
# ─────────────────────────────────────────────
def choose_model():

    print(
        Colors.YELLOW
        + "\nSelect Whisper Model"
        + Colors.RESET
    )

    models = [
        "tiny",
        "base",
        "small",
        "medium",
        "large"
    ]

    for i, model in enumerate(models, 1):

        print(f" [{i}] {model}")

    choice = input(
        "\nEnter choice (default base): "
    ).strip()

    try:

        return models[int(choice) - 1]

    except:

        return "base"


# ─────────────────────────────────────────────
# MAIN MENU
# ─────────────────────────────────────────────
def main():

    banner()

    model_size = choose_model()

    model = load_model(model_size)

    while True:

        print(
            Colors.CYAN
            + "\nOptions"
            + Colors.RESET
        )

        print(" [1] Transcribe Audio File")
        print(" [2] Record & Transcribe")
        print(" [3] Export Last Transcript")
        print(" [0] Exit")

        choice = input(
            "\nEnter choice: "
        ).strip()

        # ─────────────────────────────────────
        # AUDIO FILE
        # ─────────────────────────────────────
        if choice == "1":

            file_path = input(
                "\nAudio file path: "
            ).strip()

            file_path = (
                file_path
                .strip('"')
                .strip("'")
            )

            result = transcribe_file(
                model,
                file_path
            )

            if result["success"]:

                transcript = result["text"]

                print(
                    Colors.GREEN
                    + "\nTRANSCRIPT"
                    + Colors.RESET
                )

                print(
                    "─" * 60
                )

                print(transcript)

                print(
                    "─" * 60
                )

                print(
                    f"\nDetected Language : "
                    f"{result['language']}"
                )

                print(
                    f"Processing Time   : "
                    f"{result['time_taken']} sec"
                )

                show_stats(transcript)

                last_transcript = transcript

            else:

                print(
                    Colors.RED
                    + result["error"]
                    + Colors.RESET
                )

        # ─────────────────────────────────────
        # RECORD
        # ─────────────────────────────────────
        elif choice == "2":

            try:

                seconds = int(
                    input(
                        "Recording duration (sec): "
                    ) or "10"
                )

            except:

                seconds = 10

            wav_path = record_audio(seconds)

            if wav_path:

                result = transcribe_file(
                    model,
                    wav_path
                )

                if result["success"]:

                    transcript = result["text"]

                    print(
                        Colors.GREEN
                        + "\nTRANSCRIPT"
                        + Colors.RESET
                    )

                    print(
                        "─" * 60
                    )

                    print(transcript)

                    print(
                        "─" * 60
                    )

                    show_stats(transcript)

                    last_transcript = transcript

                else:

                    print(
                        Colors.RED
                        + result["error"]
                        + Colors.RESET
                    )

                # cleanup
                if os.path.exists(wav_path):
                    os.remove(wav_path)

        # ─────────────────────────────────────
        # EXPORT
        # ─────────────────────────────────────
        elif choice == "3":

            if "last_transcript" not in locals():

                print(
                    Colors.RED
                    + "No transcript available."
                    + Colors.RESET
                )

                continue

            print(
                "\nExport Options"
            )

            print(" [1] TXT")
            print(" [2] JSON")

            export_choice = input(
                "Select: "
            ).strip()

            timestamp = datetime.datetime.now().strftime(
                "%Y%m%d_%H%M%S"
            )

            if export_choice == "1":

                path = f"transcript_{timestamp}.txt"

                save_txt(
                    last_transcript,
                    path
                )

                print(
                    Colors.GREEN
                    + f"Saved:\n{path}"
                    + Colors.RESET
                )

            elif export_choice == "2":

                path = f"transcript_{timestamp}.json"

                save_json(
                    {
                        "timestamp": timestamp,
                        "transcript": last_transcript
                    },
                    path
                )

                print(
                    Colors.GREEN
                    + f"Saved:\n{path}"
                    + Colors.RESET
                )

        # ─────────────────────────────────────
        # EXIT
        # ─────────────────────────────────────
        elif choice == "0":

            print(
                Colors.GREEN
                + "\nGoodbye!"
                + Colors.RESET
            )

            break

        else:

            print(
                Colors.RED
                + "Invalid option."
                + Colors.RESET
            )


# ─────────────────────────────────────────────
# ENTRY POINT
# ─────────────────────────────────────────────
if __name__ == "__main__":

    main()