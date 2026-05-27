"""Application lifespan hook for startup and shutdown orchestration."""

from collections.abc import AsyncGenerator
from contextlib import asynccontextmanager
from typing import TYPE_CHECKING, cast

if TYPE_CHECKING:
    from fastapi import FastAPI

    from src.core.config._global import Config as ProjectConfig

from src.infra.trmodel.model import load_whisper_model


@asynccontextmanager
async def lifespan(app: "FastAPI") -> AsyncGenerator[None]:
    """Wrap application startup and shutdown phases.

    Args:
        app: FastAPI application instance.

    Yields:
        Nothing. The context manager exists so startup and shutdown hooks can
        be added in a single place when needed.
    """

    project_config = cast("ProjectConfig", app.state.project_config)

    app.state.transcription_model = load_whisper_model(
        project_config.trmodel.MODEL_NAME
    )

    yield
