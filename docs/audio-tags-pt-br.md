# ElevenLabs audio tags in Brazilian Portuguese (pt-BR): tested examples

**English** | [Português](#português)

Audio tags tested on the voice `o1OFbwdvCgUIEgO4HfqF` (Paulo – Narrador Energético de Shorts e Reels) with `eleven_v4`, December 16, 2026. Every line below is the exact text sent to the API, and every sample is the unedited, AI-generated output. The voice is the author's own Professional Voice Clone.

## Tested samples

| # | Use case | Tags | Audio |
| :--- | :--- | :--- | :--- |
| 1 | Shorts/Reels hook | `[excited]` → `[whispers]` | [01-hook-excited-whispers.mp3](../samples/01-hook-excited-whispers.mp3) |
| 2 | Faceless ("canal dark") narration | `[dramatically]` → `[pause]` → `[whispers]` | [02-dark-channel-dramatically-pause.mp3](../samples/02-dark-channel-dramatically-pause.mp3) |
| 3 | Humor | `[sarcastic]` → `[sighs]` → `[laughs]` | [03-humor-sarcastic-sighs-laughs.mp3](../samples/03-humor-sarcastic-sighs-laughs.mp3) |
| 4 | UGC ad | `[curious]` → `[excited]` → `[warmly]` | [04-ugc-ad-curious-excited-warmly.mp3](../samples/04-ugc-ad-curious-excited-warmly.mp3) |

Exact prompts:

```text
1. [excited] Ei, para tudo! Se você cria Shorts ou Reels, olha isso. [whispers] Ninguém te conta esse truque.
2. [dramatically] Em 1912, o navio que diziam ser impossível de afundar foi para o fundo do mar em menos de três horas. [pause] E o pior… [whispers] os avisos estavam lá.
3. [sarcastic] Ah, claro. Mais uma segunda-feira. [sighs] Só mais uma reuniãozinha, disseram. [laughs] Tá bom, tá bom.
4. [curious] Sabe aquele aplicativo que todo mundo está usando? [excited] Eu testei por sete dias seguidos. [warmly] E olha… valeu cada minuto.
```

What the timestamps showed: tags are performed, not read aloud. In the API's word timings, `[sighs]` took 0.56 s, `[laughs]` 0.64 s and `[pause]` 0.75 s of audio, while emotion tags like `[excited]` took about 0.1 s before the first word.

Cost on a Creator plan: 263 credits for all four samples (39 s of audio).

## Rules that worked

1. **Tags work on `eleven_v4` and `eleven_v3`, and on `eleven_v4_turbo` for real-time use** ([ElevenLabs help center](https://elevenlabs.io/docs/help-center/product/core-capabilities/text-to-speech/how-do-audio-tags-work-with-eleven-v3-and-v4)). These samples were tested on `eleven_v4` only; `eleven_v4_turbo` was not tested with this voice. `eleven_multilingual_v2`, `eleven_flash_v2_5` and `eleven_turbo_v2_5` read the brackets as words. On those models use punctuation and `<break time="1.0s" />` (up to 3 s) instead.
2. **Write tags in English, the script in Portuguese.** All four samples mix English tags with pt-BR text.
3. **Put the tag right before the words it changes.** A tag holds until the next one, so change it only where the delivery changes.
4. **Describe how the line sounds, not what the speaker does.** ElevenLabs' prompting guide says stage directions like `[grinning]` are not performed. Not tested here.
5. **Plain words, no hyphens:** `[high voice]`, not `[high-pitched]`.
6. **Stack tags for layered emotion:** `[sad] [whispers] ...`
7. **Keep numbers as written on v4.** `1912` was read correctly as a year.
8. **Punctuation still matters:** commas and periods pause, `…` gives a longer pause, CAPITALS give emphasis.
9. **v4 has no `speed` setting.** Pace with `[slowly]`, `[pause]` and punctuation.

## Tags that fit short-form PT-BR content

| Goal | Tags |
| :--- | :--- |
| Hook in the first 2 seconds | `[excited]`, `[shouting]`, `[surprised]` |
| Secret / curiosity | `[whispers]`, `[curious]`, `[mischievously]` |
| Faceless storytelling | `[dramatically]`, `[nervous]`, `[pause]`, `[long pause]` |
| Humor | `[sarcastic]`, `[laughs]`, `[chuckles]`, `[sighs]` |
| Ads and CTAs | `[warmly]`, `[happy]`, `[excited]` |
| Pacing | `[short pause]`, `[pause]`, `[long pause]`, `[slowly]` |

This tag list combines ElevenLabs' prompting guidance for `eleven_v4` with the four tests above. Only the tags in the samples were tested on this voice.

---

## Português

Áudio gerado por IA. Tags de áudio testadas na voz do próprio autor, `o1OFbwdvCgUIEgO4HfqF` (Paulo – Narrador Energético de Shorts e Reels) com `eleven_v4`, em 16/12/2026. Os textos acima são exatamente o que foi enviado à API, e os áudios estão sem edição.

**O que os testes mostraram:** as tags são interpretadas, não lidas em voz alta. `[sighs]` virou um suspiro de 0,56 s, `[laughs]` uma risada de 0,64 s e `[pause]` uma pausa de 0,75 s. As 4 amostras custaram 263 créditos no plano Creator.

**Regras que funcionaram:**

1. Tags funcionam no `eleven_v4`, no `eleven_v3` e, para tempo real, no `eleven_v4_turbo` ([central de ajuda da ElevenLabs](https://elevenlabs.io/docs/pt/help-center/product/core-capabilities/text-to-speech/how-do-audio-tags-work-with-eleven-v3-and-v4)). As amostras foram testadas só no `eleven_v4`; o Turbo não foi testado com esta voz. No Multilingual v2, Flash v2.5 e Turbo v2.5 o colchete é lido como palavra: use pontuação e `<break time="1.0s" />`.
2. Tag em inglês, texto em português.
3. A tag vem logo antes das palavras que ela muda e vale até a próxima tag.
4. Descreva como a fala soa, não o que a pessoa faz. Segundo o guia da ElevenLabs, direções de cena como `[grinning]` não são interpretadas (não testado aqui).
5. Palavras simples, sem hífen.
6. Dá para somar tags: `[sad] [whispers] ...`
7. No v4, escreva números normalmente: `1912` saiu certo como ano.
8. Pontuação continua valendo: vírgula e ponto pausam, `…` pausa mais, MAIÚSCULA dá ênfase.
9. O v4 não tem ajuste de `speed`: controle o ritmo com `[slowly]`, `[pause]` e pontuação.

**Tags boas para Shorts, Reels e canal dark:** gancho com `[excited]` ou `[surprised]`; segredo com `[whispers]`; história com `[dramatically]` e `[pause]`; humor com `[sarcastic]`, `[laughs]` e `[sighs]`; anúncio com `[warmly]`.
