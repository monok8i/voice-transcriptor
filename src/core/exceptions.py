"""Custom exceptions for the voice transcription service."""


class TranscriptionError(Exception):
    """Base class for transcription errors."""

    def __init__(self, detail: str) -> None:
        super().__init__(detail)
        self.detail = detail


class UnsupportedMediaTypeError(TranscriptionError):
    """Exception raised when an unsupported media type is encountered."""

    def __init__(self, file_type: str | None = None) -> None:
        message = (
            f"Unsupported media type: {file_type}."
            if file_type
            else "Unsupported media type."
        )
        super().__init__(message)
