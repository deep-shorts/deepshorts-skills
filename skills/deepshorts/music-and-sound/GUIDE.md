---
name: music-and-sound
description: Music beds and sound effects on a DeepShorts canvas - the generate_music recipe (music_v2, length_ms at least 3000) and the generate_sound recipe (elevenlabs-sound-effects, length_ms up to 22000), writing their prompts, matching the length to the video, keeping music under a voice instrumental, Library music and sound effects first, and mixing levels. Read before placing a music or sound recipe, or choosing music for a reel.
metadata:
  version: "4"
---

# Music and sound

In an installed copy: if a tool refuses something this guide says, see *When something is refused* in the DeepShorts skill.

Read `canvas` first. Music and sound effects are audio nodes. Look in the Library first (see
`library`): a team's or DeepShorts' track costs nothing and is already approved for use. **Read
`music`** to choose one of DeepShorts' Global tracks (by use case, mood, tempo and length) and to
place, trim and mix it; `sound-effects` does the same for sound effects.

```text
library_search({type: "music", query: "calm"})
library_use({canvas: "s_k3f9qm2t", pick: {type: "music", query: "calm"}, name: "music", group: "Audio"})
```

Generate when nothing fits, or when the flavor asks for a fresh bed.

## generate_music

```text
  <audio name="music" tool="generate_music" model="music_v2" prompt="Warm lo-fi hip hop, slow tempo, soft piano and vinyl crackle, instrumental, no vocals, fades out gently" length_ms={32000} />
```

| Setting | Notes |
|---|---|
| `prompt` | Required. Mood, tempo, instruments, genre and how it ends, in one clear sentence |
| `length_ms` | Required, at least 3000: the video's length plus a second or two for the fade (30 s is `30000`) |

- Music under narration must have **no singing**: write "instrumental, no vocals" in the prompt.
- Good: "upbeat Bollywood-inspired electronic, medium tempo, dhol and synth, instrumental,
  clean ending". Weak: "nice music".
- Music takes about 40 s: it comes back running. Place it with the voice and visuals so it runs
  in parallel with them.
- Make it once the voice-over's length is known (`node_read` the voice's `durationMs`), so the bed
  fits without a loop.

## generate_sound

```text
  <audio name="whoosh" tool="generate_sound" model="elevenlabs-sound-effects" prompt="A short, soft whoosh for a card sliding in from the right" length_ms={1200} />
```

| Setting | Notes |
|---|---|
| `prompt` | Required. The sound as an event: "a cash register ding", "a phone notification ping", "paper tearing" |
| `length_ms` | Required, up to 22000. Most effects are 500 to 2000 ms |

- **Read `sound-effects` first**: when a sound effect helps and when it doesn't, how loud, and
  DeepShorts' Global sound effects to pick from. Generate only what the
  Library doesn't have.
- One effect per moment it marks: a card's entrance, a number landing, a scene change. Few and
  consistent: two or three sounds reused across a reel read as a style; ten different ones read
  as noise.

## Mixing

The levels go on the timeline (see `editor`), not in the files:

Volume on a timeline is 0 to 100 (100 is the file as recorded):

| Track | Volume |
|---|---|
| Voice | 80 to 100 |
| Music under a voice | about 15, ducked further under fast speech |
| Music with nothing else speaking | about 40 |
| Sound effects | 30 to 50 (see `sound-effects`) |
| A b-roll clip's own sound under a voice | off (and make it with `generate_audio={false}`, see `video`) |

Fade the music out over the last second. Keep speech and music on their own timeline tracks, not
inside a motion graphic, so a person can change them in the editor.
