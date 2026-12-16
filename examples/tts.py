"""Generate PT-BR narration with the Paulo voice (o1OFbwdvCgUIEgO4HfqF).

Usage:
    pip install elevenlabs
    export ELEVENLABS_API_KEY="your-key-here"
    python tts.py "Ei, para tudo! Se você cria Shorts ou Reels, olha isso." paulo.mp3
"""
import os
import sys

from elevenlabs.client import ElevenLabs

VOICE_ID = "o1OFbwdvCgUIEgO4HfqF"  # Paulo – Narrador Energético de Shorts e Reels (pt-BR)
MODEL_ID = "eleven_flash_v2_5"


def main() -> None:
    text = sys.argv[1] if len(sys.argv) > 1 else "Ei, para tudo! Se você cria Shorts ou Reels, olha isso."
    out = sys.argv[2] if len(sys.argv) > 2 else "paulo.mp3"
    client = ElevenLabs(api_key=os.environ["ELEVENLABS_API_KEY"])
    audio = client.text_to_speech.convert(
        voice_id=VOICE_ID, model_id=MODEL_ID, text=text, output_format="mp3_44100_128"
    )
    with open(out, "wb") as f:
        for chunk in audio:
            f.write(chunk)
    print(f"Saved {out}")


if __name__ == "__main__":
    main()
