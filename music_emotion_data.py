"""
Music-Emotion Mapping Data
==========================
Concrete, actionable data structures mapping musical parameters to emotions.
Based on music theory, psychoacoustics research, and the valence-arousal model.

This module provides dictionaries and constants that can be directly used
in a music generator to produce emotionally-targeted compositions.

Sources:
- Schubart's key-emotion associations (1806)
- Valence-arousal circumplex model (Russell, 1980)
- Music psychology research on tempo, mode, and dynamics
- Just intonation and equal temperament tuning systems
- Harmonic series and Fibonacci/golden ratio in music
"""

# =============================================================================
# 1. MUSICAL MODES AND EMOTIONS
# =============================================================================
# Each mode is defined by its interval pattern (in semitones from root),
# its whole/half step formula, and emotional associations.
# Modes are ordered from "brightest" to "darkest".

MODES = {
    "lydian": {
        "intervals": [0, 2, 4, 6, 7, 9, 11],       # W W W H W W H
        "steps": "W W W H W W H",
        "quality": "major",
        "brightness": 7,  # brightest (scale 1-7)
        "emotions": ["dreamy", "ethereal", "wonder", "hopeful", "floating",
                      "heavenly", "uplifting", "magical"],
        "characteristic_note": "raised 4th (augmented 4th)",
        "description": "Creates a floating, dreamlike feeling due to the raised "
                       "4th which provides little tension to resolve.",
        "genres": ["film scores", "ambient", "new age", "art rock"],
        "example_use": "E.T. theme (John Williams), Simpsons theme",
    },
    "ionian": {
        "intervals": [0, 2, 4, 5, 7, 9, 11],       # W W H W W W H
        "steps": "W W H W W W H",
        "quality": "major",
        "brightness": 6,
        "emotions": ["happy", "bright", "joyful", "innocent", "cheerful",
                      "triumphant", "stable", "reassuring"],
        "characteristic_note": "natural 4th and 7th (standard major scale)",
        "description": "The standard major scale. Bright, stable, resolved. "
                       "At slow tempos: royal/majestic. At fast tempos: triumphant.",
        "genres": ["pop", "classical", "children's music", "anthems"],
        "example_use": "Most pop songs, 'Happy Birthday'",
    },
    "mixolydian": {
        "intervals": [0, 2, 4, 5, 7, 9, 10],       # W W H W W H W
        "steps": "W W H W W H W",
        "quality": "major",
        "brightness": 5,
        "emotions": ["bluesy", "relaxed", "bittersweet", "cool", "carefree",
                      "adventurous", "laid-back", "searching"],
        "characteristic_note": "flat 7th",
        "description": "The 'blues mode'. The flat 7 gives a bluesy, slightly "
                       "unresolved feel. Neither fully major nor minor.",
        "genres": ["blues", "rock", "folk", "funk", "celtic"],
        "example_use": "'Sweet Home Alabama', 'Norwegian Wood'",
    },
    "dorian": {
        "intervals": [0, 2, 3, 5, 7, 9, 10],       # W H W W W H W
        "steps": "W H W W W H W",
        "quality": "minor",
        "brightness": 4,
        "emotions": ["melancholic", "jazzy", "sophisticated", "hopeful_sadness",
                      "thoughtful", "uncertain", "cool", "groovy"],
        "characteristic_note": "raised 6th (natural 6th in a minor context)",
        "description": "Minor scale with a brighter twist from the raised 6th. "
                       "Feels minor but with subtle optimism and warmth.",
        "genres": ["jazz", "funk", "blues", "soul", "progressive rock"],
        "example_use": "'So What' (Miles Davis), 'Eleanor Rigby'",
    },
    "aeolian": {
        "intervals": [0, 2, 3, 5, 7, 8, 10],       # W H W W H W W
        "steps": "W H W W H W W",
        "quality": "minor",
        "brightness": 3,
        "emotions": ["sad", "melancholic", "romantic", "dark", "introspective",
                      "sorrowful", "emotional", "dramatic"],
        "characteristic_note": "flat 6th and flat 7th (standard natural minor)",
        "description": "The standard natural minor scale. Classic sadness and "
                       "melancholy. Darker than Dorian but balanced.",
        "genres": ["ballads", "metal", "classical", "pop ballads"],
        "example_use": "'Stairway to Heaven', 'Losing My Religion'",
    },
    "phrygian": {
        "intervals": [0, 1, 3, 5, 7, 8, 10],       # H W W W H W W
        "steps": "H W W W H W W",
        "quality": "minor",
        "brightness": 2,
        "emotions": ["dark", "exotic", "tense", "mysterious", "passionate",
                      "dramatic", "Spanish", "Middle_Eastern"],
        "characteristic_note": "flat 2nd",
        "description": "The flat 2nd creates immediate tension and exoticism. "
                       "Strongly associated with flamenco and metal.",
        "genres": ["flamenco", "metal", "Middle Eastern", "film scores"],
        "example_use": "Flamenco music, 'War' (Joe Satriani)",
    },
    "locrian": {
        "intervals": [0, 1, 3, 5, 6, 8, 10],       # H W W H W W W
        "steps": "H W W H W W W",
        "quality": "diminished",
        "brightness": 1,  # darkest
        "emotions": ["unstable", "dissonant", "tense", "anxious", "fearful",
                      "unsettling", "eerie", "unresolved"],
        "characteristic_note": "flat 2nd and flat 5th (diminished 5th)",
        "description": "The most unstable mode. The diminished 5th removes the "
                       "sense of a stable tonic. Rarely used except for tension.",
        "genres": ["experimental", "avant-garde", "horror soundtracks"],
        "example_use": "Horror film scores, tension building passages",
    },
}

# Additional scales beyond the 7 modes
ADDITIONAL_SCALES = {
    "harmonic_minor": {
        "intervals": [0, 2, 3, 5, 7, 8, 11],
        "emotions": ["dramatic", "exotic", "classical", "tense", "passionate"],
        "description": "Natural minor with raised 7th. Creates an augmented 2nd "
                       "interval between 6th and 7th degrees (exotic sound).",
    },
    "melodic_minor": {
        "intervals": [0, 2, 3, 5, 7, 9, 11],  # ascending form
        "emotions": ["jazzy", "sophisticated", "smooth", "ambiguous"],
        "description": "Natural minor with raised 6th and 7th ascending.",
    },
    "pentatonic_major": {
        "intervals": [0, 2, 4, 7, 9],
        "emotions": ["simple", "folk", "uplifting", "universal", "open"],
        "description": "Five-note scale. Found in virtually all world music traditions.",
    },
    "pentatonic_minor": {
        "intervals": [0, 3, 5, 7, 10],
        "emotions": ["bluesy", "soulful", "universal", "melancholic"],
        "description": "Minor pentatonic. Foundation of blues and rock solos.",
    },
    "blues": {
        "intervals": [0, 3, 5, 6, 7, 10],
        "emotions": ["bluesy", "gritty", "soulful", "raw", "emotional"],
        "description": "Minor pentatonic + blue note (flat 5th/sharp 4th).",
    },
    "whole_tone": {
        "intervals": [0, 2, 4, 6, 8, 10],
        "emotions": ["dreamy", "surreal", "floating", "ambiguous", "impressionistic"],
        "description": "All whole steps. No leading tone, no resolution. Used by Debussy.",
    },
    "chromatic": {
        "intervals": [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11],
        "emotions": ["tense", "anxious", "chaotic", "descending_despair"],
        "description": "All 12 semitones. Often used for tension or comedy.",
    },
    "hungarian_minor": {
        "intervals": [0, 2, 3, 6, 7, 8, 11],
        "emotions": ["exotic", "dramatic", "mysterious", "intense"],
        "description": "Also called Gypsy minor. Very dramatic and exotic.",
    },
}


# =============================================================================
# 2. INTERVALS: MATHEMATICAL RATIOS AND CONSONANCE/DISSONANCE
# =============================================================================
# Frequency ratios for all 12 intervals in just intonation and equal temperament.
# Consonance rating: 1.0 = perfect consonance, 0.0 = maximum dissonance.

INTERVALS = {
    "unison": {
        "semitones": 0,
        "just_ratio": (1, 1),
        "just_decimal": 1.0,
        "equal_temperament": 1.0,           # 2^(0/12)
        "cents_just": 0,
        "cents_equal": 0,
        "consonance": 1.0,
        "category": "perfect_consonance",
        "emotion": "stability",
    },
    "minor_second": {
        "semitones": 1,
        "just_ratio": (16, 15),
        "just_decimal": 1.0667,
        "equal_temperament": 1.05946,       # 2^(1/12)
        "cents_just": 112,
        "cents_equal": 100,
        "consonance": 0.1,
        "category": "sharp_dissonance",
        "emotion": "tension, clash, unease",
    },
    "major_second": {
        "semitones": 2,
        "just_ratio": (9, 8),
        "just_decimal": 1.125,
        "equal_temperament": 1.12246,       # 2^(2/12)
        "cents_just": 204,
        "cents_equal": 200,
        "consonance": 0.3,
        "category": "mild_dissonance",
        "emotion": "brightness, movement, anticipation",
    },
    "minor_third": {
        "semitones": 3,
        "just_ratio": (6, 5),
        "just_decimal": 1.2,
        "equal_temperament": 1.18921,       # 2^(3/12)
        "cents_just": 316,
        "cents_equal": 300,
        "consonance": 0.7,
        "category": "imperfect_consonance",
        "emotion": "sadness, tenderness, intimacy",
    },
    "major_third": {
        "semitones": 4,
        "just_ratio": (5, 4),
        "just_decimal": 1.25,
        "equal_temperament": 1.25992,       # 2^(4/12)
        "cents_just": 386,
        "cents_equal": 400,
        "consonance": 0.75,
        "category": "imperfect_consonance",
        "emotion": "happiness, warmth, sweetness",
    },
    "perfect_fourth": {
        "semitones": 5,
        "just_ratio": (4, 3),
        "just_decimal": 1.3333,
        "equal_temperament": 1.33484,       # 2^(5/12)
        "cents_just": 498,
        "cents_equal": 500,
        "consonance": 0.85,
        "category": "perfect_consonance",
        "emotion": "openness, resolution, calm strength",
    },
    "tritone": {
        "semitones": 6,
        "just_ratio": (45, 32),
        "just_decimal": 1.40625,
        "equal_temperament": 1.41421,       # 2^(6/12) = sqrt(2)
        "cents_just": 590,
        "cents_equal": 600,
        "consonance": 0.05,
        "category": "sharp_dissonance",
        "emotion": "evil, danger, instability, the 'devil's interval'",
    },
    "perfect_fifth": {
        "semitones": 7,
        "just_ratio": (3, 2),
        "just_decimal": 1.5,
        "equal_temperament": 1.49831,       # 2^(7/12)
        "cents_just": 702,
        "cents_equal": 700,
        "consonance": 0.95,
        "category": "perfect_consonance",
        "emotion": "power, strength, stability, openness",
    },
    "minor_sixth": {
        "semitones": 8,
        "just_ratio": (8, 5),
        "just_decimal": 1.6,
        "equal_temperament": 1.58740,       # 2^(8/12)
        "cents_just": 814,
        "cents_equal": 800,
        "consonance": 0.65,
        "category": "imperfect_consonance",
        "emotion": "bittersweet, anguish, longing",
    },
    "major_sixth": {
        "semitones": 9,
        "just_ratio": (5, 3),
        "just_decimal": 1.6667,
        "equal_temperament": 1.68179,       # 2^(9/12)
        "cents_just": 884,
        "cents_equal": 900,
        "consonance": 0.7,
        "category": "imperfect_consonance",
        "emotion": "warmth, sweetness, gentle happiness",
    },
    "minor_seventh": {
        "semitones": 10,
        "just_ratio": (9, 5),
        "just_decimal": 1.8,
        "equal_temperament": 1.78180,       # 2^(10/12)
        "cents_just": 1018,
        "cents_equal": 1000,
        "consonance": 0.35,
        "category": "mild_dissonance",
        "emotion": "bluesy, yearning, unresolved tension",
    },
    "major_seventh": {
        "semitones": 11,
        "just_ratio": (15, 8),
        "just_decimal": 1.875,
        "equal_temperament": 1.88775,       # 2^(11/12)
        "cents_just": 1088,
        "cents_equal": 1100,
        "consonance": 0.2,
        "category": "mild_dissonance",
        "emotion": "dreamy tension, sophistication, bittersweet longing",
    },
    "octave": {
        "semitones": 12,
        "just_ratio": (2, 1),
        "just_decimal": 2.0,
        "equal_temperament": 2.0,           # 2^(12/12)
        "cents_just": 1200,
        "cents_equal": 1200,
        "consonance": 1.0,
        "category": "perfect_consonance",
        "emotion": "completeness, resolution, reinforcement",
    },
}

# Consonance ranking from most to least consonant
CONSONANCE_RANKING = [
    "unison",          # 1:1
    "octave",          # 2:1
    "perfect_fifth",   # 3:2
    "perfect_fourth",  # 4:3
    "major_third",     # 5:4
    "minor_third",     # 6:5
    "major_sixth",     # 5:3
    "minor_sixth",     # 8:5
    "minor_seventh",   # 9:5
    "major_second",    # 9:8
    "major_seventh",   # 15:8
    "minor_second",    # 16:15
    "tritone",         # 45:32
]


# =============================================================================
# 3. TEMPO (BPM) AND EMOTION
# =============================================================================
# Based on research using the valence-arousal model.
# Heart rate reference: resting ~60-100 BPM, relaxed ~72 BPM, average ~90 BPM.

TEMPO_EMOTION_MAP = {
    "grave": {
        "bpm_range": (20, 40),
        "bpm_center": 30,
        "valence": -0.6,       # -1 (negative) to +1 (positive)
        "arousal": -0.8,       # -1 (calm) to +1 (energetic)
        "emotions": ["solemn", "funeral", "very_heavy", "dread"],
    },
    "largo": {
        "bpm_range": (40, 60),
        "bpm_center": 50,
        "valence": -0.4,
        "arousal": -0.7,
        "emotions": ["solemn", "dignified", "peaceful", "contemplative"],
    },
    "larghetto": {
        "bpm_range": (60, 66),
        "bpm_center": 63,
        "valence": -0.2,
        "arousal": -0.5,
        "emotions": ["sad", "longing", "reflective", "tender"],
    },
    "adagio": {
        "bpm_range": (66, 76),
        "bpm_center": 71,
        "valence": -0.1,
        "arousal": -0.4,
        "emotions": ["calm", "serene", "meditative", "gentle", "romantic"],
    },
    "andante": {
        "bpm_range": (76, 108),
        "bpm_center": 92,
        "valence": 0.1,
        "arousal": -0.2,
        "emotions": ["walking_pace", "relaxed", "storytelling", "warm", "neutral"],
    },
    "moderato": {
        "bpm_range": (108, 120),
        "bpm_center": 114,
        "valence": 0.3,
        "arousal": 0.0,
        "emotions": ["moderate", "balanced", "pleasant", "conversational"],
    },
    "allegro_moderato": {
        "bpm_range": (120, 132),
        "bpm_center": 126,
        "valence": 0.5,
        "arousal": 0.3,
        "emotions": ["upbeat", "happy", "lively", "confident"],
    },
    "allegro": {
        "bpm_range": (132, 168),
        "bpm_center": 150,
        "valence": 0.6,
        "arousal": 0.6,
        "emotions": ["joyful", "energetic", "excited", "triumphant"],
    },
    "vivace": {
        "bpm_range": (168, 180),
        "bpm_center": 174,
        "valence": 0.4,
        "arousal": 0.8,
        "emotions": ["very_lively", "spirited", "exhilarating", "intense"],
    },
    "presto": {
        "bpm_range": (180, 200),
        "bpm_center": 190,
        "valence": 0.2,
        "arousal": 0.9,
        "emotions": ["frantic", "urgent", "thrilling", "anxious"],
    },
    "prestissimo": {
        "bpm_range": (200, 300),
        "bpm_center": 220,
        "valence": 0.0,
        "arousal": 1.0,
        "emotions": ["extremely_fast", "chaotic", "frenzied", "overwhelming"],
    },
}

# Direct emotion-to-BPM lookup
EMOTION_TO_BPM = {
    # Negative valence, low arousal
    "depressed":      (40, 60),
    "grief":          (40, 55),
    "solemn":         (40, 60),
    "sad":            (60, 76),
    "melancholic":    (60, 80),
    "lonely":         (55, 75),
    "nostalgic":      (65, 85),
    # Negative valence, high arousal
    "angry":          (130, 170),
    "aggressive":     (140, 180),
    "anxious":        (120, 160),
    "fearful":        (100, 140),
    "tense":          (100, 140),
    "dark":           (70, 110),
    # Positive valence, low arousal
    "peaceful":       (60, 80),
    "calm":           (60, 80),
    "serene":         (55, 75),
    "tender":         (60, 85),
    "romantic":       (70, 95),
    "dreamy":         (60, 90),
    # Positive valence, high arousal
    "happy":          (110, 140),
    "joyful":         (120, 150),
    "euphoric":       (130, 160),
    "excited":        (140, 170),
    "triumphant":     (120, 150),
    "energetic":      (130, 170),
    "playful":        (120, 150),
    # Neutral
    "neutral":        (90, 120),
    "contemplative":  (70, 95),
    "mysterious":     (70, 100),
    "epic":           (80, 130),
    "heroic":         (110, 140),
    "suspenseful":    (80, 120),
}


# =============================================================================
# 4. RHYTHM PATTERNS AND EMOTION
# =============================================================================
# Syncopation level: 0.0 = perfectly on-beat, 1.0 = heavily syncopated
# Regularity: 0.0 = irregular/unpredictable, 1.0 = perfectly regular
# Note density: notes per beat (average)
# Swing: 0.0 = straight, 1.0 = full swing (triplet feel)

RHYTHM_EMOTION_MAP = {
    "calm": {
        "syncopation": 0.0,
        "regularity": 0.9,
        "note_density": 0.5,       # sparse, long notes
        "swing": 0.0,
        "time_signatures": ["4/4", "3/4"],
        "description": "Steady, predictable, sparse",
    },
    "sad": {
        "syncopation": 0.1,
        "regularity": 0.8,
        "note_density": 0.6,
        "swing": 0.0,
        "time_signatures": ["4/4", "3/4", "6/8"],
        "description": "Slow, regular, with occasional rubato",
    },
    "happy": {
        "syncopation": 0.3,
        "regularity": 0.7,
        "note_density": 1.0,
        "swing": 0.1,
        "time_signatures": ["4/4"],
        "description": "Moderate syncopation, steady groove",
    },
    "energetic": {
        "syncopation": 0.5,
        "regularity": 0.7,
        "note_density": 1.5,
        "swing": 0.0,
        "time_signatures": ["4/4"],
        "description": "Driving beat with syncopated accents",
    },
    "groovy": {
        "syncopation": 0.6,
        "regularity": 0.6,
        "note_density": 1.2,
        "swing": 0.5,
        "time_signatures": ["4/4"],
        "description": "Sweet spot of syncopation for maximum groove/pleasure",
    },
    "anxious": {
        "syncopation": 0.7,
        "regularity": 0.4,
        "note_density": 1.8,
        "swing": 0.0,
        "time_signatures": ["7/8", "5/4", "4/4"],
        "description": "Irregular, unpredictable, dense",
    },
    "aggressive": {
        "syncopation": 0.4,
        "regularity": 0.8,
        "note_density": 2.0,
        "swing": 0.0,
        "time_signatures": ["4/4"],
        "description": "Driving, heavy, relentless on-beat attacks",
    },
    "mysterious": {
        "syncopation": 0.5,
        "regularity": 0.3,
        "note_density": 0.7,
        "swing": 0.0,
        "time_signatures": ["5/4", "7/8", "3/4"],
        "description": "Sparse, irregular, odd time signatures",
    },
    "epic": {
        "syncopation": 0.2,
        "regularity": 0.9,
        "note_density": 1.0,
        "swing": 0.0,
        "time_signatures": ["4/4", "6/8"],
        "description": "Strong, regular pulse, building patterns",
    },
    "jazzy": {
        "syncopation": 0.7,
        "regularity": 0.5,
        "note_density": 1.3,
        "swing": 0.8,
        "time_signatures": ["4/4", "3/4"],
        "description": "Heavy swing, complex syncopation",
    },
    "dreamy": {
        "syncopation": 0.2,
        "regularity": 0.4,
        "note_density": 0.4,
        "swing": 0.0,
        "time_signatures": ["6/8", "3/4", "4/4"],
        "description": "Sparse, fluid, arrhythmic tendencies",
    },
}

# Common time signature emotional associations
TIME_SIGNATURES = {
    "4/4": {
        "feel": "standard, march-like, stable",
        "emotions": ["neutral", "happy", "energetic", "aggressive"],
    },
    "3/4": {
        "feel": "waltz, flowing, elegant",
        "emotions": ["romantic", "dreamy", "nostalgic", "gentle"],
    },
    "6/8": {
        "feel": "compound duple, swaying, pastoral",
        "emotions": ["epic", "pastoral", "flowing", "romantic"],
    },
    "2/4": {
        "feel": "march, polka, driving",
        "emotions": ["energetic", "military", "playful"],
    },
    "5/4": {
        "feel": "asymmetric, unsettling, complex",
        "emotions": ["mysterious", "tense", "progressive", "intellectual"],
    },
    "7/8": {
        "feel": "asymmetric, driving, restless",
        "emotions": ["anxious", "mysterious", "exotic", "progressive"],
    },
    "12/8": {
        "feel": "slow blues shuffle, triplet feel",
        "emotions": ["bluesy", "soulful", "gospel", "epic"],
    },
}


# =============================================================================
# 5. CHORD PROGRESSIONS AND EMOTION
# =============================================================================
# Roman numeral notation: uppercase = major, lowercase = minor
# Numbers represent scale degrees

CHORD_PROGRESSIONS = {
    # --- HAPPY / UPLIFTING ---
    "pop_anthem": {
        "numerals": ["I", "V", "vi", "IV"],
        "emotions": ["happy", "uplifting", "anthemic", "triumphant"],
        "examples": ["'Let It Be', 'No Woman No Cry', 'With or Without You'"],
        "description": "The most common pop progression. Satisfying, reliable.",
    },
    "simple_happy": {
        "numerals": ["I", "IV", "V", "V"],
        "emotions": ["happy", "simple", "bright", "folk"],
        "examples": ["'Twist and Shout', 'La Bamba'"],
        "description": "Straightforward major progression, instantly cheerful.",
    },
    "classic_50s": {
        "numerals": ["I", "vi", "IV", "V"],
        "emotions": ["nostalgic", "sweet", "doo-wop", "innocent"],
        "examples": ["'Stand By Me', 'Every Breath You Take'"],
        "description": "The '50s progression'. Sweet and slightly bittersweet.",
    },
    "optimistic_climb": {
        "numerals": ["I", "V", "vi", "iii", "IV", "I", "IV", "V"],
        "emotions": ["building", "hopeful", "epic", "stately"],
        "examples": ["Pachelbel's Canon"],
        "description": "Extended progression with stepwise descent creating elegance.",
    },
    "gospel_joy": {
        "numerals": ["I", "ii7", "IV", "I"],
        "emotions": ["joyful", "spiritual", "warm", "giddy"],
        "examples": ["Gospel music, soul ballads"],
        "description": "Gospel cadence creating giddy excitement.",
    },

    # --- SAD / MELANCHOLIC ---
    "classic_sad": {
        "numerals": ["i", "iv", "v", "i"],
        "emotions": ["sad", "melancholic", "resigned", "somber"],
        "examples": ["Classical minor pieces"],
        "description": "Classic minor key sadness. All minor chords.",
    },
    "tragic_minor": {
        "numerals": ["i", "iv", "V", "i"],
        "emotions": ["sad", "dramatic", "passionate", "tragic"],
        "examples": ["'Hurt' (Nine Inch Nails/Cash)"],
        "description": "Minor with major V creates stronger pull and tension.",
    },
    "descending_sorrow": {
        "numerals": ["i", "VII", "VI", "V"],
        "emotions": ["sad", "descending", "dramatic", "cinematic"],
        "examples": ["'Hit the Road Jack', Andalusian cadence"],
        "description": "Descending bass line creates inevitable sorrow.",
    },
    "bittersweet_minor": {
        "numerals": ["i", "III", "VII", "iv"],
        "emotions": ["bittersweet", "yearning", "wistful", "emotional"],
        "examples": ["Ballads, indie rock"],
        "description": "Alternating major/minor chords for yearning effect.",
    },
    "loss_and_despair": {
        "numerals": ["i", "i", "iv", "VI"],
        "emotions": ["loss", "despair", "grief", "desolate"],
        "examples": ["Film score sad themes"],
        "description": "Lingering on the tonic minor before descending.",
    },

    # --- EPIC / DRAMATIC ---
    "epic_minor": {
        "numerals": ["i", "VI", "III", "VII"],
        "emotions": ["epic", "heroic", "cinematic", "powerful"],
        "examples": ["Film scores, video game music"],
        "description": "Sweeping progression with strong root movement.",
    },
    "epic_major": {
        "numerals": ["I", "iii", "IV", "V"],
        "emotions": ["majestic", "building", "grand", "triumphant"],
        "examples": ["Film score climaxes"],
        "description": "Major key with iii adds depth before IV-V resolution.",
    },
    "heroic_journey": {
        "numerals": ["I", "V", "vi", "IV", "I", "V", "iii", "IV"],
        "emotions": ["heroic", "journey", "adventure", "narrative"],
        "examples": ["Adventure film scores"],
        "description": "Extended pop progression with variation for journey feel.",
    },

    # --- DARK / TENSE ---
    "dark_brooding": {
        "numerals": ["i", "bII", "v", "i"],
        "emotions": ["dark", "brooding", "sinister", "foreboding"],
        "examples": ["Horror/thriller scores"],
        "description": "Phrygian influence with flat II for darkness.",
    },
    "chromatic_tension": {
        "numerals": ["i", "bVII", "bVI", "V"],
        "emotions": ["tense", "building", "dramatic", "suspenseful"],
        "examples": ["Film noir, thriller scenes"],
        "description": "Chromatic descent to V creates maximum tension.",
    },

    # --- JAZZY / SOPHISTICATED ---
    "jazz_ii_V_I": {
        "numerals": ["ii7", "V7", "Imaj7"],
        "emotions": ["sophisticated", "smooth", "jazzy", "cosmopolitan"],
        "examples": ["Standard jazz, lounge music"],
        "description": "The foundational jazz progression.",
    },
    "jazz_turnaround": {
        "numerals": ["Imaj7", "vi7", "ii7", "V7"],
        "emotions": ["jazzy", "smooth", "warm", "relaxed"],
        "examples": ["Jazz standards"],
        "description": "Circle of fifths movement with 7th chords.",
    },

    # --- BLUESY ---
    "twelve_bar_blues": {
        "numerals": ["I7", "I7", "I7", "I7",
                      "IV7", "IV7", "I7", "I7",
                      "V7", "IV7", "I7", "V7"],
        "emotions": ["bluesy", "raw", "soulful", "groovy"],
        "examples": ["Blues standards, early rock and roll"],
        "description": "The 12-bar blues. Foundation of blues, rock, and jazz.",
    },
}


# =============================================================================
# 6. KEY SIGNATURES AND EMOTION (Schubart, 1806)
# =============================================================================
# Historical emotional associations from Christian Friedrich Daniel Schubart's
# "Ideen zu einer Aesthetik der Tonkunst" (1806).
# Valence: -1.0 (extremely negative) to +1.0 (extremely positive)

KEY_EMOTIONS = {
    "C_major": {
        "emotions": ["pure", "innocent", "simple", "childlike"],
        "valence": 0.6,
        "description": "Completely pure. Innocence, simplicity, naivety, children's talk.",
    },
    "C_minor": {
        "emotions": ["love_declaration", "unhappy_love", "longing"],
        "valence": -0.3,
        "description": "Declaration of love and lament of unhappy love.",
    },
    "C#_minor": {
        "emotions": ["penitential", "devotion", "intimate_spirituality"],
        "valence": -0.5,
        "description": "Penitential lamentation, intimate conversation with God.",
    },
    "Db_major": {
        "emotions": ["grief", "rapture", "unusual"],
        "valence": -0.2,
        "description": "A leering key, degenerating into grief and rapture.",
    },
    "D_major": {
        "emotions": ["triumph", "victory", "war_cry", "rejoicing"],
        "valence": 0.9,
        "description": "The key of triumph, Hallelujahs, war-cries, victory-rejoicing.",
    },
    "D_minor": {
        "emotions": ["melancholy", "brooding", "worried", "spleen"],
        "valence": -0.5,
        "description": "Melancholy womanliness, spleen and humours brood.",
    },
    "D#_minor": {
        "emotions": ["anxiety", "deepest_distress", "despair", "depression"],
        "valence": -0.9,
        "description": "Feelings of anxiety of the soul's deepest distress, "
                       "of brooding despair, of blackest depression.",
    },
    "Eb_major": {
        "emotions": ["love", "devotion", "intimacy", "spiritual"],
        "valence": 0.5,
        "description": "The key of love, of devotion, of intimate conversation with God.",
    },
    "E_major": {
        "emotions": ["joy", "laughing", "delight", "noisy"],
        "valence": 0.8,
        "description": "Noisy shouts of joy, laughing pleasure.",
    },
    "E_minor": {
        "emotions": ["innocent_love", "hopeful_longing", "gentle_grief"],
        "valence": -0.1,
        "description": "Naive, declaration of innocent love with hopeful longing.",
    },
    "F_major": {
        "emotions": ["calm", "complaisance", "gentle"],
        "valence": 0.4,
        "description": "Complaisance and calm.",
    },
    "F_minor": {
        "emotions": ["deep_depression", "funereal", "misery", "death_longing"],
        "valence": -0.9,
        "description": "Deep depression, funereal lament, groans of misery, "
                       "longing for the grave.",
    },
    "F#_major": {
        "emotions": ["triumph_over_difficulty", "relief", "conquest"],
        "valence": 0.6,
        "description": "Triumph over difficulty, free sigh of relief when "
                       "hurdles are surmounted.",
    },
    "F#_minor": {
        "emotions": ["gloomy", "resentment", "discontent", "passionate"],
        "valence": -0.6,
        "description": "A gloomy key: it tugs at passion as a dog biting a dress.",
    },
    "G_major": {
        "emotions": ["rustic", "idyllic", "lyrical", "calm", "pastoral"],
        "valence": 0.7,
        "description": "Everything rustic, idyllic and lyrical, every calm and "
                       "satisfied passion, tender gratitude.",
    },
    "G_minor": {
        "emotions": ["discontent", "worry", "resentment", "unease"],
        "valence": -0.4,
        "description": "Discontent, uneasiness, worry about a failed scheme.",
    },
    "Ab_major": {
        "emotions": ["grave", "death", "judgment", "eternity"],
        "valence": -0.3,
        "description": "Key of the grave. Death, grave, putrefaction, judgment.",
    },
    "Ab_minor": {
        "emotions": ["struggle", "lament", "difficulty"],
        "valence": -0.7,
        "description": "Grumbler, heart squeezed until it suffocates.",
    },
    "A_major": {
        "emotions": ["innocent_love", "satisfaction", "cheerfulness", "trust"],
        "valence": 0.7,
        "description": "Declarations of innocent love, satisfaction with one's state, "
                       "youthful cheerfulness and trust in God.",
    },
    "A_minor": {
        "emotions": ["tender", "pious", "feminine", "gentle_lament"],
        "valence": -0.2,
        "description": "Pious womanliness and tenderness of character.",
    },
    "Bb_major": {
        "emotions": ["cheerful_love", "clear_conscience", "hopeful"],
        "valence": 0.5,
        "description": "Cheerful love, clear conscience, hope aspiration for "
                       "a better world.",
    },
    "Bb_minor": {
        "emotions": ["surly", "discontent", "preparation_for_death", "despair"],
        "valence": -0.8,
        "description": "A quaint creature, often dressed in the garment of night. "
                       "Somewhat surly.",
    },
    "B_major": {
        "emotions": ["anger", "rage", "jealousy", "fury", "despair"],
        "valence": -0.3,
        "description": "Strongly coloured, announcing wild passions: anger, rage, "
                       "jealousy, fury, despair.",
    },
    "B_minor": {
        "emotions": ["patience", "calm_acceptance", "submission", "gentle_complaint"],
        "valence": -0.1,
        "description": "Key of patience, of calm awaiting one's fate and "
                       "submission to divine dispensation.",
    },
}


# =============================================================================
# 7. DYNAMICS AND ARTICULATION
# =============================================================================
# MIDI velocity mapping for dynamics (0-127 range)

DYNAMICS = {
    "ppp": {"velocity": 16,  "label": "pianississimo", "emotion": "whisper, barely audible, intimate"},
    "pp":  {"velocity": 33,  "label": "pianissimo",    "emotion": "very soft, gentle, tender, delicate"},
    "p":   {"velocity": 49,  "label": "piano",         "emotion": "soft, calm, peaceful, intimate"},
    "mp":  {"velocity": 64,  "label": "mezzo-piano",   "emotion": "moderately soft, warm, conversational"},
    "mf":  {"velocity": 80,  "label": "mezzo-forte",   "emotion": "moderately loud, confident, present"},
    "f":   {"velocity": 96,  "label": "forte",         "emotion": "loud, powerful, assertive, bold"},
    "ff":  {"velocity": 112, "label": "fortissimo",    "emotion": "very loud, intense, dramatic, commanding"},
    "fff": {"velocity": 127, "label": "fortississimo", "emotion": "extremely loud, overwhelming, climactic"},
}

# Emotional arcs using dynamics patterns
# Each arc is a list of (position_fraction, dynamic_level) tuples
# position_fraction: 0.0 = start, 1.0 = end
EMOTIONAL_ARCS = {
    "crescendo_climax": {
        "description": "Building from soft to loud climax (like Ravel's Bolero)",
        "arc": [(0.0, "pp"), (0.3, "p"), (0.5, "mp"), (0.7, "f"), (0.9, "ff"), (1.0, "fff")],
        "emotions": ["building_excitement", "anticipation", "triumph"],
    },
    "decrescendo_fade": {
        "description": "Fading from loud to soft (dying away)",
        "arc": [(0.0, "ff"), (0.3, "f"), (0.5, "mf"), (0.7, "p"), (1.0, "pp")],
        "emotions": ["resolution", "peace", "fading", "acceptance"],
    },
    "swell": {
        "description": "Soft-loud-soft (single wave)",
        "arc": [(0.0, "p"), (0.3, "mf"), (0.5, "ff"), (0.7, "mf"), (1.0, "p")],
        "emotions": ["emotional_wave", "passion", "tenderness"],
    },
    "terraced": {
        "description": "Abrupt dynamic changes (Baroque style)",
        "arc": [(0.0, "f"), (0.25, "p"), (0.5, "f"), (0.75, "p"), (1.0, "f")],
        "emotions": ["contrast", "dialogue", "formal"],
    },
    "gradual_build": {
        "description": "Very slow crescendo over entire piece",
        "arc": [(0.0, "ppp"), (0.618, "mf"), (1.0, "fff")],  # golden ratio climax
        "emotions": ["epic_build", "journey", "transformation"],
    },
    "shock_and_awe": {
        "description": "Quiet with sudden loud bursts",
        "arc": [(0.0, "pp"), (0.3, "pp"), (0.31, "fff"), (0.35, "pp"),
                (0.7, "pp"), (0.71, "fff"), (0.75, "pp"), (1.0, "pp")],
        "emotions": ["surprise", "fear", "dramatic", "startling"],
    },
    "golden_ratio_climax": {
        "description": "Climax at the golden ratio point (~61.8%)",
        "arc": [(0.0, "p"), (0.3, "mp"), (0.5, "mf"), (0.618, "fff"),
                (0.75, "mf"), (0.9, "p"), (1.0, "pp")],
        "emotions": ["natural_arc", "satisfying", "classical_beauty"],
    },
}

# Articulation types and their emotional impact
ARTICULATIONS = {
    "legato": {
        "description": "Smooth, connected notes",
        "note_gap_fraction": 0.0,    # notes overlap or connect seamlessly
        "emotions": ["smooth", "flowing", "romantic", "lyrical", "dreamy"],
    },
    "staccato": {
        "description": "Short, detached notes",
        "note_gap_fraction": 0.5,    # notes are half their written duration
        "emotions": ["playful", "crisp", "energetic", "mechanical", "anxious"],
    },
    "marcato": {
        "description": "Strongly accented notes",
        "note_gap_fraction": 0.2,
        "velocity_boost": 20,        # add to base velocity
        "emotions": ["aggressive", "forceful", "dramatic", "bold"],
    },
    "tenuto": {
        "description": "Notes held for full value with slight emphasis",
        "note_gap_fraction": 0.05,
        "emotions": ["sustained", "heavy", "deliberate", "solemn"],
    },
    "portato": {
        "description": "Between legato and staccato",
        "note_gap_fraction": 0.3,
        "emotions": ["gentle", "thoughtful", "nuanced"],
    },
}


# =============================================================================
# 8. HARMONIC SERIES AND OVERTONES
# =============================================================================
# The harmonic series: f, 2f, 3f, 4f, 5f, 6f, 7f, 8f, ...
# where f = fundamental frequency

HARMONIC_SERIES = {
    1:  {"ratio": 1,  "interval": "fundamental",     "note_in_C": "C",  "cents": 0},
    2:  {"ratio": 2,  "interval": "octave",           "note_in_C": "C",  "cents": 1200},
    3:  {"ratio": 3,  "interval": "octave + fifth",   "note_in_C": "G",  "cents": 1902},
    4:  {"ratio": 4,  "interval": "2 octaves",        "note_in_C": "C",  "cents": 2400},
    5:  {"ratio": 5,  "interval": "2 oct + maj 3rd",  "note_in_C": "E",  "cents": 2786},
    6:  {"ratio": 6,  "interval": "2 oct + fifth",    "note_in_C": "G",  "cents": 3102},
    7:  {"ratio": 7,  "interval": "2 oct + min 7th",  "note_in_C": "Bb", "cents": 3369},
    8:  {"ratio": 8,  "interval": "3 octaves",        "note_in_C": "C",  "cents": 3600},
    9:  {"ratio": 9,  "interval": "3 oct + maj 2nd",  "note_in_C": "D",  "cents": 3804},
    10: {"ratio": 10, "interval": "3 oct + maj 3rd",  "note_in_C": "E",  "cents": 3986},
    11: {"ratio": 11, "interval": "3 oct + ~aug 4th", "note_in_C": "F#", "cents": 4151},
    12: {"ratio": 12, "interval": "3 oct + fifth",    "note_in_C": "G",  "cents": 4302},
    13: {"ratio": 13, "interval": "3 oct + ~min 6th", "note_in_C": "Ab", "cents": 4441},
    14: {"ratio": 14, "interval": "3 oct + min 7th",  "note_in_C": "Bb", "cents": 4569},
    15: {"ratio": 15, "interval": "3 oct + maj 7th",  "note_in_C": "B",  "cents": 4688},
    16: {"ratio": 16, "interval": "4 octaves",        "note_in_C": "C",  "cents": 4800},
}

# Timbre profiles: relative strengths of harmonics define timbre character
# Values are relative amplitude (0.0 to 1.0) for each harmonic
TIMBRE_PROFILES = {
    "warm": {
        "harmonics": {1: 1.0, 2: 0.7, 3: 0.4, 4: 0.2, 5: 0.1, 6: 0.05},
        "description": "Strong fundamental, gentle overtones (like a flute or sine-ish)",
        "emotions": ["warm", "gentle", "soothing", "intimate"],
    },
    "bright": {
        "harmonics": {1: 1.0, 2: 0.8, 3: 0.7, 4: 0.6, 5: 0.5, 6: 0.4, 7: 0.3, 8: 0.2},
        "description": "Rich overtone content (like a trumpet or bright piano)",
        "emotions": ["bright", "brilliant", "energetic", "assertive"],
    },
    "hollow": {
        "harmonics": {1: 1.0, 2: 0.1, 3: 0.8, 4: 0.05, 5: 0.5, 6: 0.02, 7: 0.3},
        "description": "Predominantly odd harmonics (like a clarinet)",
        "emotions": ["hollow", "woody", "mysterious", "ethereal"],
    },
    "nasal": {
        "harmonics": {1: 0.5, 2: 0.3, 3: 1.0, 4: 0.4, 5: 0.8, 6: 0.3, 7: 0.6},
        "description": "Strong mid-harmonics, weaker fundamental (like an oboe)",
        "emotions": ["plaintive", "melancholic", "expressive", "vocal"],
    },
    "rich": {
        "harmonics": {1: 1.0, 2: 0.9, 3: 0.8, 4: 0.7, 5: 0.6, 6: 0.5,
                      7: 0.4, 8: 0.35, 9: 0.3, 10: 0.25},
        "description": "Many strong harmonics (like a pipe organ or full strings)",
        "emotions": ["majestic", "full", "powerful", "epic"],
    },
    "dark": {
        "harmonics": {1: 1.0, 2: 0.9, 3: 0.3, 4: 0.1, 5: 0.05},
        "description": "Strong low harmonics, weak upper (like a bass or tuba)",
        "emotions": ["dark", "heavy", "somber", "ominous"],
    },
}


# =============================================================================
# 9. GOLDEN RATIO AND FIBONACCI IN MUSIC
# =============================================================================

FIBONACCI_SEQUENCE = [1, 1, 2, 3, 5, 8, 13, 21, 34, 55, 89, 144, 233, 377, 610]

GOLDEN_RATIO = 1.6180339887  # phi

# Musical structures based on Fibonacci numbers
FIBONACCI_IN_MUSIC = {
    "chromatic_scale_notes": 13,     # 13 notes per octave (inclusive)
    "diatonic_scale_notes": 8,       # 8 notes in a major/minor scale (inclusive)
    "pentatonic_scale_notes": 5,     # 5 notes in a pentatonic scale
    "black_keys_per_octave": 5,      # 5 black keys
    "white_keys_per_octave": 8,      # 8 white keys (inclusive of octave)
    "black_key_groups": [2, 3],      # black keys in groups of 2 and 3
    "chord_tones": [1, 3, 5],        # 1st, 3rd, 5th form triads (all Fibonacci)
}

# Fibonacci-based intervals (ratios of consecutive Fibonacci numbers)
FIBONACCI_INTERVALS = {
    "1:1": {"interval": "unison",      "ratio": 1.0},
    "1:2": {"interval": "octave",      "ratio": 2.0},
    "2:3": {"interval": "fifth",       "ratio": 1.5},
    "3:5": {"interval": "major_sixth", "ratio": 1.6667},
    "5:8": {"interval": "minor_sixth", "ratio": 1.6},
    "8:13": {"interval": "augmented_fifth_approx", "ratio": 1.625},
    # Note: 8/13 = 0.61538 ≈ 1/phi (0.61803)
}

# Structural proportions using the golden ratio
GOLDEN_RATIO_STRUCTURE = {
    "climax_position": 0.618,  # Climax at 61.8% through the piece
    "section_ratio": {
        "description": "If a piece has two sections, the ratio of the shorter "
                       "to the longer section should approximate phi.",
        "example_32_bars": {
            "section_a": 12,   # bars (approximately 32 * 0.382)
            "section_b": 20,   # bars (approximately 32 * 0.618)
            "ratio": 20 / 12,  # ≈ 1.667 ≈ phi
        },
        "example_sections": {
            "intro_pct": 0.05,
            "verse1_pct": 0.13,
            "chorus1_pct": 0.08,
            "verse2_pct": 0.13,
            "chorus2_pct": 0.08,
            "bridge_pct": 0.08,
            "climax_pct": 0.05,       # hits at ~0.618 of total
            "final_chorus_pct": 0.13,
            "outro_pct": 0.08,
        },
    },
    "mozart_sonata_form": {
        "description": "Mozart arranged piano sonatas so that development + "
                       "recapitulation / exposition ≈ phi (1.618).",
        "exposition_fraction": 0.382,
        "development_recap_fraction": 0.618,
    },
}


# =============================================================================
# 10. PYTHON MIDI LIBRARIES REFERENCE
# =============================================================================

PYTHON_MIDI_LIBRARIES = {
    "midiutil": {
        "package": "MIDIUtil",
        "install": "pip install MIDIUtil",
        "description": "Pure Python library for creating multi-track MIDI files. "
                       "Simple, lightweight, no dependencies.",
        "best_for": "Simple MIDI generation, quick prototyping",
        "example": '''
from midiutil import MIDIFile

# Create a 1-track MIDI file
midi = MIDIFile(1)
track, channel, time, tempo = 0, 0, 0, 120
midi.addTempo(track, time, tempo)

# Add notes: track, channel, pitch (MIDI 0-127), time (beats), duration (beats), velocity (0-127)
notes = [60, 62, 64, 65, 67, 69, 71, 72]  # C major scale
for i, pitch in enumerate(notes):
    midi.addNote(track, channel, pitch, time=i, duration=1, volume=100)

with open("output.mid", "wb") as f:
    midi.writeFile(f)
''',
    },
    "pretty_midi": {
        "package": "pretty-midi",
        "install": "pip install pretty-midi",
        "description": "Intuitive MIDI data handling with analysis, creation, "
                       "and manipulation. Built on numpy.",
        "best_for": "Complex MIDI manipulation, analysis, piano roll visualization",
        "example": '''
import pretty_midi

# Create a PrettyMIDI object
pm = pretty_midi.PrettyMIDI(initial_tempo=120)

# Create an instrument (0 = Acoustic Grand Piano)
piano = pretty_midi.Instrument(program=0)

# Add notes with start/end times in seconds
notes = [60, 64, 67, 72]  # C major chord arpeggio
for i, pitch in enumerate(notes):
    note = pretty_midi.Note(velocity=100, pitch=pitch, start=i*0.5, end=(i+1)*0.5)
    piano.notes.append(note)

pm.instruments.append(piano)
pm.write("output.mid")
''',
    },
    "music21": {
        "package": "music21",
        "install": "pip install music21",
        "description": "Comprehensive music theory and analysis toolkit from MIT. "
                       "Supports MusicXML, MIDI, ABC notation, analysis, and more.",
        "best_for": "Music theory analysis, academic research, complex composition",
        "example": '''
from music21 import stream, note, chord, tempo, midi

# Create a stream (like a musical score)
s = stream.Stream()
s.append(tempo.MetronomeMark(number=120))

# Add notes and chords
s.append(note.Note("C4", quarterLength=1))
s.append(note.Note("E4", quarterLength=1))
s.append(chord.Chord(["C4", "E4", "G4"], quarterLength=2))

# Write to MIDI
s.write("midi", fp="output.mid")
''',
    },
    "mido": {
        "package": "mido",
        "install": "pip install mido",
        "description": "Low-level MIDI library for working with MIDI messages "
                       "and ports. Good for real-time MIDI I/O.",
        "best_for": "Low-level MIDI control, real-time MIDI I/O, MIDI ports",
        "example": '''
import mido

mid = mido.MidiFile()
track = mido.MidiTrack()
mid.tracks.append(track)

track.append(mido.MetaMessage("set_tempo", tempo=mido.bpm2tempo(120)))

# Note on/off messages with delta time in ticks
track.append(mido.Message("note_on", note=60, velocity=100, time=0))
track.append(mido.Message("note_off", note=60, velocity=0, time=480))

mid.save("output.mid")
''',
    },
    "muspy": {
        "package": "muspy",
        "install": "pip install muspy",
        "description": "Toolkit for symbolic music generation. Provides data I/O "
                       "for MIDI, MusicXML, ABC and interfaces to music21, "
                       "pretty_midi, mido, and pypianoroll.",
        "best_for": "Machine learning pipelines, dataset handling, music generation research",
        "example": '''
import muspy

# Create a Music object
music = muspy.Music(resolution=24, tempos=[muspy.Tempo(time=0, qpm=120)])
track = muspy.Track(program=0, is_drum=False,
                    notes=[muspy.Note(time=0, pitch=60, duration=24, velocity=100)])
music.tracks.append(track)

muspy.write_midi("output.mid", music)
''',
    },
}


# =============================================================================
# MIDI NOTE REFERENCE
# =============================================================================
# MIDI note numbers for common pitches

MIDI_NOTES = {
    # Octave -1 (MIDI 0-11)
    "C-1": 0, "C#-1": 1, "D-1": 2, "D#-1": 3, "E-1": 4, "F-1": 5,
    "F#-1": 6, "G-1": 7, "G#-1": 8, "A-1": 9, "A#-1": 10, "B-1": 11,
    # Octave 0 (MIDI 12-23)
    "C0": 12, "C#0": 13, "D0": 14, "D#0": 15, "E0": 16, "F0": 17,
    "F#0": 18, "G0": 19, "G#0": 20, "A0": 21, "A#0": 22, "B0": 23,
    # Octave 1 (MIDI 24-35)
    "C1": 24, "C#1": 25, "D1": 26, "D#1": 27, "E1": 28, "F1": 29,
    "F#1": 30, "G1": 31, "G#1": 32, "A1": 33, "A#1": 34, "B1": 35,
    # Octave 2 (MIDI 36-47)
    "C2": 36, "C#2": 37, "D2": 38, "D#2": 39, "E2": 40, "F2": 41,
    "F#2": 42, "G2": 43, "G#2": 44, "A2": 45, "A#2": 46, "B2": 47,
    # Octave 3 (MIDI 48-59)
    "C3": 48, "C#3": 49, "D3": 50, "D#3": 51, "E3": 52, "F3": 53,
    "F#3": 54, "G3": 55, "G#3": 56, "A3": 57, "A#3": 58, "B3": 59,
    # Octave 4 - Middle C (MIDI 60-71)
    "C4": 60, "C#4": 61, "D4": 62, "D#4": 63, "E4": 64, "F4": 65,
    "F#4": 66, "G4": 67, "G#4": 68, "A4": 69, "A#4": 70, "B4": 71,
    # Octave 5 (MIDI 72-83)
    "C5": 72, "C#5": 73, "D5": 74, "D#5": 75, "E5": 76, "F5": 77,
    "F#5": 78, "G5": 79, "G#5": 80, "A5": 81, "A#5": 82, "B5": 83,
    # Octave 6 (MIDI 84-95)
    "C6": 84, "C#6": 85, "D6": 86, "D#6": 87, "E6": 88, "F6": 89,
    "F#6": 90, "G6": 91, "G#6": 92, "A6": 93, "A#6": 94, "B6": 95,
    # Octave 7 (MIDI 96-107)
    "C7": 96, "C#7": 97, "D7": 98, "D#7": 99, "E7": 100, "F7": 101,
    "F#7": 102, "G7": 103, "G#7": 104, "A7": 105, "A#7": 106, "B7": 107,
    # Octave 8 (MIDI 108-119)
    "C8": 108, "C#8": 109, "D8": 110, "D#8": 111, "E8": 112, "F8": 113,
    "F#8": 114, "G8": 115, "G#8": 116, "A8": 117, "A#8": 118, "B8": 119,
}

# A4 = 440 Hz (standard tuning)
A4_FREQUENCY = 440.0
A4_MIDI = 69


# =============================================================================
# HELPER FUNCTIONS
# =============================================================================

def midi_to_frequency(midi_note: int) -> float:
    """Convert a MIDI note number to frequency in Hz (equal temperament, A4=440)."""
    return A4_FREQUENCY * (2 ** ((midi_note - A4_MIDI) / 12))


def frequency_to_midi(freq: float) -> int:
    """Convert a frequency in Hz to the nearest MIDI note number."""
    import math
    return round(A4_MIDI + 12 * math.log2(freq / A4_FREQUENCY))


def get_scale_notes(root_midi: int, mode: str) -> list:
    """
    Get MIDI note numbers for a scale starting on root_midi.

    Args:
        root_midi: MIDI note number for the root (e.g., 60 for C4)
        mode: Mode name from MODES dict (e.g., 'ionian', 'dorian')

    Returns:
        List of MIDI note numbers for one octave of the scale.
    """
    if mode in MODES:
        intervals = MODES[mode]["intervals"]
    elif mode in ADDITIONAL_SCALES:
        intervals = ADDITIONAL_SCALES[mode]["intervals"]
    else:
        raise ValueError(f"Unknown mode: {mode}. Available: {list(MODES.keys()) + list(ADDITIONAL_SCALES.keys())}")
    return [root_midi + interval for interval in intervals]


def get_chord_midi(root_midi: int, chord_type: str) -> list:
    """
    Get MIDI note numbers for a chord.

    Args:
        root_midi: MIDI note number for the chord root
        chord_type: One of 'major', 'minor', 'dim', 'aug', 'maj7', 'min7',
                    'dom7', 'dim7', 'sus2', 'sus4'

    Returns:
        List of MIDI note numbers forming the chord.
    """
    chord_intervals = {
        "major":  [0, 4, 7],
        "minor":  [0, 3, 7],
        "dim":    [0, 3, 6],
        "aug":    [0, 4, 8],
        "maj7":   [0, 4, 7, 11],
        "min7":   [0, 3, 7, 10],
        "dom7":   [0, 4, 7, 10],
        "dim7":   [0, 3, 6, 9],
        "hdim7":  [0, 3, 6, 10],   # half-diminished 7th
        "sus2":   [0, 2, 7],
        "sus4":   [0, 5, 7],
        "add9":   [0, 4, 7, 14],
        "min9":   [0, 3, 7, 10, 14],
        "maj9":   [0, 4, 7, 11, 14],
        "power":  [0, 7],          # power chord (root + fifth)
    }
    if chord_type not in chord_intervals:
        raise ValueError(f"Unknown chord type: {chord_type}. Available: {list(chord_intervals.keys())}")
    return [root_midi + i for i in chord_intervals[chord_type]]


def numeral_to_semitones(numeral: str) -> tuple:
    """
    Convert a Roman numeral chord symbol to (semitone_offset, chord_type).

    Args:
        numeral: Roman numeral like 'I', 'iv', 'V7', 'bVI', 'ii7', 'Imaj7'

    Returns:
        Tuple of (semitone_offset_from_root, chord_type_string)
    """
    # Scale degree to semitone offset (in major scale context)
    degree_map = {
        "I": 0, "II": 2, "III": 4, "IV": 5, "V": 7, "VI": 9, "VII": 11,
    }

    original = numeral
    flat_offset = 0
    sharp_offset = 0

    # Handle accidentals
    if numeral.startswith("b"):
        flat_offset = -1
        numeral = numeral[1:]
    elif numeral.startswith("#"):
        sharp_offset = 1
        numeral = numeral[1:]

    # Determine chord quality from case
    upper = numeral.upper()

    # Extract the Roman numeral part and any suffix
    roman_part = ""
    suffix = ""
    for i, ch in enumerate(upper):
        if ch in "IV":
            roman_part += ch
        else:
            suffix = numeral[i:]
            break
    else:
        roman_part = upper
        suffix = ""

    if not roman_part:
        roman_part = upper

    # Remove roman part from suffix handling
    if roman_part in degree_map:
        semitones = degree_map[roman_part] + flat_offset + sharp_offset
    else:
        semitones = 0

    # Determine chord type
    is_upper = numeral[0].isupper() if numeral else True

    suffix_lower = suffix.lower()
    if "maj7" in suffix_lower:
        chord_type = "maj7"
    elif "7" in suffix:
        chord_type = "dom7" if is_upper else "min7"
    elif "dim" in suffix_lower:
        chord_type = "dim"
    elif "aug" in suffix_lower:
        chord_type = "aug"
    else:
        chord_type = "major" if is_upper else "minor"

    return (semitones % 12, chord_type)


def build_progression_midi(root_midi: int, numerals: list) -> list:
    """
    Build a chord progression as MIDI note lists.

    Args:
        root_midi: MIDI note of the key root (e.g., 60 for C)
        numerals: List of Roman numeral strings (e.g., ['I', 'V', 'vi', 'IV'])

    Returns:
        List of lists, each inner list containing MIDI notes for that chord.
    """
    chords = []
    for numeral in numerals:
        semitone_offset, chord_type = numeral_to_semitones(numeral)
        chord_root = root_midi + semitone_offset
        chord_notes = get_chord_midi(chord_root, chord_type)
        chords.append(chord_notes)
    return chords


def get_emotion_parameters(emotion: str) -> dict:
    """
    Get recommended musical parameters for a target emotion.

    Args:
        emotion: Target emotion string (e.g., 'happy', 'sad', 'epic')

    Returns:
        Dictionary with recommended tempo, mode, progression, dynamics, etc.
    """
    emotion_lower = emotion.lower()

    # Find matching tempo
    bpm_range = EMOTION_TO_BPM.get(emotion_lower, (90, 120))

    # Find matching modes
    matching_modes = []
    for mode_name, mode_data in MODES.items():
        if emotion_lower in [e.lower() for e in mode_data["emotions"]]:
            matching_modes.append(mode_name)

    # Find matching progressions
    matching_progressions = []
    for prog_name, prog_data in CHORD_PROGRESSIONS.items():
        if emotion_lower in [e.lower() for e in prog_data["emotions"]]:
            matching_progressions.append(prog_name)

    # Find matching rhythm
    matching_rhythm = RHYTHM_EMOTION_MAP.get(emotion_lower, None)

    # Find matching dynamic arc
    matching_arcs = []
    for arc_name, arc_data in EMOTIONAL_ARCS.items():
        if emotion_lower in [e.lower() for e in arc_data["emotions"]]:
            matching_arcs.append(arc_name)

    # Find matching keys
    matching_keys = []
    for key_name, key_data in KEY_EMOTIONS.items():
        if emotion_lower in [e.lower() for e in key_data["emotions"]]:
            matching_keys.append(key_name)

    return {
        "emotion": emotion,
        "bpm_range": bpm_range,
        "suggested_bpm": (bpm_range[0] + bpm_range[1]) // 2,
        "modes": matching_modes if matching_modes else ["ionian"],
        "progressions": matching_progressions if matching_progressions else ["pop_anthem"],
        "rhythm": matching_rhythm,
        "dynamic_arcs": matching_arcs,
        "keys": matching_keys,
    }


# =============================================================================
# COMPREHENSIVE EMOTION PRESETS
# =============================================================================
# Ready-to-use parameter sets for common target emotions.

EMOTION_PRESETS = {
    "happy": {
        "mode": "ionian",
        "tempo": 120,
        "progression": ["I", "V", "vi", "IV"],
        "key_root": 60,              # C4
        "velocity_base": 90,
        "articulation": "legato",
        "dynamics_arc": "swell",
        "rhythm_syncopation": 0.3,
        "rhythm_swing": 0.1,
        "register": "middle",        # C4-C6
    },
    "sad": {
        "mode": "aeolian",
        "tempo": 68,
        "progression": ["i", "iv", "V", "i"],
        "key_root": 57,              # A3
        "velocity_base": 60,
        "articulation": "legato",
        "dynamics_arc": "decrescendo_fade",
        "rhythm_syncopation": 0.1,
        "rhythm_swing": 0.0,
        "register": "low_middle",    # A3-A5
    },
    "epic": {
        "mode": "aeolian",
        "tempo": 110,
        "progression": ["i", "VI", "III", "VII"],
        "key_root": 55,              # G3
        "velocity_base": 100,
        "articulation": "marcato",
        "dynamics_arc": "gradual_build",
        "rhythm_syncopation": 0.2,
        "rhythm_swing": 0.0,
        "register": "full",          # G2-G6
    },
    "peaceful": {
        "mode": "lydian",
        "tempo": 70,
        "progression": ["I", "V", "vi", "IV"],
        "key_root": 65,              # F4
        "velocity_base": 50,
        "articulation": "legato",
        "dynamics_arc": "swell",
        "rhythm_syncopation": 0.0,
        "rhythm_swing": 0.0,
        "register": "middle_high",   # F4-F6
    },
    "angry": {
        "mode": "phrygian",
        "tempo": 150,
        "progression": ["i", "bII", "v", "i"],
        "key_root": 52,              # E3
        "velocity_base": 110,
        "articulation": "staccato",
        "dynamics_arc": "shock_and_awe",
        "rhythm_syncopation": 0.4,
        "rhythm_swing": 0.0,
        "register": "low",           # E2-E4
    },
    "mysterious": {
        "mode": "phrygian",
        "tempo": 85,
        "progression": ["i", "bII", "v", "i"],
        "key_root": 52,              # E3
        "velocity_base": 55,
        "articulation": "portato",
        "dynamics_arc": "swell",
        "rhythm_syncopation": 0.5,
        "rhythm_swing": 0.0,
        "register": "low_middle",    # E3-E5
    },
    "romantic": {
        "mode": "ionian",
        "tempo": 80,
        "progression": ["I", "vi", "IV", "V"],
        "key_root": 53,              # F3
        "velocity_base": 70,
        "articulation": "legato",
        "dynamics_arc": "golden_ratio_climax",
        "rhythm_syncopation": 0.1,
        "rhythm_swing": 0.0,
        "register": "middle",        # F3-F5
    },
    "triumphant": {
        "mode": "ionian",
        "tempo": 132,
        "progression": ["I", "V", "vi", "iii", "IV", "I", "IV", "V"],
        "key_root": 62,              # D4
        "velocity_base": 105,
        "articulation": "marcato",
        "dynamics_arc": "crescendo_climax",
        "rhythm_syncopation": 0.2,
        "rhythm_swing": 0.0,
        "register": "full",          # D3-D6
    },
    "dreamy": {
        "mode": "lydian",
        "tempo": 75,
        "progression": ["I", "V", "vi", "IV"],
        "key_root": 65,              # F4
        "velocity_base": 55,
        "articulation": "legato",
        "dynamics_arc": "swell",
        "rhythm_syncopation": 0.2,
        "rhythm_swing": 0.0,
        "register": "middle_high",   # F4-F6
    },
    "tense": {
        "mode": "locrian",
        "tempo": 110,
        "progression": ["i", "bVII", "bVI", "V"],
        "key_root": 59,              # B3
        "velocity_base": 75,
        "articulation": "staccato",
        "dynamics_arc": "shock_and_awe",
        "rhythm_syncopation": 0.7,
        "rhythm_swing": 0.0,
        "register": "low_middle",    # B2-B4
    },
    "nostalgic": {
        "mode": "mixolydian",
        "tempo": 95,
        "progression": ["I", "vi", "IV", "V"],
        "key_root": 67,              # G4
        "velocity_base": 70,
        "articulation": "legato",
        "dynamics_arc": "golden_ratio_climax",
        "rhythm_syncopation": 0.2,
        "rhythm_swing": 0.2,
        "register": "middle",        # G3-G5
    },
    "jazzy": {
        "mode": "dorian",
        "tempo": 115,
        "progression": ["ii7", "V7", "Imaj7"],
        "key_root": 60,              # C4
        "velocity_base": 80,
        "articulation": "portato",
        "dynamics_arc": "swell",
        "rhythm_syncopation": 0.7,
        "rhythm_swing": 0.8,
        "register": "middle",        # C3-C5
    },
    "dark": {
        "mode": "phrygian",
        "tempo": 90,
        "progression": ["i", "bII", "v", "i"],
        "key_root": 48,              # C3
        "velocity_base": 70,
        "articulation": "tenuto",
        "dynamics_arc": "terraced",
        "rhythm_syncopation": 0.3,
        "rhythm_swing": 0.0,
        "register": "low",           # C2-C4
    },
    "energetic": {
        "mode": "mixolydian",
        "tempo": 145,
        "progression": ["I", "IV", "V", "V"],
        "key_root": 64,              # E4
        "velocity_base": 100,
        "articulation": "staccato",
        "dynamics_arc": "crescendo_climax",
        "rhythm_syncopation": 0.5,
        "rhythm_swing": 0.0,
        "register": "middle_high",   # E4-E6
    },
}


# =============================================================================
# GENERAL MIDI INSTRUMENT NUMBERS (Program 0-127)
# =============================================================================
# Subset of commonly used instruments for emotion-targeted generation

GM_INSTRUMENTS = {
    # Piano family (0-7)
    "acoustic_grand_piano": 0,
    "bright_acoustic_piano": 1,
    "electric_grand_piano": 2,
    "honky_tonk_piano": 3,
    "electric_piano_1": 4,    # Rhodes
    "electric_piano_2": 5,    # Chorus
    "harpsichord": 6,
    "clavinet": 7,
    # Chromatic percussion (8-15)
    "celesta": 8,
    "glockenspiel": 9,
    "music_box": 10,
    "vibraphone": 11,
    "marimba": 12,
    "xylophone": 13,
    # Organ (16-23)
    "drawbar_organ": 16,
    "percussive_organ": 17,
    "rock_organ": 18,
    "church_organ": 19,
    # Guitar (24-31)
    "nylon_guitar": 24,
    "steel_guitar": 25,
    "jazz_guitar": 26,
    "clean_electric_guitar": 27,
    "muted_electric_guitar": 28,
    "overdriven_guitar": 29,
    "distortion_guitar": 30,
    # Bass (32-39)
    "acoustic_bass": 32,
    "electric_bass_finger": 33,
    "electric_bass_pick": 34,
    "fretless_bass": 35,
    "slap_bass_1": 36,
    "synth_bass_1": 38,
    # Strings (40-47)
    "violin": 40,
    "viola": 41,
    "cello": 42,
    "contrabass": 43,
    "tremolo_strings": 44,
    "pizzicato_strings": 45,
    "orchestral_harp": 46,
    "timpani": 47,
    # Ensemble (48-55)
    "string_ensemble_1": 48,
    "string_ensemble_2": 49,
    "synth_strings_1": 50,
    "choir_aahs": 52,
    "voice_oohs": 53,
    "orchestra_hit": 55,
    # Brass (56-63)
    "trumpet": 56,
    "trombone": 57,
    "tuba": 58,
    "muted_trumpet": 59,
    "french_horn": 60,
    "brass_section": 61,
    # Reed (64-71)
    "soprano_sax": 64,
    "alto_sax": 65,
    "tenor_sax": 66,
    "baritone_sax": 67,
    "oboe": 68,
    "english_horn": 69,
    "bassoon": 70,
    "clarinet": 71,
    # Pipe (72-79)
    "piccolo": 72,
    "flute": 73,
    "recorder": 74,
    "pan_flute": 75,
    # Synth lead (80-87)
    "square_lead": 80,
    "sawtooth_lead": 81,
    # Synth pad (88-95)
    "new_age_pad": 88,
    "warm_pad": 89,
    "polysynth_pad": 90,
    "choir_pad": 91,
    "space_voice_pad": 93,
}

# Instrument suggestions per emotion
EMOTION_INSTRUMENTS = {
    "happy":       [0, 25, 73, 11, 46],        # piano, steel guitar, flute, vibes, harp
    "sad":         [0, 42, 48, 68, 73],         # piano, cello, strings, oboe, flute
    "epic":        [48, 61, 47, 19, 55],        # strings, brass, timpani, organ, orch hit
    "peaceful":    [0, 46, 73, 88, 11],         # piano, harp, flute, new age pad, vibes
    "angry":       [30, 29, 38, 61, 47],        # distortion guitar, overdrive, synth bass, brass, timpani
    "mysterious":  [42, 91, 68, 8, 75],         # cello, choir pad, oboe, celesta, pan flute
    "romantic":    [0, 40, 42, 46, 73],         # piano, violin, cello, harp, flute
    "triumphant":  [56, 61, 48, 47, 19],        # trumpet, brass, strings, timpani, organ
    "dreamy":      [88, 89, 8, 46, 73],         # new age pad, warm pad, celesta, harp, flute
    "tense":       [48, 44, 42, 47, 93],        # strings, tremolo strings, cello, timpani, space pad
    "nostalgic":   [0, 10, 25, 46, 73],         # piano, music box, steel guitar, harp, flute
    "jazzy":       [0, 26, 66, 33, 11],         # piano, jazz guitar, tenor sax, bass, vibes
    "dark":        [42, 43, 58, 44, 19],        # cello, contrabass, tuba, tremolo strings, organ
    "energetic":   [29, 34, 56, 80, 81],        # overdrive guitar, bass pick, trumpet, square, saw
}


if __name__ == "__main__":
    # Quick demo: show parameters for a given emotion
    import sys
    emotion = sys.argv[1] if len(sys.argv) > 1 else "happy"
    params = get_emotion_parameters(emotion)

    print(f"\n=== Musical Parameters for '{emotion}' ===\n")
    print(f"  BPM Range: {params['bpm_range']}")
    print(f"  Suggested BPM: {params['suggested_bpm']}")
    print(f"  Suggested Modes: {params['modes']}")
    print(f"  Matching Progressions: {params['progressions']}")
    print(f"  Matching Keys: {params['keys']}")
    print(f"  Dynamic Arcs: {params['dynamic_arcs']}")

    if emotion.lower() in EMOTION_PRESETS:
        preset = EMOTION_PRESETS[emotion.lower()]
        print(f"\n--- Preset ---")
        for k, v in preset.items():
            print(f"  {k}: {v}")

    # Demo: build chord progression in C
    if params['progressions']:
        prog_name = params['progressions'][0]
        prog = CHORD_PROGRESSIONS[prog_name]
        midi_chords = build_progression_midi(60, prog["numerals"])
        print(f"\n--- Chord Progression: {prog_name} ---")
        print(f"  Numerals: {prog['numerals']}")
        print(f"  MIDI Chords: {midi_chords}")

    # Demo: show scale
    if params['modes']:
        mode = params['modes'][0]
        scale = get_scale_notes(60, mode)
        print(f"\n--- Scale: {mode} on C4 ---")
        print(f"  MIDI Notes: {scale}")
        print(f"  Frequencies: {[round(midi_to_frequency(n), 2) for n in scale]}")
