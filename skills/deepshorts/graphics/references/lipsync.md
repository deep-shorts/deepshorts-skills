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
| To read it | `node_read`: `outputs.lipsync`, a short summary |
| No lip sync any more | `node_write({canvas, node: "n_m7u2s5ic", baseVersion: 2, remove: ["lipsync"]})`: the sound stays, later sounds come without it |

```text
  <audio name="narration" tool="generate_speech" model="eleven_v4" voices={[{voice_id: @narrator, text: @script}]} language="hi" lipsync={{ model: "rhubarb" }} />
```

- Only an Audio node takes it. On any other node it is refused: "Lip sync goes on an Audio node."
- An old node with `tool="lipsync"` is refused when run: "Lip sync is now part of the voice: delete
  @name and add lip sync on the Audio node."
- English (`en`, `en-IN`) uses a sharper word recognizer, helped by the voice's own script (you
  need not pass it), for voices up to 6 minutes. Longer English voices and every other language
  use the phonetic one: less exact, a few seconds to make. Voices run up to 20 minutes.
- English takes about the voice's own length to make. The price follows those seconds: `estimate`
  gives it.

## Settings

Four optional settings tune it, each left out for its automatic default. A flavor's form can fill
`language` and `script` with tags, as in a prompt.

```text
lipsync={{ model: "rhubarb", language: "{@inputs.language}", mode: "words", script: "{@script}", shapes: "GX" }}
```

| Setting | Default (left out) | Use it when |
|---|---|---|
| `language`: a code (`en`, `hi`, `en-IN`), never a name like "English" | The speech recipe's language, else unknown (phonetic, any language) | The voice is an upload or a Library voice, or the flavor's form holds the language: `{@inputs.language}` |
| `mode`: `words` or `phonetic` | From the language: English `words`, else `phonetic` | Mostly-English Hinglish sounds better in `words`; force `phonetic` when `words` came out wrong. `words` still becomes `phonetic` past 6 minutes |
| `script` (words and `@` tags) | The speech node's own script | An upload, or a voice that strayed from its script. Used in `words` mode only |
| `shapes`: any of `G`, `H`, `X`, in that order | `GHX` | The mascot has no drawing for one of them: leave it out and the cues use the shapes it has. `""` is the basic six only |

- A tag in `language` must fill with a code too (`en`, `hi`, `en-IN`), not a name like "English": a flavor's form field for it holds codes.
- Tags work as in a prompt: the lip sync waits for the node a tag names, shows "Input changed"
  when it changes, and the version records the words sent. A tag with no words fails the lip
  sync with the usual sentence; the sound is untouched.
- An upload or a Library voice (a node with no tool) holds `lipsync` alone:
  `lipsync={{ model: "rhubarb", language: "en" }}` on an English upload gives `words`, not
  `phonetic`. Its captions and beats stay as they are.
- Settings change the recipe, so a node that has run takes them with a run:
  `run({canvas, target: ["n_m7u2s5ic"], only: "lipsync", changes: {n_m7u2s5ic: {lipsync: {model: "rhubarb", mode: "phonetic"}}}})`.
  In the sheet, **Advanced settings** holds them until **Make lip sync again**.
- `lipsync` in `changes` (or on the line) is replaced whole: pass every setting you keep, not only the one you change.
- The stored data (`@voice.lipsync`) says what was used: `shapes` (the optional shapes allowed) and `scripted` (whether a script was sent). `node_read` reports them in `outputs.lipsync` as `extra_shapes` and `scripted`; its `shapes` is the count of cues of each mouth shape.

## When it looks wrong

| You see | Try |
|---|---|
| The mouth is vague on an English voice | Add `script` (the words said), with `mode: "words"` |
| A Hinglish voice looks off | Try the other `mode`: `words` for mostly English, `phonetic` for mostly Hindi |
| The mascot has no drawing for a shape | Narrow `shapes`, for example `"X"` or `""` |
| The mouth is a frame late | Start each shape about 40 ms early when drawing. That is the mascot's job; the data stays as Rhubarb gives it |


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
voice; the cues cover it end to end with no gaps. `node_read` gives (in `outputs.lipsync`) the
mode, language, duration, cue count, a count per shape and the first cues; read every cue in a script, or link them.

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
