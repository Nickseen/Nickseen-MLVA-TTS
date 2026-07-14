"""Mock TTS provider used to demonstrate provider switching."""

from pathlib import Path
import wave

from tts_provider import BaseTTSProvider


class MockTTSProvider(BaseTTSProvider):
    """Create a short silent WAV file without calling an external service."""

    provider_name = "mock"

    def _synthesize(self, text: str, lang: str, output_path: Path) -> None:
        sample_rate = 22_050
        duration_seconds = 1
        silent_audio = b"\x00\x00" * sample_rate * duration_seconds

        with wave.open(str(output_path), "wb") as audio_file:
            audio_file.setnchannels(1)
            audio_file.setsampwidth(2)
            audio_file.setframerate(sample_rate)
            audio_file.writeframes(silent_audio)
