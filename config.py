from __future__ import annotations

import os
from typing import Optional

from dotenv import load_dotenv


def get_google_ai_api_key() -> Optional[str]:
    """Load Google AI API key from environment; return None if missing."""
    load_dotenv(override=False)
    api_key = os.getenv("GOOGLE_AI_API_KEY", "").strip()
    return api_key or None
