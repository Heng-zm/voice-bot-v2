"""AI/Gemini/HuggingFace service facade."""

from __future__ import annotations

from typing import Any

from . import legacy_runtime as legacy


def detect_language(text: str) -> str:
    return legacy._detect_lang(text)


def ask_gemini_ocr(image_data: bytes, mime_type: str = "image/jpeg") -> str:
    return legacy.ask_gemini_ocr(image_data, mime_type)


def validate_dynamic_api_key(raw_key: str) -> bool:
    return legacy._validate_dynamic_ai_api_key(raw_key)


def build_gemini_contents(message: str, history: list, image_data: bytes | None, audio_data: bytes | None, image_mime: str, audio_mime: str) -> list[Any]:
    return legacy._build_gemini_contents(message, history, image_data, audio_data, image_mime, audio_mime)
