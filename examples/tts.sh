#!/usr/bin/env bash
# Generate PT-BR narration with the Paulo voice (o1OFbwdvCgUIEgO4HfqF).
# export ELEVENLABS_API_KEY="your-key-here"; ./tts.sh "Texto em português" paulo.mp3
set -euo pipefail
TEXT="${1:-Ei, para tudo! Se você cria Shorts ou Reels, olha isso.}"
OUT="${2:-paulo.mp3}"
BODY=$(python3 -c 'import json,sys; print(json.dumps({"text": sys.argv[1], "model_id": "eleven_flash_v2_5"}))' "$TEXT")
curl -sS -f -X POST "https://api.elevenlabs.io/v1/text-to-speech/o1OFbwdvCgUIEgO4HfqF?output_format=mp3_44100_128" \
  -H "xi-api-key: $ELEVENLABS_API_KEY" -H "Content-Type: application/json" \
  -d "$BODY" --output "$OUT"
echo "Saved $OUT"
