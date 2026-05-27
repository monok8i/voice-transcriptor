"""Voice transcripting endpoint."""

import logging
from typing import Annotated

from fastapi import APIRouter, Depends, status
from fastapi.datastructures import UploadFile
from fastapi.param_functions import File

from src.api.depends import VoiceServiceTranscriptorDependency
from src.api.exceptions import (
    TranscriptionHTTPError,
    UnsupportedMediaTypeHTTPError,
)
from src.api.schemas import VoiceTranscriptResponseSchema, VoiceUploadSchema
from src.core.exceptions import (
    TranscriptionError,
    UnsupportedMediaTypeError,
)

router = APIRouter(prefix="/voices", tags=["voices"])

logger = logging.getLogger(__name__)


@router.post(
    "/",
    response_model=VoiceTranscriptResponseSchema,
    status_code=status.HTTP_200_OK,
)
async def transcript_voice(
    service: VoiceServiceTranscriptorDependency,
    payload: Annotated[VoiceUploadSchema, Depends(VoiceUploadSchema.as_form)],
    file: UploadFile = File(  # noqa: B008
        ...,
        description="The audio file to be transcribed. Supported formats: MP3",
    ),
):
    """Transcribe an uploaded audio file and return the transcript.

    Args:
        service: Dependency-injected voice transcription service instance.
        payload: Voice upload parameters including language, VAD filter, and beam size.
        file: Uploaded audio file containing the voice recording.

    Returns:
        Transcript of the audio file.
    """  # noqa: E501

    try:
        service.validate_file_type(file.filename)
    except UnsupportedMediaTypeError as e:
        logger.error(f"Unsupported media type for file '{file.filename}': {e}")
        raise UnsupportedMediaTypeHTTPError from e

    try:
        result = service.transcribe(
            file=file.file,
            language=payload.language,
            vad_filter=payload.vad_filter,
            beam_size=payload.beam_size,
        )
    except TranscriptionError as e:
        logger.error(f"Transcription failed for file '{file.filename}': {e}")
        raise TranscriptionHTTPError(detail=e.detail) from e

    return VoiceTranscriptResponseSchema(transcript=result.text)
