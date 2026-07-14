"""Language-based routing for TTS providers."""

from pathlib import Path

from tts_provider import BaseTTSProvider, TTSGenerationError


class UnsupportedLanguageError(Exception):
    """Raised when no provider is configured for a language."""


class TTSService:
    """Select a provider by language and delegate audio generation to it."""

    def __init__(
        self,
        providers: dict[str, BaseTTSProvider],
        language_provider_map: dict[str, str],
    ) -> None:
        self.providers = providers
        self.language_provider_map = language_provider_map

    def synthesize(self, text: str, lang: str, output_path: str | Path) -> Path:
        """Generate speech with the provider configured for ``lang``."""
        if not isinstance(lang, str) or not lang.strip():
            raise ValueError("Language cannot be empty.")

        language = lang.strip().lower()
        provider_key = self.language_provider_map.get(language)

        if provider_key is None:
            supported_languages = ", ".join(sorted(self.language_provider_map))
            raise UnsupportedLanguageError(
                f"Unsupported language: {lang}. Supported languages: {supported_languages}."
            )

        provider = self.providers.get(provider_key)
        if provider is None:
            raise TTSGenerationError(
                f"Provider '{provider_key}' is not registered for language '{language}'."
            )

        return provider.synthesize(text, language, output_path)
