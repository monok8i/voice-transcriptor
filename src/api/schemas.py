"""Schemas for API requests and responses."""

from fastapi import Form
from pydantic import BaseModel, Field


class VoiceUploadSchema(BaseModel):
    """Schema for voice upload requests."""

    language: str | None = Field(
        default=None, description="Language code (e.g., 'en' for English)"
    )
    vad_filter: bool = Field(
        default=False,
        description="Whether to apply Voice Activity Detection (VAD) filtering",
    )
    beam_size: int = Field(
        default=5,
        description="Beam size for the transcription model (higher values may improve accuracy but increase latency)",  # noqa: E501
    )

    @classmethod
    def as_form(
        cls,
        language: str | None = Form(
            default=None,
            description="Language code (e.g., 'en' for English)",
        ),
        vad_filter: bool = Form(
            default=False,
            description="Whether to apply Voice Activity Detection (VAD) filtering",
        ),
        beam_size: int = Form(
            default=5,
            description="Beam size for the transcription model (higher values may improve accuracy but increase latency)",  # noqa: E501
        ),
    ) -> "VoiceUploadSchema":
        return cls(
            language=language,
            vad_filter=vad_filter,
            beam_size=beam_size,
        )


class VoiceTranscriptResponseSchema(BaseModel):
    """Schema for voice transcript responses."""

    transcript: str = Field(
        ..., description="The transcribed text from the audio file"
    )
