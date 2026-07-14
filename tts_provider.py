"""Common contract for all text-to-speech providers."""

from __future__ import annotations

from abc import ABC, abstractmethod
import os
from pathlib import Path
class TTSGenerationError(Exception):
    """Raised when a provider cannot create the requested audio file."""


class BaseTTSProvider(ABC):
    """Base class that defines the common synthesis workflow."""

    provider_name: str

    def synthesize(self, text: str, lang: str, output_path: str | Path) -> Path:
        """Convert text to a WAV file and return its path."""
        if not isinstance(text, str) or not text.strip():
            raise ValueError("Text cannot be empty.")
        if not isinstance(lang, str) or not lang.strip():
            raise ValueError("Language cannot be empty.")

        destination = Path(output_path)
        if destination.suffix.lower() != ".wav":
            raise ValueError("Output file must have the .wav extension.")

        destination.parent.mkdir(parents=True, exist_ok=True)
        if not os.access(destination.parent, os.W_OK):
            raise TTSGenerationError(
                f"Cannot write to output directory: {destination.parent}"
            )

        try:
            self._synthesize(text.strip(), lang.strip().lower(), destination)
        except TTSGenerationError:
            raise
        except Exception as error:
            raise TTSGenerationError(
                f"{self.provider_name} could not generate audio: {error}"
            ) from error

        if not destination.is_file() or destination.stat().st_size == 0:
            raise TTSGenerationError(
                f"{self.provider_name} did not create a non-empty WAV file: {destination}"
            )

        return destination

    @abstractmethod
    def _synthesize(self, text: str, lang: str, output_path: Path) -> None:
        """Perform provider-specific audio generation."""
