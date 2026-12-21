---
name: speech
description: Making voice-overs and dialogue on a DeepShorts canvas with the generate_speech recipe - voices as [{voice_id, text}], Library voices and their providers, choosing among eleven_v4, eleven_v3, eleven_multilingual_v2, eleven_flash_v2_5, sonic-3.6, bulbul:v4-flash, bulbul:v3 and gemini-3.8-flash-tts, several speakers, language and instructions, checking a voice cheaply. Read before placing your first speech recipe; before writing a script that will be spoken, read speech-direction with skill_get.
metadata:
  version: "6"
---

# Speech

In an installed copy: if a tool refuses something this guide says, see *When something is refused* in the DeepShorts skill.

A voice-over is a node with a `generate_speech` recipe (read `canvas` first). Speech is quick
(a few seconds), so a run of speech alone usually comes back done in the same call.

```text
  <audio name="voiceover" tool="generate_speech" model="eleven_v4" voices={[{voice_id: @narrator, text: "{@script}"}]} language="hi" />
```

| Setting | Notes |
|---|---|
| `voices` | Required: one `{voice_id, text}` per speaker turn, in order. One entry is a single speaker |
| `model` | Leave it out when every line links a Library voice: the voice's own model is used. Needed with a provider's own voice id |
| `voice_id` | A link to a Library voice node (`@narrator`), or the provider's own voice id (`"21m00Tcm4TlvDq8ikWAM"`) |
| `text` | Words in quotes, with tags to a text node or part in braces, filled when the run starts (`"{@script}"`, `"Hi, {@script.scenes[2].vo}"`). Write the script once, as a node |
| `language` | The content's language: `en`, `hi`, `ta`… |
| `instructions` | A style prompt ("warm, unhurried teacher"): gemini-3.8-flash-tts only |

## Voices

A Library voice is a **voice setting**: the provider's voice id, the model it speaks with, and its
language, speed, instructions and other settings. Link it and leave the model out:

```text
library_search({type: "voice", query: "teacher", language: "hi"})
→ items: [{id: "li_v8k2m4qa", type: "voice", name: "Example narrator", scope: "private", status: "ready", description: "A calm Hindi teacher…", voice: {provider: "elevenlabs", model: "eleven_v4", language: "hi"}}]
library_use({canvas: "s_k3f9qm2t", item: "li_v8k2m4qa", name: "narrator", group: "Voice"})
  <audio name="voiceover" tool="generate_speech" voices={[{voice_id: @narrator, text: "{@script}"}]} />
```

- A voice or a provider the person prefers, or rules out, comes before any choice of yours.
- Choose by the description (what it's like, what it's best for) and the line's provider, model and language; `library_get`
  gives the whole setting. There are no use-case, gender or accent fields.
- The voice's provider, id, model and settings are used. A field you write on the node (`model`,
  `language`, `speed`, `instructions`, a setting) wins **for that run only**; the voice is
  unchanged. A model you give must be the voice's provider's.
- A voice node and the speech node linking it may be added in one batch.
- After a run, the version's recipe records the model it spoke with, but the node's recipe stays
  without a model, so the next run reads the voice again: an edited voice speaks with its new
  details.
- A dialogue's voices must share one model, or the node names one (else the run is refused naming
  both voices): give the model, or use two nodes.
- A voice the person tagged in chat, or picked in a form's Voice field, is the voice to use. A
  **Voice chip** (`ds://tool/voice`) carries one the same way, as a Library voice link or a
  provider's voice ID, with a model and settings that override the voice's for that run (see
  `flavors`, "A Voice chip").
- A `processing` voice can be used; a `failed` one can't (its `failure` says why, usually the
  provider doesn't know the voice id). Nothing checks a voice id before its sample is spoken.
- Without a Library voice, give the provider's own voice id and the model yourself. A voice id is
  its provider's: an ElevenLabs id works only on `eleven_*`, a Cartesia id on `sonic-3.6`, a
  Sarvam persona on `bulbul:*`, a Gemini name (`Kore`) on `gemini-3.8-flash-tts`; another
  provider's fails the run ("ElevenLabs doesn't know this voice ID."). There are no OpenAI voices:
  a voice saved with OpenAI before can't be used ("…voice provider isn't offered any more"); pick
  another.
- With no voice given and none in the flavor, ask the person, or pick a clear Library voice that
  fits and say which.

## Choosing a model

| Need | Model |
|---|---|
| The default: ElevenLabs' newest, expressive, audio tags | `eleven_v4` |
| Expressive delivery with audio tags; several speakers | `eleven_v3` |
| A plain, steady read in many languages; no tags | `eleven_multilingual_v2` |
| Fast and half the price; drafts, long scripts; no tags | `eleven_flash_v2_5` |
| Cartesia voices, one speaker | `sonic-3.6` |
| Hindi-first, Sarvam's newest (67 personas), one speaker, up to 2,500 characters a request | `bulbul:v4-flash` |
| Sarvam's earlier model, 11 Indian languages, one speaker, up to 2,500 characters | `bulbul:v3` |
| Gemini's named voices, `instructions`, up to 2 speakers | `gemini-3.8-flash-tts` |

Speakers per node: ElevenLabs models take several, Gemini up to 2, the others one. A node speaks on
one model: voices that need different models go in different nodes. Per-model settings and
ranges: `references/models.md`.

## Several speakers

Split a dialogue into one `voices` entry per turn and drop the `Name:` labels (a kept label is
read aloud):

```text
  <audio name="podcast" tool="generate_speech" model="eleven_v3" voices={[{voice_id: @host, text: "So is a ₹1.38 crore EV ever worth it?"}, {voice_id: @guest, text: "Only if you drive it a lot. Let's do the maths."}]} language="en" />
```

## The words

Before writing or marking up a script, read `skill_get({skill: "speech-direction"})`: writing for the
ear, expressive delivery, Hindi, Hinglish and other Indian languages. Whoever writes it:

- Square-bracket audio tags (`[laughs]`, `[whispers]`) work **only on eleven_v3 and eleven_v4**.
  Other models read a bracket word aloud, except their own few marks (`references/models.md`,
  *What each model reads aloud*): remove every other one.
- Numbers, currency and abbreviations are read as written: write them as they are said.
- **The words shown and the words said may differ.** Keep `@script` as the person reads and approves
  it ("₹5 lakh at 9%") and, when it has numbers or abbreviations, `@script_spoken` as it's said
  ("five lakh rupees at nine percent"), written from it (`context: ["<@script's id>"]`). Voice
  `@script_spoken`; titles and graphics use `@script`. Change both when a word changes.
- The voice's captions are what was heard, and may write a number as digits or as words: read them
  (`node_read`) before you style or cut by them, and fix a word there (see `captions`).
- `run_wait`'s `media.durationMs`, or `node_read`'s `outputs.audio.durationMs`, is the truth. If the voice runs long, trim words and run again;
  never squeeze timing by guessing.

## Checking a voice cheaply

Before voicing a whole script, run the first two lines as their own node (`voice_test`): it
checks the voice, the pronunciation of names and numbers, and the pace for a few credits. Then
voice the full script. Changing the script's words means paying for speech again, so voice only
an approved script.

## Next steps

- Word timings (captions, a cut, a storyboard's words): put `captions={{ model: "scribe_v2", language: "hi" }}` on
  the voice's own line and link `@voiceover.captions`; every new sound brings new words (see
  `captions`). Never a separate Caption node transcribing a voice you made.
- A talking avatar: `audio={@voiceover}` on `generate_avatar` (see `video`).
- A drawn avatar's mouth cues: put `lipsync={{ model: "rhubarb" }}` on the voice's own line, after
  `captions`; every new sound brings its cues, read as `@voiceover.lipsync.cues` (see `graphics`).
  Tune it with `language`, `mode`, `script` and `shapes` (defaults come from the voice; `graphics`
  lists when to change each).
