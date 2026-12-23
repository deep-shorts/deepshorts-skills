---
name: captions
description: Transcribing speech on a DeepShorts canvas (scribe_v3, scribe_v2, gemini-transcribe-1) - a voice's own captions (`captions` on its Audio recipe, read as `@voice.captions`), a Caption node's transcribe recipe for a video or a form's recording, the language setting for Hindi and other languages, the Caption node and its word timings, reading long transcripts, fixing names and numbers before they go on screen, a render's own captions (no transcription after a cut or an edit), word ids (stable across fixes and re-transcribing), and caption styles (a Library caption style graphic on a track, a segment's own style or variation, and writing a new caption style on `useSegment()`). Read before placing your first transcribe recipe, working with word timings or choosing how captions look.
metadata:
  version: "24"
  taggable: "true"
---

# Captions and transcripts

In an installed copy: if a tool refuses something this guide says, see *When something is refused* in the DeepShorts skill.

Words with their times, which the editor uses to cut on words, place b-roll on a line and draw
captions (read `canvas` first). They live in one of two places:

- **A voice that needs captions carries them**: put `captions: {model: scribe_v3}` on its recipe
  and link `@voice.captions` where words are needed. The Audio node holds its sound and its words
  in one version; every new sound (a run, an upload, a Library pick) makes new captions with it.
- **A Caption node is for words with no Audio node of their own**: a video, a recording in a form.
  It's made by a `transcribe` recipe. A canvas takes no SRT or VTT file.

```text
  <audio name="voiceover" tool="generate_speech" model="eleven_v4" voices={[{voice_id: @narrator, text: @script}]} language="hi" captions={{ model: "scribe_v3", language: "hi" }} />
  <caption name="talk_words" tool="transcribe" model="scribe_v3" url={@inputs.video} language="hi" />
```

| Setting | Notes |
|---|---|
| `captions` (an Audio recipe) | `{model, language?}`: the model below and the spoken language. Left out, the sound has no captions |
| `url` (a Caption node) | Required: a link to a video or audio node (`{@inputs.video}`, `{@audio}`). A video's sound is read for you; a file with no sound fails |
| `language` | The spoken language (`en`, `hi`, `ta`…). Left out, the model detects it; set it for Hindi and Hinglish |
| `speaker_count` | A Caption node's, Scribe only: how many people talk (1 to 32), when you know. Left out, Scribe works it out |

| Model | Time | Use |
|---|---|---|
| `scribe_v3` (default) | ~15 s | ElevenLabs Scribe: word timings, Indian languages, mixed Hindi and English |
| `scribe_v2` | ~15 s | The version before |
| `gemini-transcribe-1` | ~20 s | Google: a second opinion, or when Scribe struggles with a recording. It tells speakers apart up to 15 minutes, and keeps no sound tags. Its words run on to the next one's start, so pauses don't show: use Scribe to cut silences. It takes a language only with its region (`hi-IN`), and finds any other itself |

A short transcription often comes back done in the same call; a long recording runs longer:
wait `checkAfterSeconds`, then `run_status`.

## A voice's own captions

A voice with `captions` on its recipe runs as one node with two jobs: its sound, then its words
from that sound into the same version. It's **Creating** until both land; the sound plays (and
`node_read` gives it) as soon as it lands. The run's answer lists it once; it costs the two
together (speech by characters, the transcription by seconds).

| You want | Do |
|---|---|
| A new voice with captions | Write `captions={{ model: "scribe_v3", language: "hi" }}` on its line and run it |
| Captions on a voice that has none | `run({canvas, target: ["n_m5b2k8xc"], only: "captions"})`: a new version, the same sound, only the transcription charged |
| Its captions failed (the sound landed) | The same `run` with `only: "captions"` makes them again into that version; a plain run of the unchanged voice does too |
| Words fixed | `node_write` edits on the voice (below): a new version, the same sound |
| No captions any more | `node_write({canvas, node: "n_m5b2k8xc", baseVersion: 3, remove: ["captions"]})`: the sound stays, new sounds come without words |

- A plain run of a voice whose sound hasn't changed makes nothing new: the sound is reused, and
  only missing captions are made.
- What uses the sound (`@voice`: a timeline clip, an avatar's audio) isn't flagged by a version
  that only changed its words; what uses `@voice.captions` (a cut's `words`, a storyboard's
  `words_from`) is.
- An old canvas's voice with a Caption node made from it keeps working as it is.

## Typical chains

| Source | Chain |
|---|---|
| A voice-over you made | `generate_speech` with `captions`; link `@voiceover.captions` |
| The creator's own video | `transcribe` on `{@inputs.video}` directly (a Caption node) |
| A recording in a form, a podcast or a long talk | `transcribe` on it, then `node_read` in pages to find the best moments |
| A cut or an edit you rendered | Nothing to transcribe: ask for the render's captions (`captions: true` on its output) and it holds the words of what plays (`@edit.video.captions`, `@cut.video.captions`, free), from the recordings' own transcripts |

**Placed, captions follow their recording.** Captions whose words were transcribed from a
recording on the timeline follow it by default (also when it's placed after them): they move,
trim and split with it, and the captions track's line shows `follow="voice"`. `follow={null}` on
that line gives them their own timing for good; a followed recording deleted leaves them where
they were with `CAPTION_SOURCE_GONE` (see `editor`, "Captions follow their recording").

**Transcribe once, at the source.** Transcribe the recording itself (the take; a voice-over
carries its own), never a cut or an edit made from it: a render gives its own captions, the transcript mapped
through every cut, trim and speed change, speakers and sound tags kept (`editor`, "A render gives
its captions too"). Its run's node `note` names any recording in it nobody transcribed.

## Reading the transcript

`node_read({canvas, node: "n_g4k7z3pa"})` answers the words as `content`, one a line: its id,
its start and end in seconds, the word, and its speaker when there are several
(`w_k3f9qm2t 2.86–2.98 How (speaker_1)`); a sound it heard is an `event` line
(`event 36.90–39.18 [outro jingle]`). The first page carries its `language` and any named
`speakers`, and the full `text` when every word fits in it (with `from` and `to`: those words) (a Caption node's; a voice's, with `outputs.captions` (the word count) beside its sound in
`outputs.audio`; no `content` yet while its captions are made). A long transcript comes in pages
(`offset`, `limit` by lines, a word a line). Read the stretch you're choosing in with `from` and
`to` (seconds: the words that play then), not every word; read it all only when the choice needs
the whole. Never choose cuts or placements from memory
of the speech; use the word list.

### Word ids

Each word written since ids carries an `id` (`"id": "w_k3f9qm2t"`). A Caption version from
before ids has none stored (`node_read`, the editor and the timeline read its words as `t0`,
`t1`…); its words get ids on the next version written (transcribed again, or a fix
saved), matched to those. The id is how a link, a fix or a segment's style names the word, so it
stays with the word, never with a place in the list:

- **Made once**, when the word first appears, and never shown to the person. Treat it as an opaque
  name: never work one out from a word's place, never write one for a word that has none.
- **Transcribing again** (or a longer recording transcribed) matches each new word to an old one by
  its text (case and punctuation ignored) and the nearest start, within 1.5 s; a match keeps the old
  id, and with it everything that names it. New words get new ids. A word that is gone is flagged
  where it was used (`LINK_WORDS_GONE`), never swapped for another.
- **Fixing a word's text keeps its id** (one word for one), whether or not you send the ids back.
  Two words written as one, or one as two, get new ids.
- **A word put in where one was taken out** (one for one between two unchanged words, starting
  within 0.3 s of it) is taken as a fix and **keeps the old word's id**, with its links and
  fixes. When you mean a different word there, check what was linked to the old one.

## Speakers and sound tags

Scribe marks who says each word and keeps the sounds it hears (music, laughter):

```json
{"words": [{"id": "w_k3f9qm2t", "word": "How", "start": 2.86, "end": 2.98, "speaker_id": "speaker_1"}],
 "events": [{"text": "[outro jingle]", "start": 36.9, "end": 39.18, "speaker_id": "speaker_1"}],
 "speakers": {"speaker_0": "Asha"}}
```

- `speaker_id` is `speaker_0`, `speaker_1`… in the order Scribe tells voices apart; the person sees
  "Speaker 1", "Speaker 2" until they're named.
- `speakers` is optional and never made by the transcription: when the person (or the brief) names
  who talks, add it with a `node_write` edit, keeping the ids as they are.
- `events` are sounds, not words: never cut or caption them as speech. They say where music or
  laughter sits under the voice.
- Diarization can be wrong on a short reply ("Boss, …" given to the first voice): check it against
  the script before relying on who said what.

## Fixing it before it goes on screen

Transcription gets brand names, product names, people's names and numbers wrong more often than
anything else ("Kia EV9" as "Kiya EV nine", "₹1.38" as "1 38").

1. Read the transcript against the script (when there is one) and the research.
2. Fix words with `node_write` edits on the node that holds them (the Caption node, or the voice),
   `baseVersion` the `v` you read:
   edit the lines you read, the word's id with it so `old` is found once:
   `node_write({canvas, node: "n_g4k7z3pa", baseVersion: 1, edits: [{old: "w_k3f9qm2t 2.86–2.98 Kiya", new: "w_k3f9qm2t 2.86–2.98 Kia"}]})`.
   Only the lines you change are read back, each into its word (one line for one: to add or take
   out words, write the whole `content`). Change only the words, never their times or ids, and
   **read the node again just before you edit it**.
3. When the voice itself said it wrong, fix the voice-over (see `speech`) and run it again: a voice
   with captions brings new words with its new sound (a separate Caption node: run it after).

## Graphics on the words

A motion graphic on a timeline can link its words to a run of caption words and play on their
timing (`editor`, "Graphics that land on the words said"), or take a single moment from them (a
cue). A link names words by their `id` (above), copied from the word list, never counted. The
captions stay the only place the words and their times live: fix a word where it's held
(above) or in the captions, and every graphic linked to it shows the fix.

- **Linked words leave the captions while the graphic plays, on purpose**, so the same words are
  never on screen twice; they are back when it ends or is detached.
- A cue (timing only, on a part that draws no words: a box, a sticker) doesn't take words out:
  the captions still show what was said.
- Transcribing again keeps a link whose words are still there; one whose words are gone is
  flagged `LINK_WORDS_GONE` on its graphic, never dropped. Link it again, or detach it.

## Caption styles

How captions look is their **caption style**: a Library item of type `caption-style` (see
`library`), a graphic with role `caption` that draws one segment of the captions at a time, with one
or two settings. Every caption track has one, its `graphic` (below); new captions get Subtitle.

The Library's caption styles (each card's `description` and `behaviour` say more; which one for
what job, and the better pick when one doesn't fit: the `typography` skill):

- **Subtitle**: classic subtitles, the whole phrase in balanced lines on a tight plate, no word motion.
- **Karaoke**: the whole phrase on screen; each word fills with colour as it is said.
- **Highlight**: the whole phrase on screen; a coloured box, or a bar under the word, travels to each word as it is said.
- **Active word**: the whole phrase on screen; the word being said pops in the Accent, swells or switches colour.
- **Word in**: the phrase builds word by word, each arriving as it is said (rising, sharpening, bouncing, dropping).
- **Word pop**: one big word at a time, popping in on a spring as it is said.
- **Stack**: two words to a line, each rising into place as it is said, the keyword large on its own line.
- **Roll**: each phrase rolls in whole, like a slot-machine reel or the face of a cube.
- **Typewriter**: typed out letter by letter with a caret, or punched into embossing tape.
- **Keyword mark**: the keyword marked as it is said (a highlighter band or a stamp), the mark staying.
- **Reveal**: the phrase waits dimmed, under bars or cut out of a plate; each word comes through as said.
- **Decode**: each word decodes as it is said, from random glyphs or flap tiles.
- **Handwrite**: each word inks in by hand as it is said, every letter at its own slight angle.

Some styles play a small sound as they move (Typewriter, Decode, Keyword mark, Stack, Word pop, Roll). A caption track's volume is its styles' sound: 30% until set, 0 silent (`track.setVolume` on the Captions track); a style with no sound is silent whatever it is.

A flavor or brand kit that names a caption style fixes it. A team's rules for captions (where they sit, a highlight colour) can be a General
skill (`skill_search({type: "general", query: "captions"})`).

### Picking a caption style graphic

`library_search({type: "caption-style"})` lists them (or find one by its name, `query: "karaoke"`),
each with its `description` and `vibe`. `library_get` gives a style's `graphic` card (`role: "caption"`,
`inputs`: its settings with their defaults and a choice's `oneOf`, `behaviour`, `text`: its default
Text style, `usesKeywords`). Pick by the `typography` skill, then read the card.
Caption styles never appear among motion graphics (`type: "motion-graphic"`), and a motion graphic
is never a caption style.

Give the track its style in the timeline (see `editor`, "Caption style graphics") by the id the
search gave (`library_search({type: "caption-style", query: "karaoke"})`; ids differ from one
environment to another, so never reuse one from an example): on the `<captions>` line,
`graphic={{ ref: "ds://library/<its id>", inputs: { mark: "underline" } }}`, or the op
`caption.setGraphic` (`{clipId, graphic: {source: {kind: "node", ref: "ds://library/<its id>"},
values: {mark: "underline"}}}`). `library_use` of the item instead
places a graphic node holding it (role `caption`), to look at or fork; name that node as the
`ref`. Captions always have a style: `graphic={null}` is refused.

- **Settings** are the style's inputs by key (`inputs` on its card): how it moves and which
  variant (Highlight's Mark, Word in's Entrance), never a colour. `inputs` as written are all of
  them (a key left out plays its default); `inputs` left out keeps the values the track has.
  Read the card before writing them.
- **Its colour is the Text style's `accent`**: Karaoke's fill, Highlight's box, Keyword mark's band,
  Stack's keyword, Reveal's bars or plate and the word being said in Active word are all drawn in it
  (`text: { accent: "#FFFC66" }`, below).
- **Text style** is how the words look on any caption style graphic: the track's `text`, in the same
  `graphic` (see "Text style" below). Fonts, colours and size are set there, not by forking.
- The box the captions sit in (`x y w h` on `<captions>`) is the track's, the same for every style.
- Switching the track to **another** style resets every segment's variation (it held the old
  style's settings) to the track's; a segment's own other style stays.

### Text style

`graphic={{ ref, inputs, text: { … } }}` sets the look of the words on the track: Font, Weight,
Case, Size, Letter spacing, Line height, Text colour, Accent, Outline, Shadow, Plate and Align
(the keys and ranges: `editor`, "Caption style graphics"). Keys left out keep the style's own
default, then the base's.

- **Matching a brand is setting Font, Text colour and Accent on the track**, one `text` for every
  segment: `text: { font: "Inter", color: "#FFFFFF", accent: "#FF3355" }`. Never fork a style to
  change its font or colours.
- **No roles**: a word has no emphasis, spotlight or muted role. To have a style pick out words,
  give the track **keywords** (below).
- **Size is a ceiling** (12 to 400, on a 1080 by 1920 canvas; each style sets its own: 64 for most,
  Subtitle 44, Word pop 96): the size of a normal word. A segment that fits its box draws at Size, never bigger, so
  text keeps one size across the video; one that doesn't fit draws smaller. When a segment would
  draw below 90% of its Size, `doc_check` warns `CAPTION_TEXT_SHRUNK` with how many segments and a
  box height that holds them: make the box taller (`h` on `<captions>`, about the height it names)
  or lower Size, or cut long segments shorter (`caption.reflow`). A new caption track's box is
  1000 by 320 (three lines at 80).
- **Solo is a cut, not a look.** A one-word segment draws like any other; to put a word on its
  own, cut the segment (`caption.edit` split, or `caption.reflow`).
- A segment can vary it: `segments={{ "segment:w_k3f9qm2t": { text: { accent: "#FF3355" } } }}`
  changes only the keys it names.
- Switching the track to another style keeps its `text`.

### Keywords

`graphic={{ ref, inputs, keywords: ["sound", "focus"] }}` (op `caption.setGraphic` with
`keywords`) lists the words a caption style picks out: the ones it marks or sets apart (Stack's
large word, Keyword mark's mark). Most styles don't read them.

- They are the **track's** only: one list for every segment (a segment with its own style reads
  it too). At most 50 words, each 1 to 40 characters; more is refused, naming the limit.
- A word matches **ignoring case and punctuation**: `"sound"` marks "Sound," and "SOUND.". A
  keyword no word has marks nothing and warns nothing.
- With **no keywords** (or none said in a segment), a style that picks out words picks the
  longest word of each segment.
- Given, they replace the track's; `[]`, or taken out of `graphic={{ … }}` in the text, clears
  them; left out of the op, they stay. Switching the track to another style keeps them, as it
  keeps `text`.
- Pick the few words that carry the idea (a number, a name, the punch word), not one per line.

### A segment's own style

Captions show in **segments**: a phrase, a few words at a time, cut by the track's rules (at most
so many words, a long pause starts a new one). The track's style draws every segment, unless a
segment has its own:

| A segment's style | In the text (`segments` on `<captions>`) | Op `caption.setSegmentGraphic {clipId, segmentId, graphic}` |
|---|---|---|
| The track's | left out (or `{}` to say so explicitly) | `graphic: null` clears its own |
| A **variation**: the track's style with its own values | `{ inputs: { mark: "box" } }` (or `{ text: { accent: "#FF3355" } }`) | `graphic: {values: {…}}` (or `{text: {…}}`) |
| **Another style** | `{ ref: "ds://library/<its id>", inputs: {} }` | `graphic: {source: {kind: "node", ref}, values}` |

A segment's id is `segment:` and its first word's id: `segments={{ "segment:w_k3f9qm2t": { text:
{ accent: "#FF3355" } } }}`. Take it from the timeline's header: `doc_print` lists each caption
track's segments by place from 0, with their ids and words (`// segments of item_…: 0
segment:w_k3f9qm2t "Five ways to make people" · 1 …`). An id that names no segment is refused,
saying how many there are.

How the words are cut into segments: each track has its own `segmentation`, which
`caption.reflow` writes (`{clipId, policy: {maxWordsPerSegment: 3}}`, also `maxDurationMs` and
`pauseThresholdMs`; the Captions panel's "Words in a segment"). Changing the track's style
doesn't re-cut it. Use a segment's own style for the line that matters (the
punch line in Word pop, the key number in another colour), not on every segment.

What happens to a segment's style when the captions change:

| Change | Its style |
|---|---|
| A word fixed | Stays (the ids are kept) |
| The recording transcribed again (a new version of the Caption node, followed or put in its place) | Stays on the same spoken words: the track keeps the cut its segments' styles were set on, and a new word joins the segment of the word before it (a run of new words as long as a segment gets segments of its own). Reflow (`caption.reflow`) to cut the new words afresh |
| Two segments merged | The result keeps the first one's style and variation |
| A segment split | Both pieces keep its style and variation |
| The track cut into segments another way | Each new segment takes the style of the segment its first word was in |
| The track switched to another style | Variations go back to the track's; another style stays |
| A segment's words all gone (transcribed again) | Its style goes with it |

### Writing a new caption style

When nothing in the Library fits, fork the closest (`library_view` gives its `code`) or
write one, as a graphic node (`graphics-code`, "Caption styles"). In short:

- `frame.set {role: "caption"}` makes it a caption style (a fork placed from the Library has it
  already); without it the track refuses it ("isn't a caption style").
- It reads its words and their timing **only** from `useSegment()`: never a time or a word of
  its own. `null` (no segment) draws nothing.
- **Its settings are its motion** (a choice, a number), never a colour: the colour it picks words
  out in is `segment.text.accent`. The font and the base colours are the track's Text style: read
  `segment.text`, never hard-code them.
- **It lays its words out in its box** (`useVideoConfig()` is the caption box): wrapped between
  words, sized to fit, each drawn word with `data-word={id}`.
- A word's entrance **starts at that word's `start`** (captions follow speech); the base keeps
  the segment up 0.3 s after its last word for the way out.
- A caption style may lead in (`leadInMs` on a Library card; on one you write, `frame.set
  {leadInMs: 450}`): the base mounts its segment that much before its first word, but never
  before the segment before it has said its last word. Its clock starts at the mount, so its
  entrance plays from the start: before the first word after a pause, over it when speech runs
  on. Read times from `useSegment()`, never assume the lead-in's length.
- Draw words with `captionText(segment.text)`, place them with `layoutCaption(…)`, and
  declare the style's defaults with `frame.set {text}` (`graphics-code`, "Caption styles").
- A style that throws while drawing leaves its segment blank in the editor and stops a render.

Choosing well: one that suits the video's tone and stays readable on its pictures. With busy or
dark pictures, raise a shadow, use a box or a card: a style that shows the words not yet spoken
dimmed can vanish on them. Good defaults for reels: two to four words a segment, the current word
picked out, captions in the lower middle clear of the platform's buttons, never over a face.
Hindi captions in Devanagari unless the creator writes Hinglish captions in Latin script.

### The caption_style variable

A flavor's form can let the person pick the caption style: a `caption-style` variable (usually
`caption_style`) holds a caption style's ref (a Library one, `ds://library/<its id>`, or a
canvas graphic node's), and a track follows it through its graphic's `ref`. In a script:
`v.captions({ style: v.choice('caption_style', kit.node('caption_style')) })` (a choice of the
canvas's caption style graphic node), or `v.captions({ style: "ds://library/<its id>" })` for a
fixed one, with `inputs`, `text` and `keywords` as `caption.setGraphic` takes them. In the text,
a bound track prints its `ref` as the binding: keep it as printed. Binding by hand is the op
`variable.bind` with the path `graphic.source.ref`.

### Saved looks

A person's **saved look** is a `caption-style` Library item holding a base caption style, its settings
and a Text style, no code (`library_search({type: "caption-style", scope: "private"})`; `library_get` has
`look: {base, values, text, usesKeywords, baseMissing?}`). To use one, pass its ref as the style:
`v.captions({ style: "ds://library/<the look's id>" })`. The script copies the look's base, settings
and Text style onto the track (your own `inputs` and `text` win over them) and the track remembers
the look, so the editor shows its name. A form's caption style field may hold a saved look: pass
the value to `v.captions({ style })` as it is. A look whose base is gone is refused naming the look.
(`caption.setGraphic` itself takes the base as `source` and the look's ref as `look`.) Change the settings or the Text style and the track forgets
the look (leave `look` out). Keywords are never part of a look: set them on the track. If
`baseMissing` is true, the base is gone: pick another style.

To keep a caption style you wrote in the Library, only when the person asks: give them the canvas's
link to check it, then they use the node's ··· menu › Save to Library, or tell you to save it
(`library_save`, see `library`, "Adding to the Library"). You never delete one: give the person the
item's `link`.

The captions editor's own tools (`caption_*`) come with the captions editor; until then, captions
are placed and styled in the timeline (see `editor`).
