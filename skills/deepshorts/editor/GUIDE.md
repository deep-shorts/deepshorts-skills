---
name: editor
description: The timeline editor on a DeepShorts canvas - a timeline node (`<timeline name="edit" />`) read and changed with the document tools (doc_print, doc_edit, doc_check, doc_history) and doc_script for bulk edits; layers (the first track listed is on top), volume 0 to 100, a clip's box, keyframes, easing and masks, effects on pictures and videos and their keyframes (blur, colour fix, green screen), Library motion graphics; what a clip may point at; rendering it (run renders video and makes the version; outputs for a size, a scene, an MP3; @edit.video); the quality bar (in sync with the words, smooth, restrained), tracks and mixing; cutting a recording by its words with the cut tool (paces, retakes and fillers, the Cut view, changing a cut, its captions from @cut.video); a render's captions (CC, @edit.video.captions); word links, cues, segment pins and caption style graphics; cuts on beats (v.beats); references for its text and scripts. Read when a timeline is attached or you assemble or change an edit.
metadata:
  version: "54"
  taggable: "true"
---

# Video editor

In an installed copy: if a tool refuses something this guide says, see *When something is refused* in the DeepShorts skill.

A **timeline** is a document node on the canvas, `<timeline name="edit" />` in the canvas text:
the live, editable video, with scenes, tracks, clips, text, graphics and captions. A person can open it in
the editor and change anything while you work; every change lands as one revision. Only a
rendered **version** is used anywhere else; edits stay Live (a Draft) until a render. Read `canvas` first.

Every output stays editable: build the edit from the canvas's nodes (voice, captions, b-roll,
graphics, music), never from pasted links, so a regenerated node can be picked up and a person
can swap any piece.

## Start one

Add a `<timeline>` line with `canvas_edit`, in the group it belongs to, with a name and nothing
else (a script adds one with `canvas.add("code", {group, name: "edit", variant: "timeline"})`):

```text
canvas_edit({canvas: "s_k3f9qm2t", message: "Added the edit", edits: [{
  old: '  <group name="Edit" id="g_r6m2w8qa">',
  new: '  <group name="Edit" id="g_r6m2w8qa">\n    <timeline name="edit" />'}]})
```

It starts as an empty 9:16 timeline (1080 × 1920, 30 fps, one scene). `node_write` with content
on a timeline is refused: its content is its document's.

## The loop: print, edit, check, render

| Tool | Does |
|---|---|
| `doc_print(node)` | The timeline as text: a header (rev, aspect, length, background, layers, volume, the box, variables, media, each caption track's segments with their ids, diagnostics), then scenes, tracks and clips, times in seconds. Sets your read mark |
| `doc_edit(node, message, edits)` | Exact `{old, new}` edits on that text: each `old` found exactly once in the timeline as it is now. One change, one Undo |
| `doc_edit(node, message, ops)` | Operations `{name, args}` for exact values (a clip's start, a track's volume, the background: `{name: "canvas.update", args: {patch: {background: "#0E0E12"}}}`). They stand on your read mark (or `base_rev`). The ids are the print's `item_…`: an op that asks for a `clipId` takes an item's id too, and changes its clip |
| `doc_check(node, edits or ops?)` | The timeline's problems now; with edits or ops, tried and thrown away |
| `doc_history(node)` | What others changed since your last read |
| `doc_script(node, source \| script, message, params?)` | A script for bulk edits: many clips or scenes at once, as one change; your own, or a `.timeline.js` a flavor or skill ships, run by name |

1. `doc_print` the timeline.
2. Change it: text edits first (copy `old` from the print, change it); operations when you need
   an exact value. Several changes in one call land as one change.
3. `doc_check`: fix every error; read each warning.
4. Render (`run` it) when the person should see it as a version.

The text in full (elements, attributes, what an edit means): `references/timeline-text.md`.
Scripts: `references/scripts.md` (`kit.node` reads the canvas's nodes: a video, its transcript's
words to cut by, a Library caption style; `v.beats`, a song's beats to cut on).

## When it's refused

- `[STALE] Print the timeline first (doc_print), then edit it.` You never read it: print it.
- `[CHANGED] Asha changed Scene 1 · name just now.` Someone changed the same thing since your
  read. Their value is kept and nothing of yours landed: print again, then redo your change on
  top of theirs. Never undo a person's change on your own.
- `[INVALID] That text isn't in the timeline exactly once: print it again.` The text moved on (or
  your `old` is too short to be unique): print again and copy a longer `old`.
- `[INVALID] That's too many changes at once for this timeline: send them in smaller batches.` A
  big timeline takes at most 200 operations a batch; any takes at most 2000 and 256 KB.

## What a clip may point at

A clip's file is a ref: `ds://node/<nodeId>` (a node of **this canvas**; the names `doc_print`
lists under `media`) or `ds://library/<id>` (a Library item). Anything else is refused: "A
timeline uses this canvas's nodes or Library items."

- **A clip follows its node's latest version.** A new image, a re-voiced line or a new caption
  style shows in the editor and its preview at once; nothing in the document is rewritten.
- **A render pins.** It resolves each followed ref to the version it used and records them with
  the video; the same request with the same versions answers the video already made.
- **To keep a version, name it:** `kit.node('x', { version: N })` writes `ds://node/<id>@N`. A
  person does the same with **Keep this version** on a clip (a pin mark shows it) and undoes it
  with **Unpin**. Edits made before keep their `@N` refs and still work.
- **A node deleted from the board** leaves its clip in place, and the check names it. A node with
  no Ready version yet shows the clip as missing and a render refuses it.

### Choices are variables

A pick that stays the same across the whole video is a variable. Today the kit binds two: the
caption style and the background music. Make each with `v.choice(name, node)` and change it on
its node: the document holds the node's unversioned ref, so the edit follows. Anything placed at
a moment (an image, a clip, the voice-over) is a plain clip, never a variable. Use the names
`caption_style` (type `caption-style`) and `music` (type `audio`).

```js
v.music(v.choice('music', kit.node('music')))
v.captions({ style: v.choice('caption_style', kit.node('caption_style')) })
```

`caption_style` holds a caption style (a canvas graphic node holding one, or a Library one by
its `ds://library/` ref, or a person's saved look: `v.captions({ style: <that ref> })` copies its base, settings and
Text style), and the track follows it through its graphic's `ref`.

A brand logo or a font isn't a choice yet: it becomes one when the kit can bind it (later). Until
then place a logo as a plain clip, and set a font on the text or on the captions' Text style.

**In the text view**, a variable in braces is bound to it and follows its node:
`<audio src={music} />`; a caption track bound to `caption_style` prints its graphic's `ref` as
the binding (keep it as printed). A name in quotes is a plain ref that doesn't follow.

- **Detaching.** Picking another caption style for the track detaches it from its variable; its
  settings, Text style and box stay as they are.
- **Two checks.** `VARIABLE_NOT_USED` (warning): a variable no field uses and no text names, so
  a detached choice is easy to see. `TRIM_EXCEEDS_SOURCE` / `CLIP_PAST_FILE`: a swapped file that
  no longer fits (shorter than its clip plays); nothing is fixed on its own, so shorten or move
  the clip.

## Not yet

- **Frames:** there's no picture of a timeline yet. Judge it by its text and its check.

## Rendering

A timeline renders itself. `run` it (it renders `video`; another output by name, `only:
"teaser"`): the render makes the version: your edits are saved first, and the video lands in it.
Link `@edit.video` where a video is needed and `@edit.video.captions` for its words. Add outputs
with `node_write` (`outputs`) for other files (MP4 or MP3): a size, a scene, a client's values.

```text
run({canvas: "s_k3f9qm2t", target: ["n_eeeeeeee"]})
```

Named with `@script`, a run with no `only` is refused (`@edit renders by its outputs: run it
with only: "video".`).

- **A render makes the version.** Your own Draft is saved as the next version ("Saved for a render")
  and that version is rendered. The graphics its clips follow are saved first too, unless a
  clip keeps a version (`ds://node/<id>@<v>`); one with errors refuses the render ("@card has
  errors: fix them, then render @edit."). Someone else's Draft is never saved by a render: it
  renders the last version and the run's `note` says so. `version: 3` (one timeline) renders that older version as it is: the
  video goes into v3, the timeline doesn't move.
- **A render never changes its version**, and editing goes on while it renders. Only a
  second render of the same output is refused ("@edit is already being rendered: wait for it, or
  stop it."); two outputs render side by side. `run_status` shows how far it is
  ("rendering 42%"); `run_cancel` on its run stops it.
- **The same request again** (the same document, files and settings) answers the render
  already made: `reused`, "Already rendered: v2", no credits. Run with `fresh: true` only when the
  person asks for it.
- Before anything is made the render is checked, and a refusal lists every problem, each naming
  its clip ("@hook_clip: the file of @broll v2 isn't there any more."): fix them all, then run
  again. A render over 3 minutes asks for consent first; a render is at most 10 minutes.
- The run's node names its `output` and its `render` (`rd_…`).

### Outputs

Every timeline has the output `video`: an MP4 of the whole video at the timeline's size and frame
rate. Change it, or add others, with `node_write` and `outputs`: the whole map, with `node` and
nothing else (no version is made). The text view prints them on the timeline's line when there's
more than `video` as it is: `<timeline name="edit" outputs={{ teaser: { size: "720p", range: {
scene: 1 } } }} />`.

```text
node_write({canvas: "s_k3f9qm2t", node: "n_eeeeeeee", outputs: {
  video: {},
  teaser: {size: "720p", range: {scene: 1}},
  client_b: {inputs: {brand_color: "#E4572E"}}}})
```

Each setting (format mp4 or mp3, size or scale, fps 24, 30 or 60, range, captions, inputs), the names an output takes and what's refused: `references/rendering.md`. `video` can't be
removed, an output something uses can't be taken off, and changing an output's settings makes it
out of date: render it again.

### Reading and using a render

- `node_read` on the timeline lists its `outputs` (`current` when its newest ready render is of
  the newest version with its settings) and its `renders`, newest first; with `render: "rd_…"`,
  that render's file (`media`) and captions (`content`).
- Link `@edit.video` (its newest ready render, even when a newer version has none yet) where a
  video is needed: a recipe's input, a Post (`posting`), a clip in another timeline
  (`ds://node/<id>?output=video`). `@edit.video.captions` is its words; `@edit.teaser` another
  output. A timeline can't play its own render ("A timeline can't play its own render.").

**A render gives its captions too** (free, no extra step): the words of what plays, in a Caption
node's shape, read as `@edit.video.captions` (for a recipe's input or a storyboard's
`words_from`): caption clips' words where they're placed, else each recording's own transcript
mapped through its clip; a rendered video used as a clip brings its own. A recording nobody
transcribed has no words there, and the run's node `note` says so (where they come from, and
giving it words: `references/rendering.md`). Fix words where they're held (the voice or the
Caption node), never in a render's captions. The person reads them with **CC** on the player.

**Burned captions from a render's own words** (an edit over the cut's render): in `doc_script`,
a timeline's rendered output reads as a Video node does, its captions as `words`
(`kit.node('cut').outputs.video`), and its ref is what `captions` takes, so the caption lane reads
the render's captions directly (no Caption node):

```js
const cut = kit.node('cut').outputs.video
const src = v.source(cut, { durationMs: cut.durationMs, transcript: cut.words, captions: cut })
// … scenes over src, word ranges by the captions' word numbers …
v.captions({ style: v.choice('caption_style', kit.node('caption_style')) })   // the canvas's caption style, as it is
```

`graphic` is required on a new `<captions>` line, its `ref` a caption style graphic by the name
the header lists (a canvas graphic node, or a Library caption style), never a motion graphic.

Render `@cut` again after the cut changes, then the edit's script: the lane points at that render.

### Motion graphics

A motion graphic renders its own outputs the same way (`graphics`, "Looking and rendering"):
`run` it (it renders `video`), link `@card.video`. There's no render tool: a recipe with
`tool: "render"` is refused ("There's no render tool: a timeline or a graphic renders its own
outputs."). In a timeline a graphic plays as code (a `<code>` item); its render `@card.video`
plays as a `<clip>`, and `@card.still` (a PNG output) only as an `<image>` ("@card's still is a
picture: place it as a picture clip.").

## Cutting a recording by its words

A talking head, a podcast or a voice-over is cut by its words with the free **`cut`** tool: a
recipe on a timeline node, `@cut`, over the recording and its words: its Caption node (transcribe
it first with `scribe_v2`: it marks speakers and sounds, see `captions`), or a voice's own captions
(`source={@voice} words={@voice.captions}`). It hears the recording, so the
cut sounds right: you never place the cut's clips by hand for this. It takes a recording of up to 10
minutes (a render's longest); a longer one is refused.

```text
<timeline name="cut" tool="cut" source={@talk} words={@words} pace="tight" remove={[{from: 41, to: 52, why: "retake"}]} />
```

Read `references/cut.md` before placing `@cut`: its settings (`pace`, `remove`, `fillers`),
writing the `remove` list (retakes, false starts, fillers that depend on context), how the cut
plays (one scene on a `magnetic` track, ripple edits, the person's **Cut view**) and changing it.

Run `@cut` once: the run's version is the cut, saved. **After it's made, change the cut, never
re-run it**: running `cut` again replaces everything changed since, so it asks first
(NEEDS_CONFIRM: ask the person). Strike, restore or set a pause with `v.cut.strike`,
`v.cut.restore` and `v.cut.pause` in a `doc_script` (`references/cut.md`).

Render the cut once it's made, as any timeline: `run` `@cut` with `only: "video"` (never a plain
run of `@cut`, which cuts again), read as `@cut.video`; a recording that's only sound takes an
output with `format: "mp3"` (`outputs: {audio: {format: "mp3"}}`, read as `@cut.audio`). The
render's captions are the cut's words, each kept word where it plays, speakers kept. Plan captions
and the storyboard over them (`"words_from": "@cut.video.captions"`), never over `@words`; a
change to the cut shows on `@cut.video` once it's rendered again.

## Scenes follow the storyboard

Build **one timeline scene per storyboard scene**, named after it and cut where its words start
(a storyboard over `@cut.video`'s captions gives each scene's words): a person reads and changes
the edit scene by scene, and the Scenes strip, the render's `range={{"scene": n}}` and a scene's
transition all need them. Captions, music and sound effects go on the main timeline's tracks,
across the scenes. The kit does it in one script (`references/scripts.md` "One scene per
storyboard scene"); a scene is renamed with `clip.rename` (its id stands for its clip) or `name=`
on its `<scene>` line.

What the engine accepts, field by field, and the mistakes agents make with the engine's own words
for each: `references/accepted.md` (generated from the engine; never edited by hand). The checks
that read a text's box: `TEXT_OVERFLOWS` (its words take more lines than its box holds: make the
box taller or wider, or the text shorter) and `TEXT_WRAPS` (a short label wraps).

## Defaults for every edit

Unless the person or the flavor asks for something else:

- **A visual fills the frame.** A picture or clip that is a scene's visual goes in with
  `scene.media(node, { slot: 'full' })` (`<clip>` or `<image>` with no box in the text). Left
  out, a visual over a source sits in an inset box (the picture-in-picture over a talking head).
- **A visual's own sound is off** (`volume: 0` in `scene.media`, `volume={0}` in the text): what's
  heard is the voice, the music and the sound effects. A clip's sound stays only when the person
  asks or the plan says the scene plays with its own sound.
- **A voice-over is sound on its own track, never a source.** `v.source()` is for a recording
  with a picture (a talking head, `@cut.video`): given an audio file it makes it a video clip, and
  the render fails ("No video track found for …mp3"). Over a voice-over, each scene is a
  `hold` from its first word to the next scene's first word, and the voice plays whole on a Voice
  track with `v.media.insert` (`references/scripts.md` "Scenes over a voice-over").
- **A transition belongs to the scene it leaves.** `scene.transition('fade')` on scene 3 fades
  into scene 4, so the last scene has none. A storyboard scene's `transition` says how it comes
  in: set it on the scene before.
  The 17 names: `none`, `fade`, `slide`, `wipe`, `flip`, `clock-wipe`, `iris`, `whip-pan`,
  `page-turn`, `push-blur` (what a person calls "Zoom blur"), `focus-pull`, `lens-zoom`,
  `hyperspace`, `iris-close`, `venetian-blinds`, `light-leak`, `paper-tear`; any other is refused.
  Each starts at its own length and settings. Settings go over those, from a script
  (`scene.transition('whip-pan', { durationMs: 870, blur: 40 })`), the text (`transition={{ ref:
  "whip-pan", duration: 0.87, params: { blur: 40 } }}`) or `transition.update`; what each does, its
  settings and values, and how a change of type treats them: `references/transitions.md`.
  Each one that moves comes with its own sound at 40% (`sound`; `null` turns it off): it replaces
  placing a sound effect by hand at that cut. Which sound, and how to change it, trim it or turn it
  off: `references/transitions.md` "Its sound".
- **A script makes scenes once.** A new timeline's one empty scene is replaced by the first you
  make; after that the kit can't remake a scene that's already there
  (`scene-001 already has its timing`): to rebuild an edit from its plan, add a fresh timeline
  (`edit_2`) and build it there, and say the old one keeps any hand changes.
- **Captions readable on the pictures** (choosing a caption style: `captions`).

## Text before anything

Judge an edit by its text, in this order, and stop as soon as it answers the question:

1. `doc_check`: fix every error; read each warning. `COVERED` means a full-frame video or picture
   sits on a track above what should show over it: move its track below them (or give it a
   matte, if it's a cut-out). `EMPTY_FRAME` means nothing plays there, only the background:
   fill the gap or close it (on a black canvas it's `BLACK_FRAME`); while you're still placing
   each scene's picture it's expected, and an overlay meant for a transparent render can ignore it.
2. `doc_print`: scenes, order, lengths, what sits on which track (first listed on top), each
   scene's words. Does it match the script and the speech?

## The quality bar

1. **In sync and relevant.** Every scene, b-roll shot and graphic lines up with what's said at
   that moment, in timing and meaning. Place them on the words (the Caption node's word list),
   not on guessed times.
2. **Smooth.** Cuts land in the pauses between words, never inside one; one or two transition
   types per reel; eased camera moves, not jump zooms.
3. **Restrained.** One palette, one font family (the reel's style reference), graphics and
   b-roll only where they add something. The speaker or the voice stays the anchor.

## Layers

**The first track listed in a scene is the top layer**, and each track below it is drawn under
it (the same on the tracks outside every scene). Overlays (text, graphics, stickers, a cut-out)
go on tracks **above** the video's track; the full-frame video is the last picture track. A
full-frame video listed first hides everything under it, and the check says so (`COVERED`).

Three picture rows and three sound rows cover a reel, listed in this order: **Layer 2, Layer 1,
Visuals** and **Voice, Music, SFX**. Reuse a layer before adding one; at most two overlay layers
unless a scene truly needs a third. Name a layer for its place, not its content.

Text behind a person: the cut-out (the person alone, with `matte=` a Video node that's their
matte) on top, the title under it, the full video at the bottom:

```text
<scene id="sc_1" name="Hook" start={0} end={4}>
  <track name="Cut-out">
    <clip src="presenter" matte="presenter_matte" start={0} end={4} in={0} out={4} volume={0} />
  </track>
  <track name="Title">
    <text text="₹1.38 crore" start={0.5} end={4} x={90} y={420} w={900} h={260} style={{ fontSize: 140 }} />
  </track>
  <track name="Visuals">
    <clip src="presenter" start={0} end={4} in={0} out={4} volume={100} />
  </track>
</scene>
```

The cut-out is silent (`volume={0}`): the full video carries the sound.

## Volume

**Volume is 0 to 100 in the text, on every clip** (100 is the source as recorded; the header
says so). `volume={1}` is nearly silent: the check warns (`QUIET_VOICE`).

| Sound | Volume |
|---|---|
| Voice | 80 to 100 |
| Music under a voice | about 15, fading out over the last second |
| Sound effects | 30 to 50, well under the voice (see `sound-effects`) |
| A b-roll clip's own sound | 0 |

## Where a clip sits, and how it moves

A visual clip that doesn't fill the frame prints its **box**: `x y w h` in pixels (its top-left
corner, width and height), and `opacity` (0 to 1) and `rotation` (degrees) when they aren't 1
and 0. A clip with no `x y w h` fills the frame. Change the box in the text (`y={700}` to
`y={1400}`): it lands as one `clip.setTransform`. As an operation, it names the item and a moment
inside it:

```text
doc_edit({canvas: "s_k3f9qm2t", node: "n_e4t7k2vb", message: "Title lower", ops: [{name: "clip.setTransform",
  args: {itemId: "it_title", patch: {x: 90, y: 1400},
         at: {property: "transform.position", atMs: 13500, value: [90, 1400]}}}]})
```

With no keyframes on that property the patch is the clip's box; with keyframes it sets one at
`atMs`.

Keyframes print as a read-only summary, `animated="position 13.2s→17.5s, opacity 13s→13.5s"`:
each property and the span of its keyframes, on the clock the clip's `start` is in. Changing or
deleting `animated` in the text changes nothing (a `NOT_AS_WRITTEN` warning says so). Add or
change a keyframe with `keyframe.upsert`: `property` is `transform.position` (`value: [x, y]`,
the box's corner), `transform.scale` (`[sx, sy]`), `transform.rotation` or `transform.opacity`;
`atMs` is on the **timeline's** clock in milliseconds, from the video's start (inside a scene,
add the scene's start), and must fall inside the clip:

```text
doc_edit({canvas: "s_k3f9qm2t", node: "n_e4t7k2vb", message: "Title slides up", ops: [
  {name: "keyframe.upsert", args: {itemId: "it_title", property: "transform.position", atMs: 13200, value: [90, 1500]}},
  {name: "keyframe.upsert", args: {itemId: "it_title", property: "transform.position", atMs: 13800, value: [90, 1300]}}]})
```

`keyframe.move` and `keyframe.delete` move and remove them.

For a curve between keyframes (`item.setAnimation`, eases and springs) or a mask (`clip.setMask`: a
wipe, a picture in a circle), read `references/motion.md`.

## Effects

Pictures and videos take effects (35), drawn in order: Adjust for colour fixes, Soft Edge Blur under
captions, Region Blur to hide a face or a number, Magnify on a detail, Color Key for green screen,
Shine for a reveal. `effects="fx-soft linear-progressive-blur, fx-zoom magnify (off)"` on the
clip's line is read only.

- **Add**: `effect.add` `{itemId, type, params?, id?}`; your own `id` (like `fx-1a2b3c4d`) lets the
  same edit key it.
- **Change** settings, order or on/off, or **remove** one: `clip.update` `{clipId, patch:
  {effects}}`, the whole list, each effect's settings whole (a removed one's keyframes go too).
- **Keyframe**: `keyframe.upsert` on `effect.<effectId>.<setting>`, `atMs` on the video's clock.
  Moving effects (Shine, Wave, Noise…) arrive with two keyframes; a trim doesn't move them.
- **One or two per clip, one look across a piece.** Duotone or Thermal Vision after a colour fix
  removes it.

Read `references/effects.md` before adding one: the 35, their settings, examples, what stacks badly.

## Code or editor

People never edit code: they change a video in the editor or ask you. You build it so that
works, in the editor first:

- **Build in the editor by default.** Footage and pictures on the main track, each text beat its own
  graphic on an overlay track, decoration as shape clips, whole moves as keyframes. One code
  graphic for a whole video only for a short piece whose parts nobody would retime on their own (a
  logo sting, under about 10 s).
- **A whole move is keyframes; parts moving on their own are code.** A slide in, zoom, pan, fade,
  spin or wipe of a whole clip is keyframes on it (or on its mask). Letters, words, rows or copies
  moving on their own, motion built from the text's measurements, a blur or melt on text, and
  timing to the voice's words are a graphic's code. A blur, glow or colour change on a picture or
  video is an effect on its clip ("Effects").
- **Decoration that ignores the text's shape is the editor's.** A panel, card, bar, frame, tint or
  background gradient is a shape clip (or the canvas background, or a text clip's box) on its own
  track, never drawn inside a graphic. Decoration drawn from the text's shape (a marker behind a
  phrase, a band on a row) belongs to the graphic, as a layer.
- **Colours are layers, not inputs.** Change a graphic's colour on its layer (`set={{Band: {box:
  {fill: "#D97757"}}}}`, its words' colour in `typography`); an on/off decoration is a layer you
  hide.
- **No exit, no background, no camera move inside a graphic.** A clip fade or a transition makes it
  leave; a pan or zoom over a graphic is keyframes on its clip.

## Motion graphics from the Library

There are no templates. A title, a highlight or a changing word is a Library motion graphic: find
it with `library_search` (`type: "motion-graphic"`, see `library`), read its card with `library_get`, and place it with `<code>` and
its Library address. **A Library element's words are its layers**, set by name in `set`, unless
its card lists a text input; its inputs are what no layer shows (a Style, a Speed). The card's
`layers` names them (`{name, kind, about}`; what each kind takes: `graphics`, "Elements"), and a placed clip prints them, read only, as `elements`. Text
in has one layer, `Text`, and a Style choice `look`:

```text
<track name="Layer 1">
  <code ref="ds://library/li_33dmt209" inputs={{ look: "pop" }} set={{ Text: { text: "Launch day." } }} start={1} end={4} />
</track>
```

`doc_print` then shows the clip with `min={1}` and `elements="Text"`, both read only, beside its
`inputs`, its `defaults` and its `set`.

Word swap has three: its fixed words `Opening`, the list that changes `Words` (rows of
`{ word }`), and what follows each word, `Ending`:

```text
<code ref="ds://library/li_c4fy3v6p" set={{ Opening: { text: "Built for" }, Words: { items: [{ word: "creators" }, { word: "teams" }] }, Ending: { text: "." } }} start={1} end={5} />
```

Names are as written, capitals included. A name the graphic has no layer for, an input it
doesn't declare, and a Style written by its label are refused, naming the right ones:

- `set={{ text: … }}`: "@Text in: this graphic has no element "text". Its elements: "Text"…"
- `inputs={{ text: … }}`: "@Text in: this graphic has no input "text". Its inputs: look (Style)… Its words are its elements: set={{ Text: { text: "…" } }}."
- `inputs={{ look: "Soft blur" }}`: "@Text in: "Soft blur" isn't an option for look (Style). Use one of: "rise" (Rise), "soft_blur" (Soft blur)…". A choice takes its value, never its label.

A graphic clip's `inputs` are its values by name (left out, unchanged; a key `null`, unset);
`defaults` (read only) lists what the graphic declares that the clip doesn't set, and plays; `set`
changes one of its elements: its words (`{ text }`), type (`typography`), box (`box: { fill }`), a
list's rows (`items`), or hides it (`hidden: true`).
A graphic whose card does list a text input shows it in an element: set those words through the
input, never by writing over the element (`PART_FROM_INPUT`: "@Omni Flash card: model's text comes
from the input `model`. Set the input instead (values.model)…"). Several clips may play one
graphic, each with its own inputs and words. A video or sound input may be a clip,
`{ src: "talk", start: 12.4, end: 18 }`, in seconds.

An element with no `x y w h` lands at its natural size, centred (scaled down to fit when it is
bigger than the video); any `x y w h` you write goes over that box. A graphic with a shortest
length prints a read-only `min={seconds}` on its clip (Word swap's is 2 s).

An `end` that would make the clip shorter than `min` lands at the minimum. Splitting it into a
piece under the minimum is refused ("Each piece would be shorter than this graphic's shortest
length (2 s)."), and so is placing it into a scene shorter than its minimum ("This graphic needs
at least 2 s, and this scene is 1 s long. Lengthen the scene, or place it outside the scenes.").
When it plays for less than its minimum, `doc_check` warns `GRAPHIC_TOO_SHORT`, naming the cause:
"…its scene ends first" (lengthen the scene or move the clip), "…the video ends first" (move it
earlier or lengthen the video), or "@{name} is {length} s long but needs at least {min} s" (after
a swap: lengthen the clip).

`<template>` is refused.

Captions go on top, made from a Caption node of the canvas (see `captions`), in the lower
middle clear of the platform's buttons.

## Graphics that land on the words said

A graphic can follow the voice: link its text layer, or a row of its list, to a run of words in
the captions, and it plays on their timing. Text in brings each word in as it is said, Word swap
changes to each row's word as it is said, Highlight lights its phrase as the phrase is said. Link
when the person wants a graphic in sync with the voice ("land each word as I say it"); place it
unlinked, with plain times, when it only needs to sit near the words.

1. Read the words with their ids: `node_read` on the Caption node the captions play. Each word has
   its `id` (`w_k3f9qm2t`; an older transcript's are `t0`, `t1`…): copy it, never count places.
   It stays the word's through fixes and new transcripts (`captions`, "Word ids").
2. `doc_print` the timeline: the captions' line is `<captions id="item_…" …>`. That id names the
   captions in a link.
3. Write the link in the graphic's `set`, the first and last word of the run (the same id twice
   for one word):
   - a text layer: `set={{ Phrase: { link: { caption: "item_…", words: ["w_7hd2xa9c", "w_q4nz8r2e"] } } }}`
     (Highlight's `Phrase`, Text in's `Text`);
   - a list row: its `at`, `Words: { items: [{ word: "reels", at: { caption: "item_…", words: ["w_c2m9r4ze", "w_c2m9r4ze"], own: true } }, { word: "videos", at: { caption: "item_…", words: ["w_x8k3n7qa", "w_x8k3n7qa"], own: true } }] }`.
     A row's link is **timing only**: write `own: true` on it. The row keeps its own word and
     changes to it as the linked word is said (a swap shows other words than were said: "reels"
     while the voice says "short videos"). `items` replaces every row: write them all, the ones
     you don't link too.
4. Leave out `fromMs` and `toMs`: they are filled from the Caption node when the edit lands, and
   `doc_print` shows them read only afterwards (written ones change nothing, `NOT_AS_WRITTEN`).

A linked text layer shows the caption's words. When the screen should show other words than were
said, keep them with `own: true` on the link: `{ caption: "item_…", words: ["w_7hd2xa9c",
"w_q4nz8r2e"], own: true }` plays the layer's own words on the run's timing.

**A linked graphic follows its words.** It goes on a track outside the scenes, starts its lead-in
before the first word (the graphic's `leadInMs`, on its card from `library_get`; 0.6 s when it has
none) so each word is fully in as it is said, ends 0.4 s after
the last, and moves when the words move. Its `start` and `end` aren't yours to change: the ones
you write come back `NOT_AS_WRITTEN`, by design (it follows its words: don't fight it), and a move
or a trim is refused ("This graphic follows its words. Detach it from captions to move it
freely."). To time it by hand, **Detach** it first: the op
`code.detachWords` (`{clipId}`, the graphic's item id) turns each link into the words it showed and
each row's link into a plain `at` in seconds, and the graphic stays where it is.

**Linked words leave the captions while the graphic plays, on purpose**: the same words are never
on screen twice, and they come back when the graphic ends or is detached. To show both, add a
graphic that isn't linked.

The same as operations, for exact values: `code.linkWords` (`{clipId, target: {part: "Phrase"}`,
or `{part: "Words", row: 0, field: "at"}`, `link: {caption, words}}`, with `own: true` for a row),
`code.setLinkOwn`
(`{clipId, target, own}`) and `code.detachWords` (`{clipId}`).

| Problem | Means | Do |
|---|---|---|
| `LINK_WORDS_GONE` | A link's first or last word is no longer in its captions (transcribed again, hidden): the graphic plays its own words | Link it to words that are there, or detach it |
| `LINK_CAPTION_GONE` | The captions a link names were deleted | Link it to the captions there are, or detach it |
| `LINK_NOT_FILLED` | The link landed as written, but its words' times couldn't be filled (the warning says why) | Fix what it names, then write the link again |
| Refused: "…isn't a word link…" | A `link` or a row's `at` that isn't `{ caption, words: [first, last] }` (or `{ caption, segment }`) | Write it in that form; `own` is `true` or left out |

### Cues and segments

A graphic can also take its timing from the words without showing them (graphics skill, "Cues"
and "A whole segment"):

- **A cue** is a link on a part that draws no words (a box, a shape, an image: a named part the
  code reads with `useWords`). Write it like a layer's link, timing only:
  `set={{ Badge: { link: { caption: "item_…", words: ["w_q4nz8r2e", "w_q4nz8r2e"], own: true } } }}`
  (or `code.linkWords` with `target: {part: "Badge"}`; on a part that draws no words `own` is
  set for you).
- **A segment link** names a whole caption segment instead of a run:
  `{ caption: "item_…", segment: "segment:w_q4nz8r2e" }` (its words are filled in). A segment's
  id is `segment:` and its first word's id; it follows the segment through fixes, merges (the
  merged segment) and splits (the first piece). **Take the id from the header**: `doc_print` lists
  each caption track's segments, read only, by place from 0 with their ids and words
  (`// segments of item_…: 0 segment:w_q4nz8r2e "Five ways to make people" · 1 …`).
- **A pinned segment** is the segment a graphic that calls `useSegment()` reads: on its `<code>`
  line `segment={{ caption: "item_…", segment: "segment:w_q4nz8r2e" }}`, `{null}` to unpin. By
  its place, the op: `code.pinSegment` (`{clipId, caption: "item_…", segment: 2}`, counting from
  0, so `2` is the third segment; the segment's id is what's stored; `segment: null` unpins).
  Unpinned, such a graphic reads the segment it overlaps most. A pin whose captions or words are
  gone is named by the check (`LINK_CAPTION_GONE`, `LINK_WORDS_GONE`), as a link is.

What each one does to the clip and the captions:

| On the graphic clip | The clip | The captions |
|---|---|---|
| A text layer or list row linked | Follows its words (lead-in before, 0.4 s after); moves when they move; hand moves refused | Those words leave the captions while it plays |
| A cue | Stays where you placed it; dragging the word re-times the moment only | Keep the words |
| A pinned segment | Spans its segment, on a track outside the scenes, and follows it like a linked clip | Keep the words |
| A segment it only overlaps (no pin) | Stays where you placed it | Keep the words |

Place a cued clip over its moment: a cue whose word falls outside the clip never happens on
screen. `code.detachWords` frees a clip of all of these: links become plain words and times, the
pin goes, and the clip stays where it is.

## Captions follow their recording

Captions placed over the recording their words came from **follow it**: moved, trimmed, split or
sped up, they keep to its words (`<track name="Captions" follow="voice">`), and their own timing
is refused ("These captions follow their source"): move or trim the recording instead. Following
another recording, their own timing (`follow={null}`), older edits and `CAPTION_SOURCE_GONE`:
`references/caption-graphics.md`, "Captions follow their recording".

## Caption style graphics

Every caption track is drawn by a **caption style graphic** (choosing one: `captions`, "Caption
styles"), one segment at a time in the captions' box: `graphic={{ ref, inputs }}` on the
`<captions>` line (always there; `{null}` is refused), and a segment's own variation or style in
`segments={{ "<segment id>": { ref?, inputs? } }}`, by the ids the header lists
(`// segments of item_…`). The ops `caption.setGraphic`, `caption.setSegmentGraphic`,
`caption.setLayout` (the box, `{clipId, layout: {x, y, width, height}}`, in pixels) and
`caption.reflow` (the track's segmentation; a new style doesn't re-cut it). In full, with what is
refused and what the check says: `references/caption-graphics.md`.

## Common edits

| The person asks | Do |
|---|---|
| "Cut the intro", "drop the part about X" (talking head) | On a cut: `v.cut.strike(words, from, to)` in a `doc_script`. Not cut yet: the `cut` tool with those words in `remove` (`asked`) |
| "Tighter" | A pace (`tight`, then `fast`) on a cut not changed by hand yet; else `v.cut.pause` on the long pauses. Never cut words on your own |
| "Swap the music" | Place another music node (see `music-and-sound`, `library`), point the Music clip at it. Cuts made on the old song's beats don't move: cut the video again (`references/scripts.md`, "Cutting on the music's beats") |
| "Bigger title", "brand colours" | Change the graphic's values, not its code, where the timeline allows |
| "B-roll here" | A clip or image on Layer 1 over the words it illustrates |
| "Land each word as I say it", "in sync with the voice" | Link the graphic's words to the caption words (above) |
| "Pop the badge when I say 'free'" | A cue: link the graphic's named part to that word, timing only ("Cues and segments") |
| "Make this line stand out" (captions) | That segment's own variation or style (`segments`, "Caption style graphics") |

After a person edits by hand, print again before you change anything: their changes are kept,
and yours go on top. Never quietly undo one.
