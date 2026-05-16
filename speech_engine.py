"""
speech_engine.py
----------------
Advanced Speech Recognition Engine

Features:
✔ Live microphone recognition
✔ Multi-language support
✔ Noise reduction
✔ Thread-safe listening
✔ Auto restart on silence
✔ Better error handling
✔ Audio file transcription
✔ Listening state callbacks
✔ Adjustable sensitivity
✔ Faster recognition
"""

import speech_recognition as sr
import threading
import time
from typing import Callable


class SpeechEngine:

    # ─────────────────────────────────────────
    # SUPPORTED LANGUAGES
    # ─────────────────────────────────────────
    LANGUAGES = {
        "English (US)": "en-US",
        "English (UK)": "en-GB",
        "Hindi": "hi-IN",
        "Hinglish": "hi-IN",
        "Spanish": "es-ES",
        "French": "fr-FR",
        "German": "de-DE",
        "Japanese": "ja-JP",
        "Chinese": "zh-CN",
        "Russian": "ru-RU",
        "Korean": "ko-KR",
    }

    # ─────────────────────────────────────────
    # INIT
    # ─────────────────────────────────────────
    def __init__(self):

        self.recognizer = sr.Recognizer()

        # Recognition settings
        self.recognizer.energy_threshold = 300
        self.recognizer.dynamic_energy_threshold = True
        self.recognizer.pause_threshold = 0.8
        self.recognizer.non_speaking_duration = 0.5

        self.language = "en-US"

        self.is_listening = False
        self._thread = None

        # microphone cache
        self.microphone = None

    # ─────────────────────────────────────────
    # LANGUAGE
    # ─────────────────────────────────────────
    def set_language(self, lang_name: str):

        self.language = self.LANGUAGES.get(
            lang_name,
            "en-US"
        )

    # ─────────────────────────────────────────
    # START LISTENING
    # ─────────────────────────────────────────
    def start(
        self,
        on_result: Callable = None,
        on_error: Callable = None,
        on_status: Callable = None
    ):

        if self.is_listening:
            return

        self.is_listening = True

        self._thread = threading.Thread(
            target=self._listen_loop,
            args=(
                on_result,
                on_error,
                on_status
            ),
            daemon=True
        )

        self._thread.start()

    # ─────────────────────────────────────────
    # STOP LISTENING
    # ─────────────────────────────────────────
    def stop(self):

        self.is_listening = False

    # ─────────────────────────────────────────
    # MAIN LISTEN LOOP
    # ─────────────────────────────────────────
    def _listen_loop(
        self,
        on_result,
        on_error,
        on_status
    ):

        try:

            self.microphone = sr.Microphone()

        except OSError:

            if on_error:
                on_error(
                    "No microphone detected."
                )

            self.is_listening = False
            return

        while self.is_listening:

            try:

                with self.microphone as source:

                    # STATUS
                    if on_status:
                        on_status(
                            "Adjusting microphone..."
                        )

                    # Noise calibration
                    self.recognizer.adjust_for_ambient_noise(
                        source,
                        duration=0.5
                    )

                    if on_status:
                        on_status("Listening...")

                    # LISTEN
                    audio = self.recognizer.listen(
                        source,
                        timeout=5,
                        phrase_time_limit=20
                    )

                if not self.is_listening:
                    break

                # PROCESSING
                if on_status:
                    on_status("Processing speech...")

                # GOOGLE API
                text = self.recognizer.recognize_google(
                    audio,
                    language=self.language
                )

                text = text.strip()

                if text and on_result:
                    on_result(text)

                if on_status:
                    on_status("Listening...")

            # ─────────────────────────────────
            # SILENCE
            # ─────────────────────────────────
            except sr.WaitTimeoutError:

                if on_status:
                    on_status(
                        "Waiting for speech..."
                    )

            # ─────────────────────────────────
            # COULD NOT UNDERSTAND
            # ─────────────────────────────────
            except sr.UnknownValueError:

                if on_error:
                    on_error(
                        "Could not understand audio."
                    )

            # ─────────────────────────────────
            # INTERNET ERROR
            # ─────────────────────────────────
            except sr.RequestError as e:

                if on_error:
                    on_error(
                        f"Internet/API Error:\n{e}"
                    )

                time.sleep(2)

            # ─────────────────────────────────
            # MIC ERROR
            # ─────────────────────────────────
            except OSError:

                if on_error:
                    on_error(
                        "Microphone disconnected."
                    )

                self.is_listening = False
                break

            # ─────────────────────────────────
            # UNKNOWN ERROR
            # ─────────────────────────────────
            except Exception as e:

                if on_error:
                    on_error(
                        f"Unexpected Error:\n{e}"
                    )

                time.sleep(1)

    # ─────────────────────────────────────────
    # TRANSCRIBE AUDIO FILE
    # ─────────────────────────────────────────
    def transcribe_file(
        self,
        file_path: str
    ) -> str:

        try:

            with sr.AudioFile(file_path) as source:

                audio = self.recognizer.record(
                    source
                )

            text = self.recognizer.recognize_google(
                audio,
                language=self.language
            )

            return text

        except FileNotFoundError:

            return "[Audio file not found]"

        except sr.UnknownValueError:

            return "[Could not understand audio]"

        except sr.RequestError as e:

            return f"[API Error: {e}]"

        except Exception as e:

            return f"[Error: {e}]"

    # ─────────────────────────────────────────
    # TEST MICROPHONE
    # ─────────────────────────────────────────
    def test_microphone(self) -> bool:

        try:

            with sr.Microphone() as source:

                self.recognizer.adjust_for_ambient_noise(
                    source,
                    duration=0.2
                )

            return True

        except Exception:
            return False

    # ─────────────────────────────────────────
    # AVAILABLE MICS
    # ─────────────────────────────────────────
    @staticmethod
    def get_microphones():

        return sr.Microphone.list_microphone_names()

    # ─────────────────────────────────────────
    # CHANGE ENERGY THRESHOLD
    # ─────────────────────────────────────────
    def set_sensitivity(self, value: int):

        self.recognizer.energy_threshold = value

    # ─────────────────────────────────────────
    # STRING REPRESENTATION
    # ─────────────────────────────────────────
    def __str__(self):

        return (
            f"SpeechEngine("
            f"language={self.language}, "
            f"listening={self.is_listening})"
        )