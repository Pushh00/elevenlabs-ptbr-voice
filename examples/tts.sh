#!/usr/bin/env bash
# Generate PT-BR narration with ElevenLabs.
# export ELEVENLABS_API_KEY="your-key-here"; [export VOICE_ID=...]; ./tts.sh "Texto em português" paulo.mp3
set -euo pipefail
VOICE_ID="${VOICE_ID:-o1OFbwdvCgUIEgO4HfqF}"
MODEL_ID="${MODEL_ID:-eleven_v4}"
TEXT="${1:-[excited] Ei, para tudo! Se você cria Shorts ou Reels, olha isso.}"
OUT="${2:-paulo.mp3}"
BODY=$(python3 -c 'import json,sys; print(json.dumps({"text": sys.argv[1], "model_id": sys.argv[2]}))' "$TEXT" "$MODEL_ID")
# -f makes curl exit non-zero on 401/404/429 instead of saving the error as audio
curl -sS -f -X POST "https://api.elevenlabs.io/v1/text-to-speech/${VOICE_ID}?output_format=mp3_44100_128" \
  -H "xi-api-key: $ELEVENLABS_API_KEY" -H "Content-Type: application/json" \
  -d "$BODY" --output "$OUT"
echo "Saved $OUT"
