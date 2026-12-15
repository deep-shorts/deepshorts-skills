Part of the `graphics` skill.

# Mouth cues for a drawn avatar: lip sync on a voice

Lip sync makes no audio or video. It reads a voice and answers which mouth shape to show when,
for an animated (cartoon) avatar a graphic draws over the voice. It is a part of an **Audio node**,
beside its captions and beats, never a node of its own. A photo-real talking avatar is
`generate_avatar` instead (see `video`).

## Asking for it

| You want | Do |
|---|---|
| A new voice that brings its lip sync | Write `lipsync={{ model: "rhubarb" }}` on the node's line, after its settings, `captions` and `beats`, and run it. Every later sound of that node brings new lip sync into the same version |
| Lip sync for a voice that has none (an upload, a Library voice) | `run({canvas, target: ["n_m7u2s5ic"], only: "lipsync"})`: a new version, the same sound |
| Its lip sync failed (the sound landed) | The same `run` again makes it into that version |
| To read it | `node_read`: `lipsync`, a short summary |
| No lip sync any more | `node_write({canvas, node: "n_m7u2s5ic", baseVersion: 2, lipsync: "remove"})`: the sound stays, later sounds come without it |

```text
  <audio name="narration" tool="generate_speech" model="eleven_v3" voices={[{voice_id: @narrator, text: @script}]} language="hi" lipsync={{ model: "rhubarb" }} />
```

- Only an Audio node takes it. On any other node it is refused: "Lip sync goes on an Audio node."
- An old node with `tool="lipsync"` is refused when run: "Lip sync is now part of the voice: delete
  @name and add lip sync on the Audio node."
- `language` is optional: `lipsync={{ model: "rhubarb", language: "hi" }}`. Left out, the speech
  recipe's own `language` is used; with none known, a phonetic recognizer that works for every
  language is used.
- English (`en`, `en-IN`) uses a sharper word recognizer, helped by the voice's own script (you
  need not pass it), for voices up to 6 minutes. Longer English voices and every other language
  use the phonetic one: less exact, a few seconds to make. Voices run up to 20 minutes.
- English takes about the voice's own length to make. The price follows those seconds and is
  small: about 1.8 credits for 5 minutes of English.

## What it holds

Linked as `@narration.lipsync` (all of it) or `@narration.lipsync.cues` (the cues only).

```json
{
  "v": 1,
  "model": "rhubarb",
  "language": "en",
  "mode": "words",
  "duration": 35.78,
  "cues": [
    { "start": 0.0, "end": 0.03, "shape": "X" },
    { "start": 0.03, "end": 0.2, "shape": "B" }
  ]
}
```

`mode` is `words` (the word recognizer) or `phonetic`. Times are seconds from the start of the
voice; the cues cover it end to end with no gaps. `node_read` gives the mode, language, duration,
cue count, a count per shape and the first cues; read every cue in a script, or link them.

## Mouth shapes

| Shape | Mouth | Sounds |
|---|---|---|
| A | Closed, lips pressed | P, B, M |
| B | Slightly open, teeth together | most consonants (K, S, T), EE |
| C | Open | EH, AE |
| D | Wide open | AA |
| E | Slightly rounded | AO, ER |
| F | Puckered | UW, OW, W |
| G | Upper teeth on lower lip | F, V |
| H | Tongue raised behind the teeth | long L |
| X | Rest, mouth closed | silence |

A drawn avatar needs one drawing per shape it uses. Drawing and animating a mascot from the cues
is not built yet: do not promise an editor or graphic that reads them.
