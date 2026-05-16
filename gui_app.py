"""
Modern Voice Notes App
----------------------
Beautiful modern Tkinter UI for Voice-to-Text Notes
"""

import tkinter as tk
from tkinter import ttk, filedialog, messagebox
import datetime

from speech_engine import SpeechEngine
from notes_manager import NotesManager


# ─────────────────────────────────────────────
# THEMES
# ─────────────────────────────────────────────
THEMES = {
    "dark": {
        "bg": "#0b1020",
        "surface": "#131a2e",
        "surface2": "#1b2440",
        "accent": "#00c2ff",
        "accent2": "#8b5cf6",
        "text": "#f8fafc",
        "text_dim": "#94a3b8",
        "success": "#22c55e",
        "danger": "#ef4444",
        "warning": "#f59e0b",
        "border": "#334155",
        "input_bg": "#0f172a",
    },

    "light": {
        "bg": "#eef4ff",
        "surface": "#ffffff",
        "surface2": "#dbeafe",
        "accent": "#2563eb",
        "accent2": "#7c3aed",
        "text": "#0f172a",
        "text_dim": "#64748b",
        "success": "#16a34a",
        "danger": "#dc2626",
        "warning": "#d97706",
        "border": "#cbd5e1",
        "input_bg": "#f8fafc",
    },
}

current_theme = "dark"


def C(key):
    return THEMES[current_theme][key]


# ─────────────────────────────────────────────
# MAIN APP
# ─────────────────────────────────────────────
class VoiceNotesApp:

    def __init__(self, root):
        self.root = root
        self.engine = SpeechEngine()
        self.notes = NotesManager()

        self._pulse_running = False
        self._dot_count = 0

        self.setup_window()
        self.build_ui()

    # ─────────────────────────────────────────
    # WINDOW
    # ─────────────────────────────────────────
    def setup_window(self):
        self.root.title("Modern Voice Notes")
        self.root.geometry("900x700")
        self.root.configure(bg=C("bg"))

        try:
            self.root.attributes("-alpha", 0.98)
        except:
            pass

        self.font_title = ("Segoe UI Variable", 24, "bold")
        self.font_body = ("Segoe UI", 11)
        self.font_small = ("Segoe UI", 9)
        self.font_btn = ("Segoe UI", 10, "bold")
        self.font_mono = ("Cascadia Code", 11)

    # ─────────────────────────────────────────
    # UI
    # ─────────────────────────────────────────
    def build_ui(self):

        # HEADER
        header = tk.Frame(
            self.root,
            bg=C("surface"),
            pady=18,
            padx=25
        )
        header.pack(fill="x")

        tk.Label(
            header,
            text="🎙 Modern Voice Notes",
            font=self.font_title,
            bg=C("surface"),
            fg=C("accent")
        ).pack(side="left")

        self.theme_btn = tk.Button(
            header,
            text="☀ Light" if current_theme == "dark" else "🌙 Dark",
            bg=C("surface2"),
            fg=C("text"),
            font=self.font_small,
            relief="flat",
            bd=0,
            padx=12,
            pady=6,
            cursor="hand2",
            command=self.toggle_theme
        )
        self.theme_btn.pack(side="right")

        # CONTROL BAR
        controls = tk.Frame(
            self.root,
            bg=C("bg"),
            pady=15,
            padx=25
        )
        controls.pack(fill="x")

        tk.Label(
            controls,
            text="Language:",
            font=self.font_body,
            bg=C("bg"),
            fg=C("text")
        ).pack(side="left")

        self.lang_var = tk.StringVar(value="English (US)")

        lang_menu = ttk.Combobox(
            controls,
            textvariable=self.lang_var,
            values=list(SpeechEngine.LANGUAGES.keys()),
            state="readonly",
            width=18,
            font=self.font_body
        )
        lang_menu.pack(side="left", padx=10)

        lang_menu.bind(
            "<<ComboboxSelected>>",
            lambda e: self.engine.set_language(self.lang_var.get())
        )

        self.start_btn = self.make_button(
            controls,
            "▶ Start",
            C("success"),
            self.start_recording
        )
        self.start_btn.pack(side="left", padx=5)

        self.stop_btn = self.make_button(
            controls,
            "⏹ Stop",
            C("danger"),
            self.stop_recording
        )
        self.stop_btn.pack(side="left", padx=5)

        self.stop_btn.config(state="disabled")

        # STATUS BAR
        status_bar = tk.Frame(
            self.root,
            bg=C("surface2"),
            pady=10,
            padx=25
        )
        status_bar.pack(fill="x")

        self.status_dot = tk.Label(
            status_bar,
            text="●",
            font=("Segoe UI", 14),
            bg=C("surface2"),
            fg=C("text_dim")
        )
        self.status_dot.pack(side="left")

        self.status_label = tk.Label(
            status_bar,
            text="Ready to record...",
            bg=C("surface2"),
            fg=C("text_dim"),
            font=("Segoe UI", 10, "italic")
        )
        self.status_label.pack(side="left", padx=8)

        self.stats_label = tk.Label(
            status_bar,
            text="0 lines • 0 words",
            bg=C("surface2"),
            fg=C("text_dim"),
            font=self.font_small
        )
        self.stats_label.pack(side="right")

        # TEXT AREA
        text_frame = tk.Frame(
            self.root,
            bg=C("bg"),
            padx=25,
            pady=15
        )
        text_frame.pack(fill="both", expand=True)

        scrollbar = tk.Scrollbar(text_frame)
        scrollbar.pack(side="right", fill="y")

        self.text_box = tk.Text(
            text_frame,
            yscrollcommand=scrollbar.set,
            font=self.font_mono,
            bg=C("input_bg"),
            fg=C("text"),
            insertbackground=C("accent"),
            relief="flat",
            bd=0,
            padx=18,
            pady=18,
            wrap="word",
            spacing1=5,
            spacing3=5,
            highlightthickness=2,
            highlightbackground=C("border"),
            highlightcolor=C("accent"),
        )

        self.text_box.pack(fill="both", expand=True)
        scrollbar.config(command=self.text_box.yview)

        self.text_box.tag_configure(
            "timestamp",
            foreground=C("accent2")
        )

        self.insert_placeholder()

        # BOTTOM BAR
        bottom = tk.Frame(
            self.root,
            bg=C("surface"),
            pady=15,
            padx=25
        )
        bottom.pack(fill="x")

        self.make_button(
            bottom,
            "💾 Save",
            C("accent"),
            self.save_notes
        ).pack(side="left", padx=5)

        self.make_button(
            bottom,
            "📋 Copy",
            C("accent2"),
            self.copy_notes
        ).pack(side="left", padx=5)

        self.make_button(
            bottom,
            "🗑 Clear",
            C("warning"),
            self.clear_notes
        ).pack(side="left", padx=5)

    # ─────────────────────────────────────────
    # MODERN BUTTON
    # ─────────────────────────────────────────
    def make_button(self, parent, text, color, command):

        btn = tk.Button(
            parent,
            text=text,
            bg=color,
            fg="white",
            font=self.font_btn,
            relief="flat",
            bd=0,
            padx=20,
            pady=10,
            cursor="hand2",
            activebackground=self.darken(color),
            activeforeground="white",
            command=command
        )

        btn.bind(
            "<Enter>",
            lambda e: btn.config(
                bg=self.darken(color),
                relief="raised"
            )
        )

        btn.bind(
            "<Leave>",
            lambda e: btn.config(
                bg=color,
                relief="flat"
            )
        )

        return btn

    # ─────────────────────────────────────────
    # UTILITIES
    # ─────────────────────────────────────────
    def darken(self, color):

        color = color.lstrip("#")

        r = max(0, int(color[0:2], 16) - 25)
        g = max(0, int(color[2:4], 16) - 25)
        b = max(0, int(color[4:6], 16) - 25)

        return f"#{r:02x}{g:02x}{b:02x}"

    # ─────────────────────────────────────────
    # PLACEHOLDER
    # ─────────────────────────────────────────
    def insert_placeholder(self):

        text = (
            "🎤 Your speech will appear here...\n\n"
            "1. Select language\n"
            "2. Click Start\n"
            "3. Speak clearly\n"
            "4. Save your notes\n"
        )

        self.text_box.insert("1.0", text)
        self.text_box.config(fg=C("text_dim"))

        self.placeholder = True

    def clear_placeholder(self):

        if self.placeholder:
            self.text_box.delete("1.0", tk.END)
            self.text_box.config(fg=C("text"))
            self.placeholder = False

    # ─────────────────────────────────────────
    # START RECORDING
    # ─────────────────────────────────────────
    def start_recording(self):

        self.engine.set_language(self.lang_var.get())

        self.engine.start(
            on_result=self.on_result,
            on_error=self.on_error,
            on_status=self.on_status
        )

        self.start_btn.config(state="disabled")
        self.stop_btn.config(state="normal")

        self.start_pulse()

    # ─────────────────────────────────────────
    # STOP RECORDING
    # ─────────────────────────────────────────
    def stop_recording(self):

        self.engine.stop()

        self.start_btn.config(state="normal")
        self.stop_btn.config(state="disabled")

        self.stop_pulse()

        self.set_status("Stopped", C("warning"))

    # ─────────────────────────────────────────
    # CALLBACKS
    # ─────────────────────────────────────────
    def on_result(self, text):

        self.notes.append(text)

        self.root.after(0, self.append_text, text)
        self.root.after(0, self.update_stats)

    def append_text(self, text):

        self.clear_placeholder()

        timestamp = datetime.datetime.now().strftime("%H:%M:%S")

        self.text_box.insert(
            tk.END,
            f"[{timestamp}] ",
            "timestamp"
        )

        self.text_box.insert(
            tk.END,
            text + "\n"
        )

        self.text_box.see(tk.END)

    def on_error(self, msg):
        self.root.after(
            0,
            self.set_status,
            msg,
            C("danger")
        )

    def on_status(self, msg):
        self.root.after(
            0,
            self.set_status,
            msg,
            C("text_dim")
        )

    # ─────────────────────────────────────────
    # STATUS
    # ─────────────────────────────────────────
    def set_status(self, msg, color):

        self.status_label.config(
            text=msg,
            fg=color
        )

    # ─────────────────────────────────────────
    # STATS
    # ─────────────────────────────────────────
    def update_stats(self):

        self.stats_label.config(
            text=f"{self.notes.count()} lines • {self.notes.word_count()} words"
        )

    # ─────────────────────────────────────────
    # PULSE ANIMATION
    # ─────────────────────────────────────────
    def start_pulse(self):

        self._pulse_running = True
        self.pulse()

    def stop_pulse(self):

        self._pulse_running = False
        self.status_dot.config(fg=C("text_dim"))

    def pulse(self):

        if not self._pulse_running:
            return

        colors = [
            C("success"),
            C("accent"),
            C("accent2")
        ]

        self._dot_count = (self._dot_count + 1) % len(colors)

        self.status_dot.config(
            fg=colors[self._dot_count]
        )

        self.root.after(500, self.pulse)

    # ─────────────────────────────────────────
    # ACTIONS
    # ─────────────────────────────────────────
    def save_notes(self):

        if self.notes.count() == 0:
            messagebox.showinfo(
                "No Notes",
                "Nothing to save."
            )
            return

        path = filedialog.asksaveasfilename(
            defaultextension=".txt",
            filetypes=[("Text Files", "*.txt")]
        )

        if path:
            self.notes.save(path)

            messagebox.showinfo(
                "Saved",
                "Notes saved successfully."
            )

    def copy_notes(self):

        text = self.notes.get_plain_text()

        if not text:
            return

        self.root.clipboard_clear()
        self.root.clipboard_append(text)

        self.set_status(
            "Copied to clipboard ✓",
            C("success")
        )

    def clear_notes(self):

        self.notes.clear()

        self.text_box.delete("1.0", tk.END)

        self.insert_placeholder()

        self.update_stats()

    # ─────────────────────────────────────────
    # THEME TOGGLE
    # ─────────────────────────────────────────
    def toggle_theme(self):

        global current_theme

        current_theme = (
            "light"
            if current_theme == "dark"
            else "dark"
        )

        for widget in self.root.winfo_children():
            widget.destroy()

        self.root.configure(bg=C("bg"))

        self.build_ui()


# ─────────────────────────────────────────────
# MAIN
# ─────────────────────────────────────────────
def run():

    root = tk.Tk()

    try:
        from ctypes import windll
        windll.shcore.SetProcessDpiAwareness(1)
    except:
        pass

    app = VoiceNotesApp(root)

    root.mainloop()


if __name__ == "__main__":
    run()