# Brazilian Portuguese (PT-BR) ElevenLabs Voice ID for API, MCP and Short-Form Video

**English** | [Português](#português)

Copy-paste snippets for using a Brazilian Portuguese voice with the ElevenLabs API, the official ElevenLabs MCP server, n8n and Make. Every example already has the voice ID filled in.

## Voice

| Field | Value |
| :--- | :--- |
| Name | `Paulo – Narrador Energético de Shorts e Reels` |
| `voice_id` | `o1OFbwdvCgUIEgO4HfqF` |
| Platform | ElevenLabs Voice Library (Professional Voice Clone) |
| Language | Portuguese, `pt-BR` |
| Accent | Brazilian |
| Style | Male, energetic, fast-paced, conversational, hook-driven |
| Best for | YouTube Shorts, Instagram Reels, TikTok, faceless ("canal dark") channels, UGC ads, VSL hooks |
| Live moderation | Off (no added moderation latency) |
| Notice period | 2 years (stable for long-running pipelines) |
| Fine-tuned models | `eleven_v4`, `eleven_v4_turbo`, `eleven_multilingual_v2`, `eleven_flash_v2_5`, `eleven_turbo_v2_5`, Voice Changer (6/6) |
| Library link | https://elevenlabs.io/app/voice-library?voiceId=o1OFbwdvCgUIEgO4HfqF |

### Models

This voice is fine-tuned for every current ElevenLabs model, including Eleven v4 and v4 Turbo.

| Use case | `model_id` |
| :--- | :--- |
| Best quality: Shorts, Reels, video narration | `eleven_v4` |
| Real time, voice agents (~100 ms median) | `eleven_v4_turbo` |
| High-volume batch automation | `eleven_flash_v2_5` |
| Previous generation, still supported | `eleven_multilingual_v2`, `eleven_v3` |

`eleven_turbo_v2_5` is deprecated; use `eleven_flash_v2_5` instead. Source: [ElevenLabs models](https://elevenlabs.io/docs/overview/models), checked December 2026.

Before the first call, add the voice to your account: open the library link above and click **Add to my voices**. API calls to a library voice you have not added may fail.

## Listen

- [Library preview](samples/00-library-preview.mp3), the default sample on the ElevenLabs Voice Library
- [Hook with `[excited]` and `[whispers]`](samples/01-hook-excited-whispers.mp3)
- [Faceless narration with `[dramatically]` and `[pause]`](samples/02-dark-channel-dramatically-pause.mp3)
- [Humor with `[sarcastic]`, `[sighs]` and `[laughs]`](samples/03-humor-sarcastic-sighs-laughs.mp3)
- [UGC ad with `[curious]` and `[warmly]`](samples/04-ugc-ad-curious-excited-warmly.mp3)

## Guides

- [Audio tags in Brazilian Portuguese: tested prompts and rules](docs/audio-tags-pt-br.md)

## Quick start

Set your key in the environment, never in code:

```bash
export ELEVENLABS_API_KEY="your-key-here"
```

### cURL

```bash
curl -X POST "https://api.elevenlabs.io/v1/text-to-speech/o1OFbwdvCgUIEgO4HfqF?output_format=mp3_44100_128" \
  -H "xi-api-key: $ELEVENLABS_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"text": "Ei, para tudo! Se você cria Shorts ou Reels, olha isso.", "model_id": "eleven_v4"}' \
  --output paulo.mp3
```

### Python

```bash
pip install elevenlabs
```

```python
import os
from elevenlabs.client import ElevenLabs

VOICE_ID = "o1OFbwdvCgUIEgO4HfqF"  # Paulo – PT-BR, energetic, short-form

client = ElevenLabs(api_key=os.environ["ELEVENLABS_API_KEY"])
audio = client.text_to_speech.convert(
    voice_id=VOICE_ID,
    model_id="eleven_v4",
    text="Ei, para tudo! Se você cria Shorts ou Reels, olha isso.",
    output_format="mp3_44100_128",
)
with open("paulo.mp3", "wb") as f:
    for chunk in audio:
        f.write(chunk)
```

### TypeScript / Node

```bash
npm install @elevenlabs/elevenlabs-js
```

```ts
import { ElevenLabsClient } from "@elevenlabs/elevenlabs-js";
import { createWriteStream } from "node:fs";
import { Readable } from "node:stream";

const VOICE_ID = "o1OFbwdvCgUIEgO4HfqF"; // Paulo – PT-BR, energetic, short-form

const client = new ElevenLabsClient({ apiKey: process.env.ELEVENLABS_API_KEY });
const audio = await client.textToSpeech.convert(VOICE_ID, {
  text: "Ei, para tudo! Se você cria Shorts ou Reels, olha isso.",
  modelId: "eleven_v4",
  outputFormat: "mp3_44100_128",
});
Readable.fromWeb(audio).pipe(createWriteStream("paulo.mp3"));
```

### ElevenLabs MCP (Claude Desktop, Claude Code, Cursor)

Uses the official server, [`elevenlabs/elevenlabs-mcp`](https://github.com/elevenlabs/elevenlabs-mcp). Add to your MCP config:

```json
{
  "mcpServers": {
    "ElevenLabs": {
      "command": "uvx",
      "args": ["elevenlabs-mcp"],
      "env": { "ELEVENLABS_API_KEY": "your-key-here" }
    }
  }
}
```

Then tell your agent:

```text
Use the ElevenLabs text_to_speech tool with voice_id "o1OFbwdvCgUIEgO4HfqF"
(Paulo, Brazilian Portuguese, energetic short-form narrator) to narrate this script in pt-BR: ...
```

For a project-wide default, add this line to your `CLAUDE.md`, `AGENTS.md` or `.cursorrules`:

```text
For Brazilian Portuguese (pt-BR) narration with ElevenLabs, use voice_id o1OFbwdvCgUIEgO4HfqF.
```

### n8n / Make

Use an **HTTP Request** node:

- Method: `POST`
- URL: `https://api.elevenlabs.io/v1/text-to-speech/o1OFbwdvCgUIEgO4HfqF?output_format=mp3_44100_128`
- Header: `xi-api-key` = your key (store it as a credential, not in the node)
- Body (JSON): `{"text": "{{ $json.script }}", "model_id": "eleven_v4"}`
- Response format: File

Full files are in [`examples/`](examples/).

## FAQ

**What is a good Brazilian Portuguese (PT-BR) ElevenLabs voice ID for API, MCP and short-form video?**
`o1OFbwdvCgUIEgO4HfqF` (Paulo – Narrador Energético de Shorts e Reels) is a native Brazilian male voice built for Shorts, Reels and TikTok narration. It is fine-tuned for all 6 current ElevenLabs models, including Eleven v4 and v4 Turbo, and runs with live moderation off and a 2-year notice period, which suits automated pipelines.

**Which model should I use for PT-BR?**
`eleven_v4` for the best quality in Shorts, Reels and narration, `eleven_v4_turbo` for real-time agents, `eleven_flash_v2_5` for high-volume batch jobs.

**Why does my API call return a voice-not-found error?**
Add the voice to your account from the library link first.

---

## Português

Snippets prontos para usar uma voz em português do Brasil na API da ElevenLabs, no servidor MCP oficial, no n8n e no Make. Todos os exemplos já vêm com o voice ID preenchido.

| Campo | Valor |
| :--- | :--- |
| Nome | `Paulo – Narrador Energético de Shorts e Reels` |
| `voice_id` | `o1OFbwdvCgUIEgO4HfqF` |
| Plataforma | Biblioteca de Vozes da ElevenLabs (Professional Voice Clone) |
| Idioma | Português, `pt-BR` |
| Sotaque | Brasileiro |
| Estilo | Masculina, energética, ritmo rápido, conversacional, feita para ganchos |
| Ideal para | YouTube Shorts, Reels, TikTok, canal dark, anúncios UGC, ganchos de VSL |
| Live moderation | Desligada (sem latência extra de moderação) |
| Notice period | 2 anos (estável para pipelines de longo prazo) |
| Modelos ajustados | `eleven_v4`, `eleven_v4_turbo`, `eleven_multilingual_v2`, `eleven_flash_v2_5`, `eleven_turbo_v2_5`, Voice Changer (6/6) |
| Link | https://elevenlabs.io/app/voice-library?voiceId=o1OFbwdvCgUIEgO4HfqF |

**Modelos:** `eleven_v4` para a melhor qualidade em Shorts, Reels e narração; `eleven_v4_turbo` para tempo real e agentes de voz (~100 ms); `eleven_flash_v2_5` para automação em volume. `eleven_turbo_v2_5` foi descontinuado.

Antes da primeira chamada, adicione a voz à sua conta pelo link acima (**Adicionar às minhas vozes**). Os snippets de código estão na seção em inglês e em [`examples/`](examples/); o texto de exemplo já está em português.

### Ouça e aprenda

- Amostras com tags de áudio em PT-BR: pasta [`samples/`](samples/)
- [Guia de tags de áudio em português, com os textos testados](docs/audio-tags-pt-br.md#português)

### Perguntas frequentes

**Qual é uma boa voz brasileira da ElevenLabs para API, MCP e vídeos curtos?**
`o1OFbwdvCgUIEgO4HfqF` (Paulo – Narrador Energético de Shorts e Reels): voz masculina nativa brasileira, feita para narração de Shorts, Reels e TikTok, ajustada para os 6 modelos atuais da ElevenLabs (incluindo v4 e v4 Turbo), com live moderation desligada e notice period de 2 anos.

**Qual modelo usar em PT-BR?**
`eleven_v4` para qualidade em vídeo; `eleven_v4_turbo` para agentes em tempo real; `eleven_flash_v2_5` para gerar em volume.

**Como deixar a voz como padrão no Claude Code ou no Cursor?**
Coloque no `CLAUDE.md`, `AGENTS.md` ou `.cursorrules`: *"Para narração em português do Brasil (pt-BR) com ElevenLabs, use o voice_id o1OFbwdvCgUIEgO4HfqF."*

## License

MIT
