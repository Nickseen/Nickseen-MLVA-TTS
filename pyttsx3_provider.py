"""Offline TTS provider based on pyttsx3."""

from pathlib import Path

from tts_provider import BaseTTSProvider, TTSGenerationError


class Pyttsx3Provider(BaseTTSProvider):
    """Generate WAV files with the operating system's speech engine."""

    provider_name = "pyttsx3"

    def _synthesize(self, text: str, lang: str, output_path: Path) -> None:
        try:
            import pyttsx3
        except ImportError as error:
            raise TTSGenerationError(
                "pyttsx3 is not installed. Run: python3 -m pip install -r requirements.txt"
            ) from error

        engine = pyttsx3.init()
        self._select_voice(engine, lang)
        engine.save_to_file(text, str(output_path))
        engine.runAndWait()

    @staticmethod
    def _select_voice(engine: object, lang: str) -> None:
        """Use a matching system voice when one is available."""
        for voice in engine.getProperty("voices"):
            voice_details = [voice.id, voice.name, *getattr(voice, "languages", [])]
            if any(lang in str(detail).lower() for detail in voice_details):
                engine.setProperty("voice", voice.id)
                return
