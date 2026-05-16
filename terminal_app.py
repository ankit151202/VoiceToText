"""
terminal_app.py
---------------
Advanced Terminal Voice Notes App

Features:
✔ Live Speech Recognition
✔ Multi-language Support
✔ Colored Terminal UI
✔ Save / Load Notes
✔ Search Notes
✔ Export JSON
✔ Auto Backup
✔ Real-time Stats
✔ Beautiful CLI Interface
✔ Better Error Handling
"""

import os
import sys
import time
from speech_engine import SpeechEngine
from notes_manager import NotesManager


# ─────────────────────────────────────────────
# COLORS
# ─────────────────────────────────────────────
class Colors:
    CYAN = "\033[96m"
    GREEN = "\033[92m"
    YELLOW = "\033[93m"
    RED = "\033[91m"
    BLUE = "\033[94m"
    MAGENTA = "\033[95m"
    WHITE = "\033[97m"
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
def print_banner():

    clear()

    print(
        Colors.CYAN
        + Colors.BOLD
        + "\n"
        + "═" * 60
    )

    print("        🎙 ADVANCED VOICE NOTES TERMINAL")

    print("═" * 60)

    print(Colors.RESET)


# ─────────────────────────────────────────────
# MENU
# ─────────────────────────────────────────────
def print_menu():

    print(
        Colors.YELLOW
        + "\nCommands"
        + Colors.RESET
    )

    print(" [1] Start Listening")
    print(" [2] Stop Listening")
    print(" [3] Show Notes")
    print(" [4] Save Notes")
    print(" [5] Load Notes")
    print(" [6] Search Notes")
    print(" [7] Export JSON")
    print(" [8] Auto Backup")
    print(" [9] Change Language")
    print(" [10] Clear Notes")
    print(" [11] Show Statistics")
    print(" [0] Exit\n")


# ─────────────────────────────────────────────
# LANGUAGE SELECTOR
# ─────────────────────────────────────────────
def choose_language(engine):

    print(
        Colors.CYAN
        + "\nAvailable Languages"
        + Colors.RESET
    )

    langs = list(SpeechEngine.LANGUAGES.keys())

    for i, lang in enumerate(langs, 1):

        print(f" [{i}] {lang}")

    try:

        choice = int(input("\nSelect: "))

        selected = langs[choice - 1]

        engine.set_language(selected)

        print(
            Colors.GREEN
            + f"\nLanguage changed to {selected}"
            + Colors.RESET
        )

        return selected

    except Exception:

        print(
            Colors.RED
            + "Invalid choice."
            + Colors.RESET
        )

        return "English (US)"


# ─────────────────────────────────────────────
# MAIN APP
# ─────────────────────────────────────────────
def main():

    print_banner()

    engine = SpeechEngine()
    notes = NotesManager()

    listening = False
    current_lang = "English (US)"

    # ─────────────────────────────────────────
    # CALLBACKS
    # ─────────────────────────────────────────
    def on_result(text):

        notes.append(text)

        print(
            Colors.GREEN
            + f"\n✔ {text}"
            + Colors.RESET
        )

        print(
            Colors.BLUE
            + f"  [{notes.count()} lines | "
              f"{notes.word_count()} words]"
            + Colors.RESET
        )

    def on_error(msg):

        print(
            Colors.RED
            + f"\n⚠ {msg}"
            + Colors.RESET
        )

    def on_status(msg):

        print(
            Colors.YELLOW
            + f"\r⋯ {msg}"
            + Colors.RESET,
            end=""
        )

    # ─────────────────────────────────────────
    # READY
    # ─────────────────────────────────────────
    print(
        Colors.GREEN
        + "System Ready!"
        + Colors.RESET
    )

    # ─────────────────────────────────────────
    # MAIN LOOP
    # ─────────────────────────────────────────
    while True:

        print_menu()

        choice = input(
            Colors.CYAN
            + "Enter command: "
            + Colors.RESET
        ).strip()

        # START
        if choice == "1":

            if listening:

                print(
                    Colors.YELLOW
                    + "Already listening."
                    + Colors.RESET
                )

            else:

                print(
                    Colors.GREEN
                    + f"\nListening Started "
                      f"({current_lang})"
                    + Colors.RESET
                )

                engine.start(
                    on_result=on_result,
                    on_error=on_error,
                    on_status=on_status
                )

                listening = True

        # STOP
        elif choice == "2":

            if listening:

                engine.stop()

                listening = False

                print(
                    Colors.YELLOW
                    + "\nListening stopped."
                    + Colors.RESET
                )

            else:

                print(
                    Colors.RED
                    + "Not listening."
                    + Colors.RESET
                )

        # SHOW NOTES
        elif choice == "3":

            if notes.count() == 0:

                print(
                    Colors.RED
                    + "\nNo notes available."
                    + Colors.RESET
                )

            else:

                print(
                    Colors.MAGENTA
                    + "\n"
                    + "─" * 60
                    + Colors.RESET
                )

                print(notes.get_full_text())

                print(
                    Colors.MAGENTA
                    + "─" * 60
                    + Colors.RESET
                )

        # SAVE
        elif choice == "4":

            if notes.count() == 0:

                print(
                    Colors.RED
                    + "Nothing to save."
                    + Colors.RESET
                )

            else:

                filename = input(
                    "Filename (Enter = notes.txt): "
                ).strip()

                filename = filename or "notes.txt"

                path = notes.save(filename)

                print(
                    Colors.GREEN
                    + f"Saved to {path}"
                    + Colors.RESET
                )

        # LOAD
        elif choice == "5":

            filename = input(
                "Enter filename: "
            ).strip()

            if notes.load(filename):

                print(
                    Colors.GREEN
                    + "Notes loaded successfully."
                    + Colors.RESET
                )

            else:

                print(
                    Colors.RED
                    + "Could not load file."
                    + Colors.RESET
                )

        # SEARCH
        elif choice == "6":

            keyword = input(
                "Search keyword: "
            ).strip()

            results = notes.search(keyword)

            if results:

                print(
                    Colors.GREEN
                    + "\nResults:\n"
                    + Colors.RESET
                )

                for line in results:
                    print(f" • {line}")

            else:

                print(
                    Colors.RED
                    + "No matches found."
                    + Colors.RESET
                )

        # EXPORT JSON
        elif choice == "7":

            path = notes.export_json()

            print(
                Colors.GREEN
                + f"JSON exported to {path}"
                + Colors.RESET
            )

        # BACKUP
        elif choice == "8":

            path = notes.auto_backup()

            print(
                Colors.GREEN
                + f"Backup created:\n{path}"
                + Colors.RESET
            )

        # CHANGE LANGUAGE
        elif choice == "9":

            current_lang = choose_language(
                engine
            )

        # CLEAR
        elif choice == "10":

            if notes.count() == 0:

                print(
                    Colors.RED
                    + "No notes to clear."
                    + Colors.RESET
                )

            else:

                confirm = input(
                    f"Delete {notes.count()} lines? (y/n): "
                )

                if confirm.lower() == "y":

                    notes.clear()

                    print(
                        Colors.YELLOW
                        + "Notes cleared."
                        + Colors.RESET
                    )

        # STATS
        elif choice == "11":

            print(
                Colors.CYAN
                + "\n"
                + notes.export_summary()
                + Colors.RESET
            )

        # EXIT
        elif choice == "0":

            if listening:
                engine.stop()

            print(
                Colors.GREEN
                + "\nGoodbye!\n"
                + Colors.RESET
            )

            sys.exit(0)

        # INVALID
        else:

            print(
                Colors.RED
                + "Invalid command."
                + Colors.RESET
            )


# ─────────────────────────────────────────────
# ENTRY POINT
# ─────────────────────────────────────────────
if __name__ == "__main__":

    main()