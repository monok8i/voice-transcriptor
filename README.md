# Voice Transcriptor

FastAPI service for audio transcription using Faster-Whisper.

## What it does

- Accepts uploaded audio files
- Validates supported audio extensions
- Transcribes speech to text
- Exposes a healthcheck endpoint for basic service monitoring

## Run locally

```bash
uv run main.py
```

Or use the virtual environment directly:

```bash
.venv/bin/python main.py
```

## API

- `GET /api/v1/healthcheck/` - service healthcheck
- `POST /api/v1/voices/` - upload an audio file and get a transcript

## Notes

- Supported audio formats include: `.aac`, `.flac`, `.m4a`, `.mp3`, `.mp4`, `.ogg`, `.wav`, `.webm`
- The default model is `large-v3`
