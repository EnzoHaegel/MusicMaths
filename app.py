"""
MusicMaths - GUI Interface
===========================
Modern interface for generating mathematically perfect music based on emotions.
Uses CustomTkinter for a clean, modern look.
"""

import os
import sys
import threading
import tkinter as tk
from tkinter import filedialog, messagebox

import customtkinter as ctk

from generator import (
    generate_music, get_available_emotions, get_available_instruments,
    get_instrument_name,
)
from music_emotion_data import (
    EMOTION_PRESETS, GM_INSTRUMENTS, EMOTION_INSTRUMENTS, MODES,
    ADDITIONAL_SCALES, CHORD_PROGRESSIONS, GOLDEN_RATIO,
)

# Appearance
ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")

# Note names for key root selection
NOTE_NAMES = ["C", "C#", "D", "D#", "E", "F", "F#", "G", "G#", "A", "A#", "B"]

# Emotion display info with colors and emoji-free labels
EMOTION_DISPLAY = {
    "happy":      {"color": "#FFD700", "label": "Happy",      "desc": "Joyeux, lumineux, optimiste"},
    "sad":        {"color": "#4169E1", "label": "Sad",         "desc": "Triste, melancolique, profond"},
    "epic":       {"color": "#FF4500", "label": "Epic",        "desc": "Epique, heroique, grandiose"},
    "peaceful":   {"color": "#98FB98", "label": "Peaceful",    "desc": "Paisible, serein, calme"},
    "angry":      {"color": "#DC143C", "label": "Angry",       "desc": "Colere, intense, agressif"},
    "mysterious": {"color": "#9370DB", "label": "Mysterious",  "desc": "Mysterieux, sombre, intrigant"},
    "romantic":   {"color": "#FF69B4", "label": "Romantic",    "desc": "Romantique, tendre, passionnel"},
    "triumphant": {"color": "#FFD700", "label": "Triumphant",  "desc": "Triomphant, victorieux, majestueux"},
    "dreamy":     {"color": "#DDA0DD", "label": "Dreamy",      "desc": "Reveur, ethereal, flottant"},
    "tense":      {"color": "#A0522D", "label": "Tense",       "desc": "Tendu, stressant, suspense"},
    "nostalgic":  {"color": "#DEB887", "label": "Nostalgic",   "desc": "Nostalgique, doux-amer, souvenir"},
    "jazzy":      {"color": "#DAA520", "label": "Jazzy",       "desc": "Jazz, sophistique, groove"},
    "dark":       {"color": "#2F4F4F", "label": "Dark",        "desc": "Sombre, inquietant, lourd"},
    "energetic":  {"color": "#00FF7F", "label": "Energetic",   "desc": "Energique, dynamique, pulsant"},
}

# Instrument categories for the GUI
INSTRUMENT_CATEGORIES = {
    "Piano": {
        "acoustic_grand_piano": 0, "bright_acoustic_piano": 1,
        "electric_grand_piano": 2, "electric_piano_1": 4,
        "electric_piano_2": 5, "harpsichord": 6,
    },
    "Guitar": {
        "nylon_guitar": 24, "steel_guitar": 25, "jazz_guitar": 26,
        "clean_electric_guitar": 27, "overdriven_guitar": 29,
        "distortion_guitar": 30,
    },
    "Strings": {
        "violin": 40, "viola": 41, "cello": 42, "contrabass": 43,
        "string_ensemble_1": 48, "string_ensemble_2": 49,
        "orchestral_harp": 46, "pizzicato_strings": 45,
    },
    "Brass": {
        "trumpet": 56, "trombone": 57, "tuba": 58,
        "french_horn": 60, "brass_section": 61,
    },
    "Woodwinds": {
        "flute": 73, "oboe": 68, "clarinet": 71, "bassoon": 70,
        "piccolo": 72, "recorder": 74, "pan_flute": 75,
    },
    "Sax": {
        "soprano_sax": 64, "alto_sax": 65, "tenor_sax": 66,
        "baritone_sax": 67,
    },
    "Synth": {
        "square_lead": 80, "sawtooth_lead": 81,
        "new_age_pad": 88, "warm_pad": 89,
        "polysynth_pad": 90, "choir_pad": 91,
        "space_voice_pad": 93,
    },
    "Percussion": {
        "timpani": 47, "vibraphone": 11, "marimba": 12,
        "xylophone": 13, "glockenspiel": 9, "celesta": 8,
        "music_box": 10,
    },
    "Bass": {
        "acoustic_bass": 32, "electric_bass_finger": 33,
        "electric_bass_pick": 34, "fretless_bass": 35,
        "slap_bass_1": 36, "synth_bass_1": 38,
    },
    "Vocals/Organ": {
        "choir_aahs": 52, "voice_oohs": 53,
        "church_organ": 19, "drawbar_organ": 16, "rock_organ": 18,
    },
}


def get_all_instruments_flat() -> dict:
    """Get a flat dict of display_name -> program_number."""
    flat = {}
    for category, instruments in INSTRUMENT_CATEGORIES.items():
        for name, program in instruments.items():
            display = name.replace("_", " ").title()
            flat[f"{display} [{category}]"] = program
    return flat


ALL_INSTRUMENTS = get_all_instruments_flat()
INSTRUMENT_NAMES = sorted(ALL_INSTRUMENTS.keys())


class MusicMathsApp(ctk.CTk):
    def __init__(self):
        super().__init__()

        self.title("MusicMaths - Generateur de Musique Mathematique")
        self.geometry("1100x750")
        self.minsize(900, 650)

        self.selected_emotion = tk.StringVar(value="happy")
        self.is_generating = False

        self._create_layout()

    def _create_layout(self):
        # Main container
        self.grid_columnconfigure(0, weight=1)
        self.grid_rowconfigure(0, weight=0)  # header
        self.grid_rowconfigure(1, weight=1)  # content
        self.grid_rowconfigure(2, weight=0)  # footer

        self._create_header()
        self._create_content()
        self._create_footer()

    def _create_header(self):
        header = ctk.CTkFrame(self, fg_color="transparent")
        header.grid(row=0, column=0, padx=20, pady=(15, 5), sticky="ew")

        title = ctk.CTkLabel(
            header, text="MusicMaths",
            font=ctk.CTkFont(size=32, weight="bold")
        )
        title.pack(side="left")

        subtitle = ctk.CTkLabel(
            header,
            text="Generateur de musique mathematiquement parfaite",
            font=ctk.CTkFont(size=14),
            text_color="gray"
        )
        subtitle.pack(side="left", padx=(15, 0), pady=(8, 0))

    def _create_content(self):
        content = ctk.CTkFrame(self, fg_color="transparent")
        content.grid(row=1, column=0, padx=20, pady=5, sticky="nsew")
        content.grid_columnconfigure(0, weight=1)
        content.grid_columnconfigure(1, weight=1)
        content.grid_rowconfigure(0, weight=1)

        # Left panel: Emotion selection
        self._create_emotion_panel(content)
        # Right panel: Settings
        self._create_settings_panel(content)

    def _create_emotion_panel(self, parent):
        panel = ctk.CTkFrame(parent)
        panel.grid(row=0, column=0, padx=(0, 10), pady=0, sticky="nsew")

        label = ctk.CTkLabel(
            panel, text="Choisir une Emotion",
            font=ctk.CTkFont(size=18, weight="bold")
        )
        label.pack(padx=15, pady=(15, 10))

        # Scrollable frame for emotion buttons
        scroll = ctk.CTkScrollableFrame(panel, fg_color="transparent")
        scroll.pack(fill="both", expand=True, padx=10, pady=(0, 10))
        scroll.grid_columnconfigure(0, weight=1)
        scroll.grid_columnconfigure(1, weight=1)

        emotions = list(EMOTION_DISPLAY.keys())
        self.emotion_buttons = {}

        for i, emotion in enumerate(emotions):
            info = EMOTION_DISPLAY[emotion]
            btn_frame = ctk.CTkFrame(scroll, fg_color="transparent")
            btn_frame.grid(row=i // 2, column=i % 2, padx=5, pady=5, sticky="ew")

            btn = ctk.CTkButton(
                btn_frame,
                text=f"{info['label']}",
                font=ctk.CTkFont(size=14, weight="bold"),
                height=50,
                fg_color=info["color"] if emotion == "happy" else "gray30",
                hover_color=info["color"],
                text_color="black" if emotion == "happy" else "white",
                command=lambda e=emotion: self._select_emotion(e),
            )
            btn.pack(fill="x")

            desc = ctk.CTkLabel(
                btn_frame, text=info["desc"],
                font=ctk.CTkFont(size=10),
                text_color="gray"
            )
            desc.pack()

            self.emotion_buttons[emotion] = btn

    def _select_emotion(self, emotion: str):
        self.selected_emotion.set(emotion)

        # Update button styles
        for emo, btn in self.emotion_buttons.items():
            info = EMOTION_DISPLAY[emo]
            if emo == emotion:
                btn.configure(
                    fg_color=info["color"],
                    text_color="black"
                )
            else:
                btn.configure(
                    fg_color="gray30",
                    text_color="white"
                )

        # Update preset info
        self._update_preset_info(emotion)

        # Auto-select recommended instruments
        self._auto_select_instruments(emotion)

    def _update_preset_info(self, emotion: str):
        preset = EMOTION_PRESETS.get(emotion, {})
        mode = preset.get("mode", "ionian")
        tempo = preset.get("tempo", 120)
        prog = preset.get("progression", [])

        info_text = (
            f"Mode: {mode.capitalize()} | "
            f"Tempo: {tempo} BPM | "
            f"Progression: {' - '.join(prog)}"
        )
        self.info_label.configure(text=info_text)

        # Update sliders
        self.tempo_slider.set(tempo)
        self.tempo_value.configure(text=f"{tempo} BPM")

    def _auto_select_instruments(self, emotion: str):
        emotion_instr = EMOTION_INSTRUMENTS.get(emotion, [0, 48, 32, 88])
        combos = [self.melody_combo, self.chords_combo, self.bass_combo, self.pad_combo]
        for idx, combo in enumerate(combos):
            if idx < len(emotion_instr):
                prog = emotion_instr[idx]
                # Find matching name
                for name, num in ALL_INSTRUMENTS.items():
                    if num == prog:
                        combo.set(name)
                        break

    def _create_settings_panel(self, parent):
        panel = ctk.CTkFrame(parent)
        panel.grid(row=0, column=1, padx=(10, 0), pady=0, sticky="nsew")

        label = ctk.CTkLabel(
            panel, text="Parametres",
            font=ctk.CTkFont(size=18, weight="bold")
        )
        label.pack(padx=15, pady=(15, 10))

        settings_scroll = ctk.CTkScrollableFrame(panel, fg_color="transparent")
        settings_scroll.pack(fill="both", expand=True, padx=10, pady=(0, 10))

        # Preset info
        self.info_label = ctk.CTkLabel(
            settings_scroll,
            text="Mode: Ionian | Tempo: 120 BPM | Progression: I - V - vi - IV",
            font=ctk.CTkFont(size=11),
            text_color="#66AAFF",
            wraplength=400,
        )
        self.info_label.pack(fill="x", pady=(0, 10))

        # --- Tempo ---
        tempo_frame = ctk.CTkFrame(settings_scroll, fg_color="transparent")
        tempo_frame.pack(fill="x", pady=5)

        ctk.CTkLabel(tempo_frame, text="Tempo", font=ctk.CTkFont(weight="bold")).pack(anchor="w")

        tempo_row = ctk.CTkFrame(tempo_frame, fg_color="transparent")
        tempo_row.pack(fill="x")

        self.tempo_slider = ctk.CTkSlider(
            tempo_row, from_=40, to=200, number_of_steps=160,
            command=self._on_tempo_change
        )
        self.tempo_slider.set(120)
        self.tempo_slider.pack(side="left", fill="x", expand=True, padx=(0, 10))

        self.tempo_value = ctk.CTkLabel(tempo_row, text="120 BPM", width=80)
        self.tempo_value.pack(side="right")

        # --- Duration ---
        dur_frame = ctk.CTkFrame(settings_scroll, fg_color="transparent")
        dur_frame.pack(fill="x", pady=5)

        ctk.CTkLabel(dur_frame, text="Duree (mesures)", font=ctk.CTkFont(weight="bold")).pack(anchor="w")

        dur_row = ctk.CTkFrame(dur_frame, fg_color="transparent")
        dur_row.pack(fill="x")

        self.duration_slider = ctk.CTkSlider(
            dur_row, from_=4, to=64, number_of_steps=60,
            command=self._on_duration_change
        )
        self.duration_slider.set(16)
        self.duration_slider.pack(side="left", fill="x", expand=True, padx=(0, 10))

        self.duration_value = ctk.CTkLabel(dur_row, text="16 mesures", width=100)
        self.duration_value.pack(side="right")

        # --- Key Root ---
        key_frame = ctk.CTkFrame(settings_scroll, fg_color="transparent")
        key_frame.pack(fill="x", pady=5)

        ctk.CTkLabel(key_frame, text="Tonalite", font=ctk.CTkFont(weight="bold")).pack(anchor="w")

        key_row = ctk.CTkFrame(key_frame, fg_color="transparent")
        key_row.pack(fill="x")

        self.key_combo = ctk.CTkComboBox(
            key_row, values=NOTE_NAMES, width=80, state="readonly"
        )
        self.key_combo.set("C")
        self.key_combo.pack(side="left", padx=(0, 10))

        self.octave_combo = ctk.CTkComboBox(
            key_row, values=["2", "3", "4", "5"], width=70, state="readonly"
        )
        self.octave_combo.set("4")
        self.octave_combo.pack(side="left")

        ctk.CTkLabel(key_row, text="(auto si vide)", text_color="gray").pack(side="left", padx=10)

        self.use_custom_key = ctk.CTkCheckBox(key_row, text="Custom")
        self.use_custom_key.pack(side="right")

        # --- Instruments ---
        instr_frame = ctk.CTkFrame(settings_scroll, fg_color="transparent")
        instr_frame.pack(fill="x", pady=(10, 5))

        ctk.CTkLabel(
            instr_frame, text="Instruments",
            font=ctk.CTkFont(size=14, weight="bold")
        ).pack(anchor="w")

        # Melody
        self._create_instrument_row(instr_frame, "Melodie:", "melody_combo")
        # Chords
        self._create_instrument_row(instr_frame, "Accords:", "chords_combo")
        # Bass
        self._create_instrument_row(instr_frame, "Basse:", "bass_combo")
        # Pad
        self._create_instrument_row(instr_frame, "Pad/Nappe:", "pad_combo")

        # --- Seed ---
        seed_frame = ctk.CTkFrame(settings_scroll, fg_color="transparent")
        seed_frame.pack(fill="x", pady=5)

        ctk.CTkLabel(seed_frame, text="Seed (optionnel)", font=ctk.CTkFont(weight="bold")).pack(anchor="w")

        self.seed_entry = ctk.CTkEntry(seed_frame, placeholder_text="Aleatoire si vide")
        self.seed_entry.pack(fill="x")

        # --- Generate Button ---
        self.generate_btn = ctk.CTkButton(
            settings_scroll,
            text="Generer la Musique",
            font=ctk.CTkFont(size=16, weight="bold"),
            height=50,
            fg_color="#1DB954",
            hover_color="#1ed760",
            command=self._on_generate,
        )
        self.generate_btn.pack(fill="x", pady=(15, 5))

        # Progress bar
        self.progress = ctk.CTkProgressBar(settings_scroll)
        self.progress.pack(fill="x", pady=5)
        self.progress.set(0)

        # Status
        self.status_label = ctk.CTkLabel(
            settings_scroll, text="Pret a generer",
            font=ctk.CTkFont(size=12), text_color="gray"
        )
        self.status_label.pack()

    def _create_instrument_row(self, parent, label_text: str, attr_name: str):
        row = ctk.CTkFrame(parent, fg_color="transparent")
        row.pack(fill="x", pady=2)

        ctk.CTkLabel(row, text=label_text, width=90, anchor="w").pack(side="left")

        combo = ctk.CTkComboBox(
            row, values=INSTRUMENT_NAMES, width=300, state="readonly"
        )
        combo.set(INSTRUMENT_NAMES[0] if INSTRUMENT_NAMES else "")
        combo.pack(side="left", fill="x", expand=True)

        setattr(self, attr_name, combo)

    def _create_footer(self):
        footer = ctk.CTkFrame(self, fg_color="transparent", height=30)
        footer.grid(row=2, column=0, padx=20, pady=(0, 10), sticky="ew")

        ctk.CTkLabel(
            footer,
            text="MusicMaths | Musique generee par les mathematiques | phi = 1.618...",
            font=ctk.CTkFont(size=11),
            text_color="gray"
        ).pack(side="left")

        ctk.CTkLabel(
            footer,
            text="MIDI Output",
            font=ctk.CTkFont(size=11),
            text_color="gray"
        ).pack(side="right")

    def _on_tempo_change(self, value):
        self.tempo_value.configure(text=f"{int(value)} BPM")

    def _on_duration_change(self, value):
        self.duration_value.configure(text=f"{int(value)} mesures")

    def _get_key_root_midi(self) -> int | None:
        if not self.use_custom_key.get():
            return None
        note = self.key_combo.get()
        octave = int(self.octave_combo.get())
        note_idx = NOTE_NAMES.index(note)
        return 12 * (octave + 1) + note_idx

    def _get_instruments(self) -> dict:
        return {
            "melody": ALL_INSTRUMENTS.get(self.melody_combo.get(), 0),
            "chords": ALL_INSTRUMENTS.get(self.chords_combo.get(), 48),
            "bass": ALL_INSTRUMENTS.get(self.bass_combo.get(), 32),
            "pad": ALL_INSTRUMENTS.get(self.pad_combo.get(), 88),
        }

    def _on_generate(self):
        if self.is_generating:
            return

        # Ask for save location
        emotion = self.selected_emotion.get()
        output_path = filedialog.asksaveasfilename(
            title="Sauvegarder le fichier MIDI",
            defaultextension=".mid",
            filetypes=[("MIDI files", "*.mid"), ("All files", "*.*")],
            initialfile=f"musicmaths_{emotion}.mid",
        )
        if not output_path:
            return

        self.is_generating = True
        self.generate_btn.configure(state="disabled", text="Generation en cours...")
        self.progress.set(0)
        self.status_label.configure(text="Generation en cours...", text_color="#FFD700")

        # Get parameters
        params = {
            "emotion": emotion,
            "duration_bars": int(self.duration_slider.get()),
            "instruments": self._get_instruments(),
            "output_path": output_path,
            "tempo_override": int(self.tempo_slider.get()),
            "key_root": self._get_key_root_midi(),
            "seed": None,
        }

        seed_text = self.seed_entry.get().strip()
        if seed_text:
            try:
                params["seed"] = int(seed_text)
            except ValueError:
                params["seed"] = hash(seed_text) % (2**31)

        # Generate in background thread
        thread = threading.Thread(target=self._generate_thread, args=(params,))
        thread.daemon = True
        thread.start()

        # Animate progress
        self._animate_progress(0.0)

    def _animate_progress(self, value):
        if not self.is_generating:
            return
        value = min(value + 0.02, 0.95)
        self.progress.set(value)
        self.after(50, self._animate_progress, value)

    def _generate_thread(self, params):
        try:
            path = generate_music(**params)
            self.after(0, self._on_generate_success, path)
        except Exception as e:
            self.after(0, self._on_generate_error, str(e))

    def _on_generate_success(self, path: str):
        self.is_generating = False
        self.progress.set(1.0)
        self.generate_btn.configure(state="normal", text="Generer la Musique")
        self.status_label.configure(
            text=f"Fichier genere: {os.path.basename(path)}",
            text_color="#1DB954"
        )

        # Ask to open
        result = messagebox.askyesno(
            "Succes",
            f"Musique generee avec succes!\n\n"
            f"Fichier: {path}\n\n"
            f"Voulez-vous ouvrir le fichier?"
        )
        if result:
            os.startfile(path)

    def _on_generate_error(self, error: str):
        self.is_generating = False
        self.progress.set(0)
        self.generate_btn.configure(state="normal", text="Generer la Musique")
        self.status_label.configure(text=f"Erreur: {error}", text_color="#FF4444")
        messagebox.showerror("Erreur", f"Erreur lors de la generation:\n\n{error}")


def main():
    app = MusicMathsApp()
    app.mainloop()


if __name__ == "__main__":
    main()
