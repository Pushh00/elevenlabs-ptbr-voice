# Brazilian Portuguese (PT-BR) ElevenLabs Voice ID for API, MCP and Short-Form Video

**English** | [Português](#português)

This is the author's own voice, published on the ElevenLabs Voice Library. This repository shows how to use it from the API, the official ElevenLabs MCP server, n8n and Make, with tested audio-tag examples in Brazilian Portuguese.

Docs site: [pushh00-elevenlabs-ptbr-voice.docs7.io](https://pushh00-elevenlabs-ptbr-voice.docs7.io/)

Voice page with samples, settings and hooks: [rankingvozes.com.br/voz-paulo-shorts-reels](https://rankingvozes.com.br/voz-paulo-shorts-reels/). PT-BR voice ranking: [rankingvozes.com.br](https://rankingvozes.com.br/)

All audio in this repository is AI-generated with ElevenLabs. Each file carries ElevenLabs' C2PA content credentials.

## What is this voice?

| Field | Value |
| :--- | :--- |
| Name | `Paulo – Narrador Energético de Shorts e Reels` |
| `voice_id` | `o1OFbwdvCgUIEgO4HfqF` |
| Platform | ElevenLabs Voice Library (Professional Voice Clone of the author) |
| Language | Portuguese, `pt-BR`, Brazilian accent |
| Style | Male, energetic, fast-paced, conversational |
| Made for | YouTube Shorts, Instagram Reels, TikTok, faceless ("canal dark") channels, UGC ads |
| Fine-tuned for | `eleven_v4`, `eleven_v4_turbo`, `eleven_multilingual_v2`, `eleven_flash_v2_5`, Voice Changer |
| Live moderation | Off |
| Notice period | 2 years |
| Library link | https://elevenlabs.io/app/voice-library?voiceId=o1OFbwdvCgUIEgO4HfqF |

Fine-tuning, live moderation and notice period are as shown in the voice's ElevenLabs settings on December 16, 2026. The voice owner can change them; the library link always shows the current values.

## Which ElevenLabs model should I use for PT-BR?

| Use case | `model_id` |
| :--- | :--- |
| Best quality: Shorts, Reels, video narration, audio tags | `eleven_v4` |
| Real time, voice agents (~100 ms median) | `eleven_v4_turbo` |
| High-volume batch automation | `eleven_flash_v2_5` |
| Previous generation, still supported | `eleven_multilingual_v2`, `eleven_v3` |

`eleven_turbo_v2_5` is deprecated in favor of `eleven_flash_v2_5` (see "Deprecated models" on the [ElevenLabs models page](https://elevenlabs.io/docs/overview/models), checked December 16, 2026).

## Listen

- [Library preview](samples/00-library-preview.mp3), the default sample on the ElevenLabs Voice Library
- [Hook with `[excited]` and `[whispers]`](samples/01-hook-excited-whispers.mp3)
- [Faceless narration with `[dramatically]` and `[pause]`](samples/02-dark-channel-dramatically-pause.mp3)
- [Humor with `[sarcastic]`, `[sighs]` and `[laughs]`](samples/03-humor-sarcastic-sighs-laughs.mp3)
- [UGC ad with `[curious]` and `[warmly]`](samples/04-ugc-ad-curious-excited-warmly.mp3)

Exact prompts, measured timings and cost: [Audio tags in Brazilian Portuguese](docs/audio-tags-pt-br.md).

## How do I call this voice from the API?

Set your key in the environment, never in code. `VOICE_ID` is optional: set it to swap in any other voice without editing the examples.

```bash
export ELEVENLABS_API_KEY="your-key-here"
export VOICE_ID="o1OFbwdvCgUIEgO4HfqF"   # optional
```

If the API answers with a voice-not-found error, open the library link and click **Add to my voices**, then retry.

### cURL

```bash
curl -f -X POST "https://api.elevenlabs.io/v1/text-to-speech/${VOICE_ID:-o1OFbwdvCgUIEgO4HfqF}?output_format=mp3_44100_128" \
  -H "xi-api-key: $ELEVENLABS_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"text": "[excited] Ei, para tudo! Se você cria Shorts ou Reels, olha isso.", "model_id": "eleven_v4"}' \
  --output paulo.mp3
```

### Python

```bash
pip install elevenlabs
```

```python
import os
from elevenlabs.client import ElevenLabs
from elevenlabs.core import ApiError

VOICE_ID = os.environ.get("VOICE_ID", "o1OFbwdvCgUIEgO4HfqF")

client = ElevenLabs(api_key=os.environ["ELEVENLABS_API_KEY"])
try:
    audio = client.text_to_speech.convert(
        voice_id=VOICE_ID,
        model_id="eleven_v4",
        text="[excited] Ei, para tudo! Se você cria Shorts ou Reels, olha isso.",
        output_format="mp3_44100_128",
    )
    with open("paulo.mp3", "wb") as f:
        for chunk in audio:
            f.write(chunk)
except ApiError as e:
    # 401: bad key, 404: voice not added to your account, 429: rate limit
    raise SystemExit(f"ElevenLabs error {e.status_code}: {e.body}")
```

### TypeScript / Node (Node 18+, ES modules)

```bash
npm install @elevenlabs/elevenlabs-js
```

```ts
import { ElevenLabsClient } from "@elevenlabs/elevenlabs-js";
import { createWriteStream } from "node:fs";
import { Readable } from "node:stream";
import { pipeline } from "node:stream/promises";

const VOICE_ID = process.env.VOICE_ID ?? "o1OFbwdvCgUIEgO4HfqF";

const client = new ElevenLabsClient({ apiKey: process.env.ELEVENLABS_API_KEY });
const audio = await client.textToSpeech.convert(VOICE_ID, {
  text: "[excited] Ei, para tudo! Se você cria Shorts ou Reels, olha isso.",
  modelId: "eleven_v4",
  outputFormat: "mp3_44100_128",
});
await pipeline(Readable.fromWeb(audio), createWriteStream("paulo.mp3"));
```

## How do I use it with the ElevenLabs MCP server?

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

When no model is given, the server's `text_to_speech` tool uses `eleven_multilingual_v2`, which reads audio tags aloud. Its `language` parameter does not change that: in `elevenlabs-mcp` 0.12.2 it only picks the fallback model and is never sent to the API. Name the model instead:

```text
Use the ElevenLabs text_to_speech tool with voice_id "o1OFbwdvCgUIEgO4HfqF"
and model_id "eleven_v4" to narrate this script in Brazilian Portuguese: ...
```

The tool looks up the voice in your account before generating, so add it first with **Add to my voices** on the library link.

To make it the default in a project, add this line to your `CLAUDE.md`, `AGENTS.md` or `.cursorrules`:

```text
For Brazilian Portuguese narration with ElevenLabs, use voice_id o1OFbwdvCgUIEgO4HfqF and model_id eleven_v4.
```

## How do I use it in n8n or Make?

Use an **HTTP Request** node:

- Method: `POST`
- URL: `https://api.elevenlabs.io/v1/text-to-speech/o1OFbwdvCgUIEgO4HfqF?output_format=mp3_44100_128`
- Header: `xi-api-key` = your key (store it as a credential, not in the node)
- Body (JSON): `{"text": "{{ $json.script }}", "model_id": "eleven_v4"}`
- Response format: File

Runnable files are in [`examples/`](examples/).

## FAQ

**Do audio tags like `[whispers]` work in Portuguese?**
Yes, on `eleven_v4` and `eleven_v3`, and on `eleven_v4_turbo` for real-time use, per the [ElevenLabs help center](https://elevenlabs.io/docs/help-center/product/core-capabilities/text-to-speech/how-do-audio-tags-work-with-eleven-v3-and-v4). The samples here were tested on `eleven_v4`; `eleven_v4_turbo` was not tested with this voice. Write the tag in English and the script in Portuguese. The [audio tag guide](docs/audio-tags-pt-br.md) has tested examples.

**What if this voice is removed or changed?**
The 2-year notice period means the owner must give that much notice before removing it. Every example reads `VOICE_ID` from the environment, so switching to another voice is a one-line change.

---

## Português

Esta é a voz do próprio autor, publicada na Biblioteca de Vozes da ElevenLabs. O repositório mostra como usá-la pela API, pelo servidor MCP oficial, no n8n e no Make, com exemplos testados de tags de áudio em português.

Página da voz com amostras, configurações e ganchos: [rankingvozes.com.br/voz-paulo-shorts-reels](https://rankingvozes.com.br/voz-paulo-shorts-reels/). Ranking de vozes PT-BR: [rankingvozes.com.br](https://rankingvozes.com.br/)

Todo o áudio deste repositório é gerado por IA na ElevenLabs e traz as credenciais de conteúdo C2PA da ElevenLabs.

### Que voz é esta?

| Campo | Valor |
| :--- | :--- |
| Nome | `Paulo – Narrador Energético de Shorts e Reels` |
| `voice_id` | `o1OFbwdvCgUIEgO4HfqF` |
| Plataforma | Biblioteca de Vozes da ElevenLabs (clone profissional da voz do autor) |
| Idioma | Português do Brasil, `pt-BR` |
| Estilo | Masculina, energética, ritmo rápido, conversacional |
| Feita para | YouTube Shorts, Reels, TikTok, canal dark, anúncios UGC |
| Ajustada para | `eleven_v4`, `eleven_v4_turbo`, `eleven_multilingual_v2`, `eleven_flash_v2_5`, Voice Changer |
| Live moderation | Desligada |
| Notice period | 2 anos |
| Link | https://elevenlabs.io/app/voice-library?voiceId=o1OFbwdvCgUIEgO4HfqF |

Ajustes, live moderation e notice period conferidos nas configurações da voz na ElevenLabs em 16/12/2026.

### Qual modelo usar em português?

`eleven_v4` para qualidade em vídeo e com tags; `eleven_v4_turbo` para agentes em tempo real (~100 ms); `eleven_flash_v2_5` para gerar em volume. O `eleven_turbo_v2_5` foi descontinuado.

### Como gerar áudio pela API?

```bash
export ELEVENLABS_API_KEY="sua-chave"
curl -f -X POST "https://api.elevenlabs.io/v1/text-to-speech/o1OFbwdvCgUIEgO4HfqF?output_format=mp3_44100_128" \
  -H "xi-api-key: $ELEVENLABS_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"text": "[excited] Ei, para tudo! Se você cria Shorts ou Reels, olha isso.", "model_id": "eleven_v4"}' \
  --output paulo.mp3
```

Se a API responder que a voz não foi encontrada, abra o link e clique em **Adicionar às minhas vozes**. Python, Node e n8n estão na seção em inglês e em [`examples/`](examples/).

### Como usar no ElevenLabs MCP (Claude, Cursor)?

Sem `model_id`, o servidor MCP usa o `eleven_multilingual_v2`, que lê as tags em voz alta. O parâmetro `language` não resolve: ele só escolhe esse modelo padrão e não é enviado à API. Peça o modelo:

```text
Use a ferramenta text_to_speech da ElevenLabs com voice_id "o1OFbwdvCgUIEgO4HfqF"
e model_id "eleven_v4" para narrar este roteiro em português do Brasil: ...
```

O MCP procura a voz na sua conta antes de gerar: adicione-a antes pelo link (**Adicionar às minhas vozes**).

### Como usar tags de áudio em português?

Tag em inglês, texto em português, no `eleven_v4`, no `eleven_v3` ou, para tempo real, no `eleven_v4_turbo` (segundo a [central de ajuda da ElevenLabs](https://elevenlabs.io/docs/pt/help-center/product/core-capabilities/text-to-speech/how-do-audio-tags-work-with-eleven-v3-and-v4)). As amostras foram testadas no `eleven_v4`; o Turbo não foi testado com esta voz. Ouça as amostras em [`samples/`](samples/) e veja o [guia com os textos testados](docs/audio-tags-pt-br.md#português).

## License

Code and documentation: [MIT](LICENSE). Audio files in [`samples/`](samples/) are not covered by the MIT license; see [`samples/README.md`](samples/README.md).
