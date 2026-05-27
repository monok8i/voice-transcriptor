"""Dependencies for API endpoints."""

from typing import TYPE_CHECKING, Annotated, cast

from fastapi import Depends, Request
from faster_whisper import WhisperModel  # type: ignore[import-not-found]

from src.services.voice import VoiceServiceTranscriptor

if TYPE_CHECKING:
    from src.core.config._global import Config as ProjectConfig


def get_config(request: Request):
    """Dependency function to provide access to the application configuration."""  # noqa: E501
    return cast("ProjectConfig", request.app.state.project_config)


def get_voice_transcription_model(request: Request):
    """Dependency function to provide the voice transcription model instance."""  # noqa: E501

    return cast(WhisperModel, request.app.state.transcription_model)


def get_voice_transcription_service(
    _: Request,
    model: Annotated[WhisperModel, Depends(get_voice_transcription_model)],
) -> VoiceServiceTranscriptor:
    """Dependency function to provide an instance of VoiceTranscriptionService."""  # noqa: E501

    return VoiceServiceTranscriptor(model=model)


VoiceServiceTranscriptorDependency = Annotated[
    VoiceServiceTranscriptor, Depends(get_voice_transcription_service)
]
