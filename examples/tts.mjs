// Generate PT-BR narration with ElevenLabs. Node 18+.
// npm install @elevenlabs/elevenlabs-js
// ELEVENLABS_API_KEY=your-key-here [VOICE_ID=...] node tts.mjs "Texto em português" paulo.mp3
import { ElevenLabsClient } from "@elevenlabs/elevenlabs-js";
import { createWriteStream } from "node:fs";
import { Readable } from "node:stream";
import { pipeline } from "node:stream/promises";

const VOICE_ID = process.env.VOICE_ID ?? "o1OFbwdvCgUIEgO4HfqF";
const MODEL_ID = process.env.MODEL_ID ?? "eleven_v4";
const text = process.argv[2] ?? "[excited] Ei, para tudo! Se você cria Shorts ou Reels, olha isso.";
const out = process.argv[3] ?? "paulo.mp3";

const client = new ElevenLabsClient({ apiKey: process.env.ELEVENLABS_API_KEY });
try {
  const audio = await client.textToSpeech.convert(VOICE_ID, { text, modelId: MODEL_ID, outputFormat: "mp3_44100_128" });
  await pipeline(Readable.fromWeb(audio), createWriteStream(out));
  console.log(`Saved ${out}`);
} catch (err) {
  // 401: bad key, 404: voice not added to your account, 429: rate limit
  console.error(`ElevenLabs error ${err.statusCode ?? ""}: ${err.message}`);
  process.exit(1);
}
