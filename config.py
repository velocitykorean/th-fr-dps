import os, sys
from dotenv import load_dotenv

load_dotenv()

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
INPUT_DIR = os.path.join(BASE_DIR, "input")
OUTPUT_DIR = os.path.join(BASE_DIR, "output")
TEMP_DIR = os.path.join(BASE_DIR, "temp")
ASSETS_DIR = os.path.join(BASE_DIR, "assets")
IMAGES_DIR = os.path.join(ASSETS_DIR, "images")

for d in [INPUT_DIR, OUTPUT_DIR, TEMP_DIR, ASSETS_DIR, IMAGES_DIR]:
    os.makedirs(d, exist_ok=True)

# Channel Identity & Branding
CHANNEL_NAME = "THE FREUDIAN DEPTHS"
CHANNEL_HANDLE = "@TheFreudianDepths"
TAGLINE = "Sigmund Freud, The Unconscious Mind & Human Desire"
LOGO_PATH = os.path.join(ASSETS_DIR, "logo.png")
DEFAULT_IMAGE_PATH = os.path.join(IMAGES_DIR, "freud_portrait_01.jpg")

# Video Dimensions & Frame Rate
VIDEO_WIDTH = 1920
VIDEO_HEIGHT = 1080
VIDEO_FPS = 30

IS_SOLO = True

# Subtitle Position & Typography (Large, bold, single-line in open right zone)
SUBTITLE_CENTER_X = 1360
SUBTITLE_Y = 470
MAX_SUBTITLE_WIDTH = 880
SUBTITLE_FONT_SIZE = 48

# Audio Spectrum Visualizer (Directly below single-line subtitle with generous breathing gap)
VIS_CENTER_X = 1360
VIS_BASE_Y = 675
VIS_NUM_BARS = 28
VIS_BAR_WIDTH = 5
VIS_BAR_SPACING = 6
VIS_MIN_HEIGHT = 3
VIS_MAX_HEIGHT = 44
VIS_COLOR = (245, 197, 66, 240)  # Luminous Antique Gold

# Voiceover Engine & Model Selection
TTS_ENGINE = "kokoro"
KOKORO_VOICE = "bm_lewis"
KOKORO_LANG = "en-gb"
KOKORO_SPEED = 0.85            # Slowed-down aristocratic philosophical & clinical cadence

ELEVENLABS_API_KEY = os.environ.get("ELEVENLABS_API_KEY", "")
ELEVENLABS_VOICE_ID = "pNInz6obpgDQGcFmaJgB"

# Edge-TTS Fallback Settings
VOICE_HOST1 = "en-GB-RyanNeural"
VOICE_HOST2 = "en-GB-RyanNeural"
HOST1_NAME = "The Psychoanalyst"
HOST2_NAME = "The Psychoanalyst"
HOST1_SPEAKER = "male"
HOST2_SPEAKER = "male"
HOST1_PITCH = "+0Hz"
HOST2_PITCH = "+0Hz"
TTS_RATE = "+0%"
PAUSE_BETWEEN_TURNS = 0.45

# Subtitle Sentence Chunking
MAX_WORDS_PER_CHUNK = 14
MAX_CHARS_PER_LINE = 28

# AI Generation Settings
POLLINATIONS_API_KEY = os.environ.get("POLLINATIONS_API_KEY")
POLLINATIONS_ENDPOINT = "https://gen.pollinations.ai/v1/chat/completions"
POLLINATIONS_MODEL = "openai/gpt-5.4-nano"
NICHE_PROMPT = "Profound psychoanalytic exploration of Sigmund Freud's theories on the unconscious mind, dream interpretation, id, ego, and superego, defense mechanisms, human sexuality, repression, and the secret motives driving human civilization, narrated with clinical intellectual authority, dark psychological gravitas, and introspective depth."

# Typography Candidates
FONT_CANDIDATES = [
    r"C:\Windows\Fonts\arialbd.ttf",
    r"C:\Windows\Fonts\georgiab.ttf",
    r"C:\Windows\Fonts\segoeuib.ttf",
    r"C:\Windows\Fonts\timesbd.ttf",
    r"C:\Windows\Fonts\arial.ttf",
    "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
    "/usr/share/fonts/truetype/freefont/FreeSansBold.ttf",
]
FONT_PATH = next((p for p in FONT_CANDIDATES if os.path.exists(p)), "arial.ttf")
FALLBACK_FONT_PATH = FONT_PATH


# ---------------------------------------------------------------------------
# Publishing, branding & upload configuration
# ---------------------------------------------------------------------------
VIDEO_FILE_PREFIX = "freudian"
BRAND_NAME = "Sigmund Freud"
NARRATOR_PERSONA = (
    "Sigmund Freud's intellectual heir and the lead psychoanalyst for 'The Freudian Depths'. "
    "Deep, clinical, aristocratic psychoanalytic narration in the contemplative cadence of Freud: "
    "precise, unsentimental, and alive with the drama of the unconscious."
)
ABOUT_TEXT = (
    "The Freudian Depths is a documentary channel devoted to the hidden architecture of the human mind: "
    "the Id, the Ego and the Superego, dreams, repression, desire, guilt, and the psychoanalytic tradition "
    "that changed how we understand ourselves."
)
SIGNATURE_QUOTE = "The mind is like an iceberg, it floats with one-seventh of its bulk above water."
SIGNATURE_AUTHOR = "Sigmund Freud"
RECOMMENDED_RESOURCES = [
    "The Ego and the Id (1923)",
    "The Interpretation of Dreams (1899)",
    "Civilization and Its Discontents (1930)",
    "Beyond the Pleasure Principle (1920)",
    "The Psychopathology of Everyday Life (1901)",
    "Totem and Taboo (1913)",
]
HASHTAGS = "#Freud #Psychoanalysis #UnconsciousMind #Psychology"
YOUTUBE_TAGS = [
    "Sigmund Freud", "Freud", "Psychoanalysis", "Psychology", "Unconscious Mind",
    "Id Ego Superego", "Dream Interpretation", "Defense Mechanisms", "Repression",
    "Human Desire", "Psychoanalytic Theory", "Deep Psychology", "The Freudian Depths",
]
YOUTUBE_CHANNEL_ID = "UCFaKh33OLae6KP2I8bLmpxQ"
YOUTUBE_PLAYLIST_TITLE = "The Freudian Depths | Full Episodes"
YOUTUBE_CATEGORY_ID = "27"
YOUTUBE_UPLOAD_DAYS = list(range(7))  # YouTube receives every generated episode
ENABLE_KEN_BURNS = True
THUMBNAIL_CENTER_X = 1355


# Word-level subtitle alignment (Whisper forced alignment on the finished audio)
USE_WHISPER_ALIGNMENT = True
WHISPER_MODEL = "base.en"
