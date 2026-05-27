"""Voice transcription service implementation."""

from typing import TYPE_CHECKING, BinaryIO

if TYPE_CHECKING:
    from src.infra.trmodel.model import BaseTranscriptModel

from src.core.exceptions import (
    TranscriptionError,
    UnsupportedMediaTypeError,
)
from src.infra.trmodel.constants import SUPPORTED_AUDIO_EXTENSIONS
from src.infra.trmodel.types import TranscriptResult
from src.utils.file import extract_file_type


class VoiceServiceTranscriptor:
    def __init__(self, model: "BaseTranscriptModel"):
        self._model = model

    def validate_file_type(self, filename: str | None) -> None:  # noqa: D417
        """Validate the file type of the uploaded audio file.

        Args:
            file: Path to the audio file or a file-like object containing the audio data.

        Returns:
            The file type (extension) if valid.

        Raises:
            UnsupportedMediaTypeError: If the file type is not supported.
        """  # noqa: E501
        file_type = extract_file_type(filename)

        if file_type not in SUPPORTED_AUDIO_EXTENSIONS:
            raise UnsupportedMediaTypeError(file_type=file_type)

    def transcribe(
        self,
        file: str | BinaryIO,
        language: str | None = None,
        vad_filter: bool = False,
        beam_size: int = 5,
    ) -> TranscriptResult:
        """Transcribe the given audio content.

        Args:
            file: Path to the audio file or a file-like object containing the audio data.
            language: Optional language code to guide transcription (e.g., 'en' for English).
            vad_filter: Whether to apply Voice Activity Detection (VAD) filtering.
            beam_size: Beam size for the transcription model (higher values may improve accuracy but increase latency).

        Returns:
            The transcript of the audio content.
        """  # noqa: E501

        try:
            segments, _info = self._model.transcribe(
                audio=file,
                language=language,
                vad_filter=vad_filter,
                beam_size=beam_size,
            )

            text_parts: list[str] = []
            for segment in segments:
                segment_text = segment.text.strip()
                if segment_text:
                    text_parts.append(segment_text)

            text = "\n".join(text_parts).strip()

        except Exception as e:
            raise TranscriptionError(
                f"Error during transcription: {e!s}"
            ) from e

        return TranscriptResult(text=text)
