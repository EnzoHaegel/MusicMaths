"""
Music Generator Engine
======================
Generates multi-track MIDI files based on emotion parameters.
Uses mathematical relationships between musical elements and emotions.
"""

import random
import os
from midiutil import MIDIFile
from music_emotion_data import (
    MODES, ADDITIONAL_SCALES, EMOTION_PRESETS, EMOTION_TO_BPM,
    CHORD_PROGRESSIONS, RHYTHM_EMOTION_MAP, EMOTIONAL_ARCS,
    ARTICULATIONS, DYNAMICS, GM_INSTRUMENTS, EMOTION_INSTRUMENTS,
    GOLDEN_RATIO, GOLDEN_RATIO_STRUCTURE,
    get_scale_notes, get_chord_midi, build_progression_midi,
    numeral_to_semitones, midi_to_frequency,
)


# Register mapping: name -> (lowest_midi, highest_midi)
REGISTER_RANGES = {
    "low": (36, 60),
    "low_middle": (48, 72),
    "middle": (60, 84),
    "middle_high": (65, 89),
    "full": (36, 96),
}

# Drum map (General MIDI channel 10, note assignments)
DRUM_MAP = {
    "kick": 36,
    "snare": 38,
    "closed_hihat": 42,
    "open_hihat": 46,
    "crash": 49,
    "ride": 51,
    "floor_tom": 43,
    "high_tom": 50,
}


def get_velocity_at_position(position: float, arc_name: str, base_velocity: int) -> int:
    """Get velocity at a given position (0.0-1.0) along a dynamic arc."""
    if arc_name not in EMOTIONAL_ARCS:
        return base_velocity

    arc = EMOTIONAL_ARCS[arc_name]["arc"]
    # Find surrounding points
    for i in range(len(arc) - 1):
        pos1, dyn1 = arc[i]
        pos2, dyn2 = arc[i + 1]
        if pos1 <= position <= pos2:
            # Linear interpolation between dynamic levels
            v1 = DYNAMICS[dyn1]["velocity"]
            v2 = DYNAMICS[dyn2]["velocity"]
            t = (position - pos1) / (pos2 - pos1) if pos2 != pos1 else 0
            velocity = int(v1 + t * (v2 - v1))
            # Scale relative to base velocity
            scale = velocity / 80  # normalize around mf
            return max(1, min(127, int(base_velocity * scale)))

    return base_velocity


def generate_melody_pattern(scale_notes: list, num_notes: int, emotion: str,
                            register: str = "middle") -> list:
    """
    Generate a melodic pattern using mathematical principles.

    Uses a combination of:
    - Stepwise motion (conjunct) for smooth, connected melodies
    - Leaps for energy and surprise
    - Golden ratio for phrase structure
    - Emotion-specific tendencies (ascending=happy, descending=sad)
    """
    low, high = REGISTER_RANGES.get(register, (60, 84))

    # Build extended scale across the register
    extended_scale = []
    octave_offset = -2
    while True:
        for note in scale_notes:
            n = note + (octave_offset * 12)
            if low <= n <= high:
                extended_scale.append(n)
        octave_offset += 1
        if (scale_notes[0] + octave_offset * 12) > high:
            break

    extended_scale = sorted(set(extended_scale))
    if not extended_scale:
        extended_scale = list(range(low, high + 1))

    # Emotion-specific melody tendencies
    preset = EMOTION_PRESETS.get(emotion, EMOTION_PRESETS.get("happy"))
    syncopation = preset.get("rhythm_syncopation", 0.3)

    # Direction bias: positive = ascending tendency, negative = descending
    direction_bias = {
        "happy": 0.3, "triumphant": 0.4, "energetic": 0.3, "epic": 0.2,
        "sad": -0.3, "melancholic": -0.3, "dark": -0.2, "nostalgic": -0.1,
        "peaceful": 0.0, "dreamy": 0.1, "mysterious": 0.0, "romantic": 0.1,
        "angry": 0.0, "tense": -0.1, "jazzy": 0.0,
    }.get(emotion, 0.0)

    # Step size tendency: small = smooth, large = jumpy
    leap_probability = {
        "happy": 0.3, "triumphant": 0.4, "energetic": 0.5, "epic": 0.4,
        "sad": 0.15, "peaceful": 0.1, "dreamy": 0.2, "romantic": 0.2,
        "angry": 0.6, "tense": 0.5, "mysterious": 0.4, "jazzy": 0.5,
        "dark": 0.25, "nostalgic": 0.2,
    }.get(emotion, 0.3)

    melody = []
    # Start near the middle of the register
    mid_idx = len(extended_scale) // 2
    current_idx = mid_idx

    for i in range(num_notes):
        melody.append(extended_scale[current_idx])

        # Determine next note movement
        position = i / max(num_notes - 1, 1)

        # Apply golden ratio phrasing: tendency to peak at ~61.8%
        golden_pull = 0
        if position < GOLDEN_RATIO - 0.382:
            golden_pull = 0.1  # ascending toward climax
        elif position > GOLDEN_RATIO:
            golden_pull = -0.1  # descending after climax

        # Decide step or leap
        if random.random() < leap_probability:
            step = random.choice([-3, -2, 2, 3])
        else:
            step = random.choice([-1, 1])

        # Apply direction bias and golden ratio pull
        if random.random() < 0.5 + direction_bias + golden_pull:
            step = abs(step)
        else:
            step = -abs(step)

        current_idx = max(0, min(len(extended_scale) - 1, current_idx + step))

    return melody


def generate_rhythm_pattern(num_notes: int, beats_per_bar: int, num_bars: int,
                            emotion: str) -> list:
    """
    Generate note durations and start times.

    Returns list of (start_beat, duration) tuples.
    """
    rhythm_data = RHYTHM_EMOTION_MAP.get(emotion, RHYTHM_EMOTION_MAP.get("happy"))
    if rhythm_data is None:
        rhythm_data = {"note_density": 1.0, "syncopation": 0.3, "regularity": 0.7}

    density = rhythm_data["note_density"]
    syncopation = rhythm_data["syncopation"]
    regularity = rhythm_data["regularity"]

    # Base note durations (in beats)
    if density <= 0.5:
        base_durations = [2.0, 1.5, 1.0]  # long notes
    elif density <= 1.0:
        base_durations = [1.0, 0.75, 0.5]  # medium notes
    elif density <= 1.5:
        base_durations = [0.5, 0.75, 0.25, 1.0]  # shorter notes
    else:
        base_durations = [0.25, 0.5, 0.375]  # very short notes

    total_beats = beats_per_bar * num_bars
    rhythm = []
    current_beat = 0.0

    for i in range(num_notes):
        if current_beat >= total_beats:
            break

        # Choose duration
        duration = random.choice(base_durations)

        # Apply syncopation: occasionally offset by half beat
        offset = 0.0
        if random.random() < syncopation and current_beat > 0:
            offset = random.choice([0.25, 0.5])

        start = current_beat + offset

        # Ensure we don't exceed total beats
        if start + duration > total_beats:
            duration = max(0.25, total_beats - start)

        # Occasionally add rests (gaps) for breathing
        if random.random() > regularity and i > 0:
            current_beat += random.choice([0.25, 0.5])
            start = current_beat

        if start < total_beats:
            rhythm.append((start, duration))

        current_beat = start + duration

    return rhythm[:num_notes]


def generate_bass_line(chord_progression_midi: list, beats_per_chord: float,
                       emotion: str) -> list:
    """
    Generate a bass line from chord roots.
    Returns list of (pitch, start_beat, duration, velocity).
    """
    bass_notes = []
    current_beat = 0.0

    preset = EMOTION_PRESETS.get(emotion, EMOTION_PRESETS.get("happy"))
    base_vel = preset.get("velocity_base", 80)

    for chord_notes in chord_progression_midi:
        root = chord_notes[0]
        # Bass plays in low octave
        bass_root = root
        while bass_root > 48:
            bass_root -= 12
        while bass_root < 28:
            bass_root += 12

        density = RHYTHM_EMOTION_MAP.get(emotion, {}).get("note_density", 1.0)

        if density <= 0.6:
            # Whole notes for slow/calm emotions
            bass_notes.append((bass_root, current_beat, beats_per_chord, base_vel - 10))
        elif density <= 1.2:
            # Root + fifth pattern
            fifth = bass_root + 7
            half = beats_per_chord / 2
            bass_notes.append((bass_root, current_beat, half, base_vel - 5))
            bass_notes.append((fifth, current_beat + half, half, base_vel - 15))
        else:
            # Walking bass / driving pattern
            fifth = bass_root + 7
            octave = bass_root + 12
            quarter = beats_per_chord / 4
            bass_notes.append((bass_root, current_beat, quarter, base_vel))
            bass_notes.append((fifth, current_beat + quarter, quarter, base_vel - 10))
            bass_notes.append((octave, current_beat + 2 * quarter, quarter, base_vel - 5))
            bass_notes.append((fifth, current_beat + 3 * quarter, quarter, base_vel - 10))

        current_beat += beats_per_chord

    return bass_notes


def generate_drum_pattern(beats_per_bar: int, num_bars: int, emotion: str) -> list:
    """
    Generate a drum pattern.
    Returns list of (drum_note, start_beat, duration, velocity).
    """
    rhythm_data = RHYTHM_EMOTION_MAP.get(emotion, RHYTHM_EMOTION_MAP.get("happy"))
    if rhythm_data is None:
        rhythm_data = {"note_density": 1.0, "syncopation": 0.3, "regularity": 0.7}

    density = rhythm_data["note_density"]
    syncopation_level = rhythm_data["syncopation"]

    drums = []
    total_beats = beats_per_bar * num_bars

    for bar in range(num_bars):
        bar_start = bar * beats_per_bar

        # Kick drum pattern
        drums.append((DRUM_MAP["kick"], bar_start, 0.5, 100))
        if density > 0.8:
            drums.append((DRUM_MAP["kick"], bar_start + 2, 0.5, 90))
        if density > 1.5:
            drums.append((DRUM_MAP["kick"], bar_start + 2.5, 0.5, 80))

        # Snare on beats 2 and 4 (standard backbeat)
        if beats_per_bar >= 4:
            drums.append((DRUM_MAP["snare"], bar_start + 1, 0.5, 95))
            drums.append((DRUM_MAP["snare"], bar_start + 3, 0.5, 95))
        elif beats_per_bar == 3:
            drums.append((DRUM_MAP["snare"], bar_start + 2, 0.5, 90))

        # Hi-hat pattern
        hihat_step = 0.5 if density > 1.0 else 1.0
        beat = 0.0
        while beat < beats_per_bar:
            vel = 70 if int(beat) == beat else 55
            # Syncopation: occasionally skip or accent
            if random.random() < syncopation_level * 0.3:
                vel = random.choice([40, 90])
            drums.append((DRUM_MAP["closed_hihat"], bar_start + beat, hihat_step * 0.8, vel))
            beat += hihat_step

        # Crash on first beat of first bar and occasional bars
        if bar == 0 or (bar % 4 == 0 and random.random() < 0.5):
            drums.append((DRUM_MAP["crash"], bar_start, 1.0, 100))

    return drums


def generate_chord_track(chord_progression_midi: list, beats_per_chord: float,
                         emotion: str, base_velocity: int) -> list:
    """
    Generate chord accompaniment.
    Returns list of (pitch, start_beat, duration, velocity).
    """
    notes = []
    current_beat = 0.0

    articulation = EMOTION_PRESETS.get(emotion, {}).get("articulation", "legato")
    gap = ARTICULATIONS.get(articulation, {}).get("note_gap_fraction", 0.0)

    for chord_midi in chord_progression_midi:
        duration = beats_per_chord * (1.0 - gap)
        for pitch in chord_midi:
            # Keep chords in a comfortable range
            p = pitch
            while p > 80:
                p -= 12
            while p < 48:
                p += 12
            vel = base_velocity - 15 + random.randint(-5, 5)
            vel = max(1, min(127, vel))
            notes.append((p, current_beat, duration, vel))
        current_beat += beats_per_chord

    return notes


def generate_music(emotion: str = "happy",
                   duration_bars: int = 16,
                   instruments: dict = None,
                   output_path: str = "output.mid",
                   tempo_override: int = None,
                   key_root: int = None,
                   seed: int = None) -> str:
    """
    Generate a complete multi-track MIDI file based on emotion.

    Args:
        emotion: Target emotion (e.g., 'happy', 'sad', 'epic')
        duration_bars: Number of bars to generate
        instruments: Dict mapping track names to GM program numbers
                     Keys: 'melody', 'chords', 'bass', 'pad'
        output_path: Path to save the MIDI file
        tempo_override: Override the emotion-suggested tempo
        key_root: Override the key root MIDI note
        seed: Random seed for reproducibility

    Returns:
        Path to the generated MIDI file.
    """
    if seed is not None:
        random.seed(seed)

    # Get emotion preset
    emotion_lower = emotion.lower()
    preset = EMOTION_PRESETS.get(emotion_lower)
    if preset is None:
        # Fallback: try to build from data
        bpm_range = EMOTION_TO_BPM.get(emotion_lower, (100, 120))
        preset = {
            "mode": "ionian",
            "tempo": (bpm_range[0] + bpm_range[1]) // 2,
            "progression": ["I", "V", "vi", "IV"],
            "key_root": 60,
            "velocity_base": 80,
            "articulation": "legato",
            "dynamics_arc": "swell",
            "rhythm_syncopation": 0.3,
            "rhythm_swing": 0.0,
            "register": "middle",
        }

    # Apply overrides
    tempo = tempo_override if tempo_override else preset["tempo"]
    root = key_root if key_root is not None else preset["key_root"]
    mode = preset["mode"]
    progression_numerals = preset["progression"]
    velocity_base = preset["velocity_base"]
    arc_name = preset["dynamics_arc"]
    register = preset.get("register", "middle")

    # Default instruments from emotion data
    if instruments is None:
        emotion_instr = EMOTION_INSTRUMENTS.get(emotion_lower, [0, 48, 32, 88])
        instruments = {
            "melody": emotion_instr[0] if len(emotion_instr) > 0 else 0,
            "chords": emotion_instr[1] if len(emotion_instr) > 1 else 48,
            "bass": emotion_instr[2] if len(emotion_instr) > 2 else 32,
            "pad": emotion_instr[3] if len(emotion_instr) > 3 else 88,
        }

    # Build scale and progression
    scale_notes = get_scale_notes(root, mode)
    beats_per_bar = 4
    total_beats = beats_per_bar * duration_bars

    # Build chord progression - repeat to fill duration
    chord_midi_single = build_progression_midi(root, progression_numerals)
    beats_per_chord = beats_per_bar  # one chord per bar by default

    # If progression is shorter than duration, tile it
    num_repeats = (duration_bars // len(progression_numerals)) + 1
    chord_progression = (chord_midi_single * num_repeats)[:duration_bars]

    # Calculate melody notes count based on rhythm density
    rhythm_data = RHYTHM_EMOTION_MAP.get(emotion_lower)
    if rhythm_data:
        notes_per_bar = max(2, int(rhythm_data["note_density"] * beats_per_bar))
    else:
        notes_per_bar = 4
    total_melody_notes = notes_per_bar * duration_bars

    # Generate components
    melody = generate_melody_pattern(scale_notes, total_melody_notes, emotion_lower, register)
    rhythm = generate_rhythm_pattern(total_melody_notes, beats_per_bar, duration_bars, emotion_lower)
    bass_line = generate_bass_line(chord_progression, beats_per_chord, emotion_lower)
    chord_track = generate_chord_track(chord_progression, beats_per_chord, emotion_lower, velocity_base)

    # Generate drums (skip for very calm emotions)
    include_drums = emotion_lower not in ["peaceful", "dreamy", "calm", "serene"]
    if include_drums:
        drum_notes = generate_drum_pattern(beats_per_bar, duration_bars, emotion_lower)

    # Create MIDI file
    num_tracks = 5 if include_drums else 4
    midi = MIDIFile(num_tracks)

    track_names = ["Melody", "Chords", "Bass", "Pad"]
    if include_drums:
        track_names.append("Drums")

    for i, name in enumerate(track_names):
        midi.addTrackName(i, 0, name)
        midi.addTempo(i, 0, tempo)

    # Set instruments (program changes)
    midi.addProgramChange(0, 0, 0, instruments["melody"])   # Melody
    midi.addProgramChange(1, 1, 0, instruments["chords"])   # Chords
    midi.addProgramChange(2, 2, 0, instruments["bass"])     # Bass
    midi.addProgramChange(3, 3, 0, instruments["pad"])      # Pad

    # Track 0: Melody
    min_notes = min(len(melody), len(rhythm))
    for i in range(min_notes):
        pitch = melody[i]
        start, duration = rhythm[i]
        position = start / total_beats
        velocity = get_velocity_at_position(position, arc_name, velocity_base)
        velocity = max(1, min(127, velocity + random.randint(-5, 5)))
        midi.addNote(0, 0, pitch, start, duration, velocity)

    # Track 1: Chords
    for pitch, start, duration, velocity in chord_track:
        position = start / total_beats
        vel = get_velocity_at_position(position, arc_name, velocity)
        midi.addNote(1, 1, pitch, start, duration, max(1, min(127, vel)))

    # Track 2: Bass
    for pitch, start, duration, velocity in bass_line:
        position = start / total_beats
        vel = get_velocity_at_position(position, arc_name, velocity)
        midi.addNote(2, 2, pitch, start, duration, max(1, min(127, vel)))

    # Track 3: Pad (sustained chords, softer)
    pad_instrument = instruments["pad"]
    current_beat = 0.0
    for chord_midi in chord_progression:
        for pitch in chord_midi:
            p = pitch
            while p > 72:
                p -= 12
            while p < 48:
                p += 12
            position = current_beat / total_beats
            vel = get_velocity_at_position(position, arc_name, velocity_base - 25)
            vel = max(1, min(127, vel))
            midi.addNote(3, 3, p, current_beat, beats_per_chord * 0.95, vel)
        current_beat += beats_per_chord

    # Track 4: Drums (channel 9)
    if include_drums:
        for drum_note, start, duration, velocity in drum_notes:
            position = start / total_beats
            vel = get_velocity_at_position(position, arc_name, velocity)
            vel = max(1, min(127, vel))
            midi.addNote(4, 9, drum_note, start, duration, vel)

    # Write file
    os.makedirs(os.path.dirname(os.path.abspath(output_path)), exist_ok=True)
    with open(output_path, "wb") as f:
        midi.writeFile(f)

    return os.path.abspath(output_path)


def get_available_emotions() -> list:
    """Return list of available emotion presets."""
    return sorted(EMOTION_PRESETS.keys())


def get_available_instruments() -> dict:
    """Return the GM instruments dictionary."""
    return GM_INSTRUMENTS


def get_instrument_name(program: int) -> str:
    """Get instrument name from GM program number."""
    for name, num in GM_INSTRUMENTS.items():
        if num == program:
            return name.replace("_", " ").title()
    return f"Program {program}"


if __name__ == "__main__":
    import sys
    emotion = sys.argv[1] if len(sys.argv) > 1 else "happy"
    path = generate_music(emotion=emotion, output_path=f"output_{emotion}.mid")
    print(f"Generated: {path}")
