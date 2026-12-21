# Speech models and their settings

Part of the `speech` skill. From `config/models.json`; the first is the default pick. Times are
typical seconds per request.

| Model | Provider | Time | Speakers | Settings | Audio tags |
|---|---|---|---|---|---|
| `eleven_v4` | ElevenLabs | ~8 s | several | `voices` (required), `language` | Yes |
| `eleven_v3` | ElevenLabs | ~8 s | several | `voices` (required), `language` | Yes |
| `eleven_multilingual_v2` | ElevenLabs | ~6 s | several | `voices` (required), `language` | No: read aloud |
| `eleven_flash_v2_5` | ElevenLabs | ~3 s | several | `voices` (required), `language` | No: read aloud |
| `sonic-3.6` | Cartesia | ~4 s | 1 | `voices` (required), `language` | No |
| `bulbul:v4-flash` | Sarvam | ~5 s | 1 | `voices` (required; up to 2,500 characters), `language`, `speed`, `temperature` | No |
| `bulbul:v3` | Sarvam | ~5 s | 1 | `voices` (required; up to 2,500 characters), `language` | No |
| `gemini-3.8-flash-tts` | Google | ~10 s | up to 2 | `voices` (required), `instructions`, `language` | No |

## Settings and ranges

A voice, or a node, may set these (a value outside its range is refused with the range).

| Model | Settings |
|---|---|
| `eleven_v4` | `stability` 0 to 1, `similarity` 0 to 1 |
| `eleven_v3`, `eleven_multilingual_v2`, `eleven_flash_v2_5` | `speed` 0.7 to 1.2, `stability` 0 to 1, `similarity` 0 to 1, `style` 0 to 1, `speaker_boost` on/off |
| `sonic-3.6` | `speed` 0.6 to 1.5, `volume` 0.5 to 2, `emotion` (words), `accent` (words) |
| `bulbul:v4-flash`, `bulbul:v3` | `speed` 0.5 to 2, `temperature` 0.01 to 1 |
| `gemini-3.8-flash-tts` | `instructions` (words) |

`language` is on every model.

## What each setting does, measured

| Model | Setting | What it does |
|---|---|---|
| `eleven_v4`, `eleven_v3` | `stability` | How far the voice follows its audio tags: about 0.5 lets them through; 0.7 and up is steady and ignores most; at 0 a voice ignored a tag and left long silences. Lower stability is also quieter: about 5 dB at 0 against 1 |
| `eleven_v4` | — | Follows tags more reliably than v3 and takes longer scripts; on the same line a little faster and quieter than v3 |
| `sonic-3.6` | `emotion` | One feeling for the whole node, English only, and weak: on a plain line `excited` and `sad` changed almost nothing |
| `sonic-3.6` | `speed` | A nudge: 0.8 against 1.2 changed a line by about 13% |
| `sonic-3.6` | `volume` | Loudness. English voices at 1 came out around −34 LUFS, Hindi ones around −18: raise a quiet voice to 1.5–2 |
| `bulbul:v4-flash` | `temperature` | Variety, and pace too: the same line took 5.3 s at 0.2 and 4.8 s at 0.8 |
| `bulbul:v4-flash` | `speed` | Exact: 0.9 against 1.15 was 5.4 s against 4.4 s |
| `bulbul:v3` | voice | Its own persona names (`kavya`), not v4's |
| `gemini-3.8-flash-tts` | `instructions` | A style line of two to eight words, never spoken; a long persona text makes the voice drift. One line covers both speakers |
| `gemini-3.8-flash-tts` | — | No speed setting: pace comes from the words |

## What each model reads aloud

| Model | Performed, never spoken | Spoken |
|---|---|---|
| `eleven_v4`, `eleven_v3` | Square-bracket audio tags | — |
| `eleven_multilingual_v2`, `eleven_flash_v2_5` | — | Every bracket |
| `sonic-3.6` | `<emotion value="…"/>`, `<break time="…"/>`, `[laughter]` | Other brackets; an all-capitals word is spelled out letter by letter |
| `gemini-3.8-flash-tts` | `[short pause]`, `[medium pause]`, `[long pause]`, `[whispering]` (may add a spoken "Shh") | Feeling words in brackets, angle-bracket marks |
| `bulbul:v4-flash`, `bulbul:v3` | — | Every bracket and mark |

Gemini voices in the Library carry no language: set `language` on the node.

## Voice ids by provider

| Provider | A voice id looks like |
|---|---|
| ElevenLabs | `21m00Tcm4TlvDq8ikWAM` |
| Cartesia | a UUID |
| Sarvam | a Sarvam persona name (`bulbul:v4-flash` has 67; `bulbul:v3` has its own speakers) |
| Google | a Gemini voice name, such as `Kore` |

A Library voice node (`@narrator`) carries its own provider and id; link it instead of copying the id.

## Language codes

`language` takes the content's language code: ISO 639-1 (`en`, `hi`, `ta`, `ml`, `gu`) for
ElevenLabs and Cartesia. Gemini and Sarvam take regional codes (`hi-IN`); a value a model doesn't
take is refused with the form it wants. With several voices on ElevenLabs, `language` may be
ignored: the voices' text carries the language.

## Price, roughly

ElevenLabs v4, v3 and multilingual v2 cost the same per character; Flash v2.5 about half;
Sarvam's Bulbul about 40% of ElevenLabs; Gemini by tokens. Speech is cheap next to video: don't skimp on a test line.
