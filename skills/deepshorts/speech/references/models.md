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
