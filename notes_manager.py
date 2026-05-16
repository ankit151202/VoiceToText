"""
notes_manager.py
----------------
Advanced Notes Manager for the Voice Notes App

Features:
✔ Save Notes
✔ Load Notes
✔ Export Summary
✔ Auto Backup
✔ JSON Export
✔ Search Notes
✔ Delete Specific Lines
✔ Statistics
✔ Clean File Formatting
✔ Better Error Handling
"""

import os
import json
import datetime
from typing import List, Tuple


class NotesManager:

    def __init__(self, auto_save_path="notes.txt"):

        self.auto_save_path = auto_save_path
        self.show_timestamps = True

        # stores: (timestamp, text)
        self._lines: List[Tuple[str, str]] = []

    # ─────────────────────────────────────────
    # ADD NOTE
    # ─────────────────────────────────────────
    def append(self, text: str):

        text = text.strip()

        if not text:
            return

        timestamp = datetime.datetime.now().strftime("%H:%M:%S")

        self._lines.append((timestamp, text))

    # ─────────────────────────────────────────
    # GETTERS
    # ─────────────────────────────────────────
    def get_all_lines(self) -> List[str]:

        if self.show_timestamps:
            return [
                f"[{ts}] {txt}"
                for ts, txt in self._lines
            ]

        return [txt for _, txt in self._lines]

    def get_plain_text(self) -> str:

        return "\n".join(
            txt for _, txt in self._lines
        )

    def get_full_text(self) -> str:

        return "\n".join(
            self.get_all_lines()
        )

    # ─────────────────────────────────────────
    # COUNTS
    # ─────────────────────────────────────────
    def count(self) -> int:

        return len(self._lines)

    def word_count(self) -> int:

        text = self.get_plain_text()

        return len(text.split()) if text else 0

    def character_count(self) -> int:

        return len(self.get_plain_text())

    # ─────────────────────────────────────────
    # CLEAR NOTES
    # ─────────────────────────────────────────
    def clear(self):

        self._lines.clear()

    # ─────────────────────────────────────────
    # DELETE LINE
    # ─────────────────────────────────────────
    def delete_line(self, index: int) -> bool:

        try:
            del self._lines[index]
            return True

        except IndexError:
            return False

    # ─────────────────────────────────────────
    # SEARCH
    # ─────────────────────────────────────────
    def search(self, keyword: str) -> List[str]:

        keyword = keyword.lower()

        results = []

        for ts, txt in self._lines:

            if keyword in txt.lower():

                if self.show_timestamps:
                    results.append(f"[{ts}] {txt}")
                else:
                    results.append(txt)

        return results

    # ─────────────────────────────────────────
    # SAVE TXT
    # ─────────────────────────────────────────
    def save(self, path: str = None) -> str:

        save_path = path or self.auto_save_path

        date_str = datetime.datetime.now().strftime(
            "%Y-%m-%d %H:%M"
        )

        header = (
            "VOICE NOTES EXPORT\n"
            + "=" * 50 + "\n"
            + f"Created : {date_str}\n"
            + "=" * 50 + "\n\n"
        )

        footer = (
            "\n\n"
            + "=" * 50 + "\n"
            + f"Lines      : {self.count()}\n"
            + f"Words      : {self.word_count()}\n"
            + f"Characters : {self.character_count()}\n"
            + "=" * 50 + "\n"
        )

        try:

            with open(save_path, "w", encoding="utf-8") as file:

                file.write(header)
                file.write(self.get_full_text())
                file.write(footer)

            return save_path

        except Exception as e:
            raise Exception(
                f"Failed to save notes:\n{e}"
            )

    # ─────────────────────────────────────────
    # LOAD TXT
    # ─────────────────────────────────────────
    def load(self, path: str) -> bool:

        if not os.path.exists(path):
            return False

        self._lines.clear()

        try:

            with open(path, "r", encoding="utf-8") as file:

                for line in file:

                    line = line.strip()

                    if not line:
                        continue

                    # skip headers
                    if (
                        line.startswith("VOICE NOTES")
                        or line.startswith("=")
                        or line.startswith("Created")
                        or line.startswith("Lines")
                        or line.startswith("Words")
                        or line.startswith("Characters")
                    ):
                        continue

                    # parse timestamp
                    if line.startswith("[") and "]" in line:

                        ts = line[1:9]
                        txt = line[11:].strip()

                        self._lines.append((ts, txt))

                    else:

                        self._lines.append(
                            ("--:--:--", line)
                        )

            return True

        except Exception:
            return False

    # ─────────────────────────────────────────
    # AUTO BACKUP
    # ─────────────────────────────────────────
    def auto_backup(self, folder="backups"):

        os.makedirs(folder, exist_ok=True)

        timestamp = datetime.datetime.now().strftime(
            "%Y%m%d_%H%M%S"
        )

        filename = f"backup_{timestamp}.txt"

        path = os.path.join(folder, filename)

        self.save(path)

        return path

    # ─────────────────────────────────────────
    # EXPORT JSON
    # ─────────────────────────────────────────
    def export_json(self, path="notes.json"):

        data = [
            {
                "timestamp": ts,
                "text": txt
            }

            for ts, txt in self._lines
        ]

        with open(path, "w", encoding="utf-8") as file:

            json.dump(
                data,
                file,
                indent=4,
                ensure_ascii=False
            )

        return path

    # ─────────────────────────────────────────
    # IMPORT JSON
    # ─────────────────────────────────────────
    def import_json(self, path="notes.json") -> bool:

        if not os.path.exists(path):
            return False

        try:

            with open(path, "r", encoding="utf-8") as file:

                data = json.load(file)

            self._lines.clear()

            for item in data:

                self._lines.append(
                    (
                        item.get("timestamp", "--:--:--"),
                        item.get("text", "")
                    )
                )

            return True

        except Exception:
            return False

    # ─────────────────────────────────────────
    # EXPORT SUMMARY
    # ─────────────────────────────────────────
    def export_summary(self) -> str:

        return (
            "\n"
            + "=" * 40 + "\n"
            + "VOICE NOTES SUMMARY\n"
            + "=" * 40 + "\n"
            + f"Lines Recorded : {self.count()}\n"
            + f"Word Count     : {self.word_count()}\n"
            + f"Characters     : {self.character_count()}\n"
            + f"Auto Save File : {self.auto_save_path}\n"
            + "=" * 40
        )

    # ─────────────────────────────────────────
    # STRING REPRESENTATION
    # ─────────────────────────────────────────
    def __str__(self):

        return self.get_full_text()