---
name: music-and-sound
description: Music beds and sound effects on a DeepShorts canvas - the generate_music recipe (music_v2_5, music_v2 or lyria-4, length_ms, force_instrumental) and the generate_sound recipe (elevenlabs-sound-effects, length_ms 500 to 30000, prompt_influence, loop), writing their prompts, matching the length to the video, keeping music under a voice instrumental, Library music and sound effects first, mixing levels, and planning a video led by its music (music first, scenes in bars, the six rules for beats). Read before placing a music or sound recipe, choosing music for a reel, or planning a video cut to its music.
metadata:
  version: "6"
---

# Music and sound

In an installed copy: if a tool refuses something this guide says, see *When something is refused* in the DeepShorts skill.

Read `canvas` first. Music and sound effects are audio nodes. Look in the Library first (see
`library`): a team's or DeepShorts' track costs nothing and is already approved for use. **Read
`music`** to choose one of DeepShorts' Global tracks (by use case, mood, tempo and length) and to
place, trim and mix it; `sound-effects` does the same for sound effects.

```text
library_search({type: "music", query: "calm", vocals: false})
library_use({canvas: "s_k3f9qm2t", pick: {type: "music", query: "calm"}, name: "music", group: "Audio"})
```

A line has a track's `description` (genre, instruments, mood, where it fits) and `tags`; pick by
them, then place it. For a track you will cut to, `library_get` gives its tempo and sections first (older beats show `parts` and `hits`)
(`music`, "A track's beats"). The filters `set`, `use` and `vocals` narrow music.

Generate when nothing fits, or when the flavor asks for a fresh bed.

## generate_music

```text
  <audio name="music" tool="generate_music" model="music_v2_5" prompt="Warm lo-fi hip hop, slow tempo, soft piano and vinyl crackle, fades out gently" length_ms={32000} force_instrumental={true} />
```

Models: `music_v2_5` (the first, ElevenLabs' newest: better sound and closer to the prompt) and
`music_v2` take the same settings. `lyria-4` is Google's: 45 seconds to 5 minutes, songs with a real
structure; its length is only asked for, so check `durationMs` when it's done.

| Setting | Notes |
|---|---|
| `prompt` | Required. Mood, tempo, instruments, genre and how it ends, in one clear sentence |
| `length_ms` | Required, 3000 to 600000 (`lyria-4`: 45000 to 300000): the video's length plus a second or two for the fade (30 s is `30000`) |
| `force_instrumental` | Optional, `true` or `false` (left out: off). On, the track is sure to have no singing; off, the prompt decides |

- Music under narration must have **no singing**: set `force_instrumental={true}`. Without it the
  model may write and sing lyrics, whatever the prompt says.
- Good: "upbeat Bollywood-inspired electronic, medium tempo, dhol and synth, instrumental,
  clean ending". Weak: "nice music".
- Music takes about 40 s: it comes back running. Place it with the voice and visuals so it runs
  in parallel with them.
- Make it once the voice-over's length is known (`node_read` the voice's `durationMs`), so the bed
  fits without a loop.
- For a video cut to this track, add `beats={{ model: "beat-this" }}` to its line: its beats come
  with the sound (`canvas`, "A sound's beats"). A tempo in the prompt is only asked for; the
  beats say what was made.

## generate_sound

```text
  <audio name="whoosh" tool="generate_sound" model="elevenlabs-sound-effects" prompt="A short, soft whoosh for a card sliding in from the right" length_ms={1200} />
```

It runs on ElevenLabs' Sound Effects v3.

| Setting | Notes |
|---|---|
| `prompt` | Required. The sound as an event: "a cash register ding", "a phone notification ping", "paper tearing" |
| `length_ms` | Required, 500 to 30000. Most effects are 500 to 2000 ms |
| `prompt_influence` | Optional, 0 to 1 (left out: ElevenLabs uses 0.3). Higher follows the words more closely and varies less between takes; lower adds variety |
| `loop` | Optional, `true` or `false` (left out: off). On, the sound repeats without a seam: for an ambience or a bed under a scene, not for a one-off hit |

- **Read `sound-effects` first**: when a sound effect helps and when it doesn't, how loud, and
  DeepShorts' Global sound effects to pick from. Generate only what the
  Library doesn't have.
- One effect per moment it marks: a card's entrance, a number landing, a scene change. Few and
  consistent: two or three sounds reused across a reel read as a style; ten different ones read
  as noise.

## When the music leads

A montage, a launch film or pictures cut to a track follow the music, not a voice. You can't hear
the track: its beats are what you plan from (`music`, "A track's beats").

1. **Music first, then the scenes in bars.** Choose the track and get its beats before you plan a
   scene, and play a stretch inside its `steady` (an intro often has no beat). Then give each scene its length in bars ("scene 3: 2 bars"), slow shots in a `quiet`
   section and fast ones in a `full` one. Only then cut: a timeline script places the song and cuts
   on its beats (`editor`, `references/scripts.md`, "Cutting on the music's beats").
2. **Cut on a beat, change the layout on a bar.** Not on every beat: that looks cheap.
3. **A move starts 40 to 190 ms early, so it lands on the beat.** A hard cut sits on the beat
   itself. A graphic does this from the beats it reads (`graphics-code`, "Moving on the music's
   beats").
4. **A word to read stays at least one beat.**
5. **Two or three whole-screen hits in a video**, on the track's `jumps`: the product, the number,
   the logo. No jump in the stretch you play: the start of a bar, best where a `full` section begins.
6. **Under a voice, the voice leads.** Scenes and graphics go on the words (`editor`); beats only
   place what the words don't. Put a voice line where the curve is low: read it by window
   (`music`, "A track's beats").
7. **Read `beats.times` before you cut**, not only `firstBars` (`music`).
8. **A graphic that follows the music reads both**: the beats for its pulses, the sound for its
   energy between them and where there is no beat (`graphics-code`, `useBeats()` and `useSound()`).

A track with no steady beat still has its sections and jumps: `music` says what to do then.

## Mixing

The levels go on the timeline (see `editor`), not in the files:

Volume on a timeline is 0 to 100 (100 is the file as recorded):

| Track | Volume |
|---|---|
| Voice | 80 to 100 |
| Music under a voice | about 15, ducked further under fast speech |
| Music with nothing else speaking | about 40 |
| A video cut to its music | about 80 |
| Sound effects | 30 to 50 (see `sound-effects`) |
| A b-roll clip's own sound under a voice | off (and make it with `generate_audio={false}`, see `video`) |

Fade the music out over the last second (`editor`, `references/motion.md`, "Fading music out"). Keep speech and music on their own timeline tracks, not
inside a motion graphic, so a person can change them in the editor.
