"""Configuration for the local LLM Council."""
import os
from pathlib import Path
from dotenv import load_dotenv

ROOT_DIR = Path(__file__).resolve().parents[1]
load_dotenv(ROOT_DIR / ".env")

OPENROUTER_API_KEY = os.getenv("OPENROUTER_API_KEY", "").strip()
DEFAULT_MODELS = "openai/gpt-5.1,anthropic/claude-sonnet-4.5,google/gemini-3.1-pro-preview"
COUNCIL_MODELS = list(dict.fromkeys(
    model.strip() for model in os.getenv("COUNCIL_MODELS", DEFAULT_MODELS).split(",")
    if model.strip()
))
CHAIRMAN_MODEL = os.getenv("CHAIRMAN_MODEL", COUNCIL_MODELS[0] if COUNCIL_MODELS else "openai/gpt-5.1").strip()
if not 2 <= len(COUNCIL_MODELS) <= 8:
    raise ValueError("COUNCIL_MODELS must contain 2–8 distinct model IDs")
if CHAIRMAN_MODEL not in COUNCIL_MODELS:
    raise ValueError("CHAIRMAN_MODEL must be a member of COUNCIL_MODELS")

OPENROUTER_API_URL = "https://openrouter.ai/api/v1/chat/completions"
DATA_DIR = str(ROOT_DIR / "data" / "conversations")
MAX_OUTPUT_TOKENS = int(os.getenv("MAX_OUTPUT_TOKENS", "4096"))
if not 256 <= MAX_OUTPUT_TOKENS <= 16384:
    raise ValueError("MAX_OUTPUT_TOKENS must be between 256 and 16384")
