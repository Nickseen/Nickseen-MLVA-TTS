"""Run: python3 assistant.py --text "Hello" --lang en --output output.wav"""

# Note for Linux users: pyttsx3 requires eSpeak-ng (`sudo apt install -y espeak-ng`).

import argparse
from pathlib import Path
import sys

from config import LANGUAGE_PROVIDER_MAP
from mock_provider import MockTTSProvider
from pyttsx3_provider import Pyttsx3Provider
from tts_provider import TTSGenerationError
from tts_service import TTSService, UnsupportedLanguageError


def parse_arguments() -> argparse.Namespace:
    """Read command-line arguments."""
    parser = argparse.ArgumentParser(description="Generate speech from text.")
    parser.add_argument("--text", required=True, help="Text to convert to speech.")
    parser.add_argument("--lang", required=True, help="Target language code, for example en.")
    parser.add_argument(
        "--output",
        default=Path("output.wav"),
        type=Path,
        help="Output WAV path (default: output.wav).",
    )
    return parser.parse_args()


def build_tts_service() -> TTSService:
    """Create providers and pass them to the routing service."""
    providers = {
        "pyttsx3": Pyttsx3Provider(),
        "mock": MockTTSProvider(),
    }
    return TTSService(providers, LANGUAGE_PROVIDER_MAP)


def main() -> int:
    """Run the command-line application."""
    args = parse_arguments()
    service = build_tts_service()

    try:
        output_path = service.synthesize(args.text, args.lang, args.output)
    except UnsupportedLanguageError as error:
        print(f"Error: {error}", file=sys.stderr)
        return 2
    except ValueError as error:
        print(f"Error: {error}", file=sys.stderr)
        return 2
    except TTSGenerationError as error:
        print(f"Error: {error}", file=sys.stderr)
        return 1

    print(f"Audio saved to: {output_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
