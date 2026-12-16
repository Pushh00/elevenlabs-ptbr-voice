// Generate PT-BR narration with the Paulo voice (o1OFbwdvCgUIEgO4HfqF).
// npm install @elevenlabs/elevenlabs-js
// ELEVENLABS_API_KEY=your-key-here node tts.mjs "Texto em português" paulo.mp3
import { ElevenLabsClient } from "@elevenlabs/elevenlabs-js";
import { createWriteStream } from "node:fs";
import { Readable } from "node:stream";

const VOICE_ID = "o1OFbwdvCgUIEgO4HfqF"; // Paulo – Narrador Energético de Shorts e Reels (pt-BR)
const text = process.argv[2] ?? "Ei, para tudo! Se você cria Shorts ou Reels, olha isso.";
const out = process.argv[3] ?? "paulo.mp3";

const client = new ElevenLabsClient({ apiKey: process.env.ELEVENLABS_API_KEY });
const audio = await client.textToSpeech.convert(VOICE_ID, {
  text,
  modelId: "eleven_flash_v2_5",
  outputFormat: "mp3_44100_128",
});
Readable.fromWeb(audio).pipe(createWriteStream(out)).on("finish", () => console.log(`Saved ${out}`));
