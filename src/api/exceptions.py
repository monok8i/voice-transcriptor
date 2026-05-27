"""Exceptions for the API."""

from fastapi import HTTPException, status


class UnsupportedMediaTypeHTTPError(HTTPException):
    def __init__(self, file_type: str | None = None) -> None:
        super().__init__(
            status_code=status.HTTP_415_UNSUPPORTED_MEDIA_TYPE,
            detail=f"Unsupported media type: {file_type}."
            if file_type
            else "Unsupported media type.",
        )


class TranscriptionHTTPError(HTTPException):
    def __init__(
        self, detail: str = "An error occurred during transcription."
    ) -> None:
        super().__init__(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=detail,
        )
