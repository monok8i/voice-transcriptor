"""Transcription model configuration settings."""

from src.core.config.env import BaseEnvConfig


class Config(BaseEnvConfig):
    """Configuration settings for the transcription model.

    Attributes:
        MODEL_NAME: Friendly Whisper model name or full Hugging Face repository ID.
    """  # noqa: E501

    MODEL_NAME: str = "large-v3"
