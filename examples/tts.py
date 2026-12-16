"""Generate PT-BR narration with ElevenLabs.

Usage:
    pip install elevenlabs
    export ELEVENLABS_API_KEY="your-key-here"
    export VOICE_ID="o1OFbwdvCgUIEgO4HfqF"   # optional, any voice works
    python tts.py "[excited] Ei, para tudo! Se você cria Shorts ou Reels, olha isso." paulo.mp3
"""
import os
import sys

from elevenlabs.client import ElevenLabs
from elevenlabs.core import ApiError

VOICE_ID = os.environ.get("VOICE_ID", "o1OFbwdvCgUIEgO4HfqF")
MODEL_ID = os.environ.get("MODEL_ID", "eleven_v4")


def main() -> None:
    text = sys.argv[1] if len(sys.argv) > 1 else "[excited] Ei, para tudo! Se você cria Shorts ou Reels, olha isso."
    out = sys.argv[2] if len(sys.argv) > 2 else "paulo.mp3"
    client = ElevenLabs(api_key=os.environ["ELEVENLABS_API_KEY"])
    try:
        audio = client.text_to_speech.convert(
            voice_id=VOICE_ID, model_id=MODEL_ID, text=text, output_format="mp3_44100_128"
        )
        with open(out, "wb") as f:
            for chunk in audio:
                f.write(chunk)
    except ApiError as e:
        # 401: bad key, 404: voice not added to your account, 429: rate limit
        sys.exit(f"ElevenLabs error {e.status_code}: {e.body}")
    print(f"Saved {out}")


if __name__ == "__main__":
    main()
