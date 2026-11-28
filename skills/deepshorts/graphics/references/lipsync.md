Part of the `graphics` skill.

# Mouth cues for a drawn avatar: the lipsync recipe

`lipsync` makes no audio or video. It reads a narration and answers which mouth shape to show
when, for an animated (cartoon) avatar a graphic draws over the narration. A photo-real talking
avatar is `generate_avatar` instead (see `video`).

```text
  <json name="narration_lipsync" tool="lipsync" model="rhubarb" url={@narration} text={@script} />
```

| Setting | Notes |
|---|---|
| `url` | Required: the narration, an audio or video node (`{@narration}`). A video's sound is read for you |
| `text` | The spoken script (words, or a link to a text node). Sharpens English results; pass it when you have it |
| `language` | Leave out or `en` for English (a word recognizer, using `text`); any other code (`hi`, `ta`) uses a phonetic recognizer that works for every language, is less exact, and ignores `text` |
| `extended_shapes` | Which optional shapes besides A to F the cues may use: `G`, `H`, `X` and their combinations (`GHX` when left out). Leave it out unless the avatar has no drawing for one |

English takes about 1.5 times the audio's length (a minute of narration, about a minute and a
half); other languages take seconds. Name the node after the narration and put it in its group.

## The node

```json
{
  "duration": 9.2,
  "recognizer": "phonetic",
  "mouth_cues": [
    { "start": 0.0, "end": 0.07, "value": "X" },
    { "start": 0.07, "end": 0.2, "value": "B" }
  ]
}
```

Times are seconds from the start of the narration; the cues cover it end to end with no gaps.
Read every cue with `node_read`.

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

The avatar needs one drawing per shape it uses; a shape left out of `extended_shapes` is replaced
by the nearest basic shape. The avatar graphic shows, at each moment (`frame / fps` seconds into
the narration), the drawing for the cue that covers it; how the cues reach the graphic in the
edit is the `editor` skill's.
