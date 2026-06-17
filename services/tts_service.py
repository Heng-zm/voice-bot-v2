"""TTS service facade.

New code should import from this module instead of reaching into the legacy
runtime directly.  Internally it delegates to the existing production-tested
functions while you migrate the implementation piece by piece.
"""

from __future__ import annotations

from . import legacy_runtime as legacy


async def generate_voice(text: str, gender: str = "female", speed: float = 1.0, output_path: str = "", tts_model: str = "auto") -> bytes:
    return await legacy.generate_voice(text, gender, speed, output_path, tts_model)


async def generate_voice_limited(text: str, gender: str = "female", speed: float = 1.0, output_path: str = "", tts_model: str = "auto") -> bytes:
    return await legacy.generate_voice_limited(text, gender, speed, output_path, tts_model)


async def resolve_tts_text(*args, **kwargs):
    return await legacy.resolve_tts_text(*args, **kwargs)


def provider_summary() -> str:
    return legacy._tts_provider_summary()


def reset_hf_tts_cooldown() -> None:
    legacy._reset_hf_tts_cooldown()
