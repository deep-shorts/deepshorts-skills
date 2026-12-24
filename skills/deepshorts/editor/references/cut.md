# Cutting a recording by its words

Part of the `editor` skill ("Cutting a recording by its words"): the `cut` tool's settings,
writing its list, how the cut plays and changing it after it's made.

A talking head, a podcast or a voice-over is cut by its words with the free **`cut`** tool: a
recipe on a timeline node, `@cut`, over the recording and its words: its Caption node (transcribe
it first with `scribe_v3`: it marks speakers and sounds, see `captions`), or a voice's own captions
(`source={@voice} words={@voice.captions}`). It hears the recording, so the
cut sounds right: you never place the cut's clips by hand for this. It takes a recording of up to 10
minutes; a longer one is refused (a render can be longer).

```text
<timeline name="cut" tool="cut" source={@talk} words={@words} pace="tight" remove={[{from: 41, to: 52, why: "retake"}]} />
```

| Setting | What it does |
|---|---|
| `pace` | `tight` (the default, for reels: a pause over 0.45 s plays 0.25 s; between speakers over 0.7 s plays 0.3 s), `natural` (0.7 to 0.35; a slow, thoughtful speaker), `fast` (0.3 to 0.15), `ends` (Tighten off: only the dead air at the start and end). A pause is shortened, never removed. |
| `remove` | **Your list**: each range of words to take out, `{from, to, why}`, word numbers from the Caption node (from 0; `to` is the last word taken out, so `{from: 4, to: 4}` is one word), `why` one of `retake`, `false start`, `filler`, `asked`, `off-topic`. No overlaps. |
| `fillers` | Bare "um", "uh", "अ" said alone, with silence around them: taken out by the tool (on; off with `ends`). |
| `refine`, `numbers` | Leave them: the edges already land on the quietest moment nearby. `numbers` changes the pace's ms only when the person asks ("leave half a second"). |

**Writing the list** (code does pauses, the ends and bare um/uh; you do the rest): read `@words`
whole (`node_read` in pages) with each word's number, then list only what a person would cut:

- **Retakes and false starts:** a sentence said again keeps the **last** complete take; take out
  the earlier one, from its first word to the word before the restart. A take that is itself cut
  off keeps the one before it. "Let me say that again", "ek baar phir se": take the cue out too.
- **Not a retake:** emphasis ("really, really", "very very"), Hindi reduplication ("dheere
  dheere", "alag alag", "kya kya"), lists, a callback.
- **Fillers that depend on context** ("like", "you know", "I mean", "matlab", "toh", "na",
  "basically"): only where they add nothing, and leave some for rhythm: removing them all
  sounds scripted. A short reply between turns ("yes", "right", "haan", "achha") is never a filler.
- **What the person asked to drop** (`asked`), and a tangent off the brief (`off-topic`), only
  when asked.
- With Tighten off (pace `ends`), there's no list: don't write one.

Run `@cut` once: the run's version is the cut, saved, and the timeline says what was taken out
and why (`doc_print`'s header). The cut is **one scene**: the recording plays on one `magnetic`
track, one clip per kept stretch, end to end. Every change there is a **ripple edit**: a clip
trimmed, deleted or brought back moves everything after it (later clips, captions, overlays) and
the scene's length follows, so nothing leaves a gap or overlaps. Music and sound effects stay
where they are: after a cut changes, check that they still land where they should. In `doc_edit`
change such a clip's `end`, `in` or `out`, never its `start` (it starts where the one before
ends). Moving a clip along that track reorders the talk: it goes in where two clips meet, nearest
where you put it, and what was over it (captions, overlays) goes with it; a copy goes in right
after the original; moved off the track, the track closes up behind it. After a reorder the words
read where they now play, and a pause between two words a move separated can't be set by its
words. A cut whose scene was split or copied can't be changed by its words: merge the scenes back,
or run `@cut` again. The person
reviews it in the **Cut view** (the transcript, struck words with reasons, every pause as a chip,
Play) or opens it in the editor (dragging a clip's edge ripples the same way); both change the
same timeline.

**After it's made, change the cut, never re-run it.** Running `cut` again replaces everything
changed since, so it asks first (NEEDS_CONFIRM: ask the person). To strike, restore or set a pause,
use the Cut view's own operations in a `doc_script`. `words` is `kit.node(...)` of the Caption node
the cut was made by (its `words` input, here `@words`), the node itself, never its content or
another transcript; word numbers are as in that node, from 0:

```js
function render({ video, kit }) {
  const v = video.open()
  const words = kit.node('words')
  v.cut.strike(words, 41, 52)        // take words 41-52 out, and what's between them
  v.cut.restore(words, 17, 17)       // bring word 17 back
  v.cut.pause(words, 63, 300)        // the pause after word 63 plays 0.3 s ("keep": all of it)
  return v
}
```

The cut stays Live until a render makes the version. Two people talking over each other share the recording: a strike over one voice
cuts the other's words in that time too (a restore brings them back too). The script's answer then
carries a `CUT_ALSO` note naming them ("cut.strike(41, 52) also cut "yeah" (word 53, Speaker 2):
said over those words."): tell the person. A pause someone talks over can't be shortened, and a
pause beside a struck word can't be set until the word is back; both refusals say so. In the Cut
view a click on a pause shortens it to the cut's own lengths; a cut made with pace `ends` has
none, so it uses Tight's (0.25 s inside a turn, 0.3 s between speakers): give a length in
`v.cut.pause` when the person wants another. A word fixed in `@words` (Edit word, `node_write`)
shows in the Cut view without cutting again; `@cut` doesn't ask to be run again for it.

Render the cut once it's made, its captions asked for first (`node_write` `outputs: {video:
{captions: true}}`; an mp3 output the same): `run` `@cut` with `only: "video"` (a plain run of
`@cut` cuts again), read as `@cut.video`; a recording that's only sound takes an output with `format: "mp3"`
(`node_write` `outputs: {audio: {format: "mp3"}}`, read as `@cut.audio`). The render's captions
are the cut's words, each kept word where it plays, speakers kept. Plan captions and the
storyboard over them (`"words_from": "@cut.video.captions"`), never over `@words`; a change to the
cut shows on `@cut.video` once it's rendered again.
