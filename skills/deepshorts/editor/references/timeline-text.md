# The timeline as text

Part of the `editor` skill: what `doc_print` prints for a timeline and what `doc_edit`'s `edits`
change. It works like the canvas's text view: copy `old` from the print, change it, send
`{old, new}` edits; each `old` must be in the timeline exactly once as it is now.

```text
// edit: edit · rev 4 · 9:16 · 0:03 · pending 0 · background #141213
// variables: none
// media: hero image · presenter video 0:03 · voice audio 0:04
<timeline aspect="9:16">
  <scene id="scene_41546db45e75b8e6" name="Scene 1" start={0} end={3}>
    <track name="Text" id="track-text">
      <text id="it_t" name="Title" text="Hello world" start={0.5} end={2} x={90} y={1400} w={900} h={200} animated="position 0.6s→1.2s, opacity 0.5s→0.8s" style={{ background: null, color: "#ffffff", fontFamily: "Inter", fontSize: 64, fontWeight: 700, letterSpacing: 0, lineHeight: 1.2, stroke: { color: "#000000", width: 0 }, textAlign: "center" }} />
    </track>
    <track name="Visuals" id="track-visuals">
      <clip id="it_v" name="Presenter" src="presenter" start={0} end={3} in={0} out={3} volume={100} />
    </track>
  </scene>
  <track name="Captions" id="track-captions" />
  <track name="Music" id="track-music">
    <audio id="it_m" name="Bed" src="calm-pulse" start={0} end={3} in={0} out={3} volume={15} />
  </track>
  <track name="SFX" id="track-sfx" />
</timeline>
```

The title is on top of the video (its track is listed first); the video fills the frame, so it
prints no box.

How to read every print:

- **Times** are seconds. Inside a scene, `start` and `end` count from the scene's start; `in` and
  `out` are on the source.
- **A track outside every scene** runs over them all, so a text or a graphic there can cross a
  cut; its times count from the video's start.
- **Layers:** the first track listed is on top. A track's `id` is the `trackId` its operations
  take; it can't change, and a new track's line has none.
- **Volume** is 0 to 100 on every clip (100 is the source as recorded).
- **Box:** `x y w h` in pixels, shown when a visual clip doesn't fill the frame; `animated` lists
  its keyframes, which change only with keyframe ops.
- **Background:** the operation `canvas.update {patch: {background}}` changes it; a scene's own
  `background="…"`, a colour or gradient, fills the frame behind its clips, `{null}` takes it
  off.
- **A graphic's inputs** (`<code>`) are its values by name (a video or sound may be a piece, {src, start, end} in seconds): left out, unchanged; a key null, unset; inputs={{}} unsets all. defaults, read only, are what it declares and doesn't set; set changes one of its elements, by the names elements lists (read only): a Library element's words are its elements, set={{ Text: { text: "…" } }}. min, read only, is its shortest length: an end that would make it shorter lands at it.
- **A caption style graphic** draws its captions one segment at a time: graphic={{ ref, inputs, text, keywords, look }} on <captions>, always (look is the saved look it was picked from, shown by its name; any change to inputs or text drops it; text is the Text style: font, weight, case, size, letterSpacing, lineHeight, color, accent, outline, shadow, plate, align; given, it replaces the track's, {} clears it). segments gives a segment its own, by its id: { inputs, text } varies the track's, { ref, inputs } is another style, {} the track's, null clears it. segment={{ caption, segment }} on a graphic is the caption segment it reads and follows (the captions' id, the segment's id), {null} unpins it.
- **Problems** are the answer's `diagnostics`, not a header line. A print of a scene or of
  seconds lists only the problems of what it shows, and a `MORE` line counting the rest
  (`doc_check` lists them all). Words every problem of a kind ends with come once, in `rules`
  by its code: read each of those problems with its rule. A problem on no clip (an empty or a
  black frame) is in every part's list.

## Elements

| Element | Is |
|---|---|
| `<timeline aspect>` | The video |
| `<scene id name start end>` | A scene, with its own tracks; its window on a source (`in`, `out`) when it cuts one; `background="#112233"` (a colour or gradient, printed when set) fills the frame behind its clips, over the canvas's background, `{null}` takes it off |
| `<track name id>` | A row: inside a scene, or outside every scene (it runs over them all). `id` is the `trackId` its operations take (`track.setVolume {trackId, volume}`): keep it as printed; a new track's line has none and gets one when it's made. A captions track's line also shows `follow` (below) |
| `<clip src>` | A video clip |
| `<image src>` | An image |
| `<audio src>` | A sound: voice, music, an effect |
| `<text text>` | Words on screen |
| `<shape>` | A shape |
| `<code ref inputs defaults elements set segment>` | A motion graphic: a Code node of the canvas by its **name** (`ref="title_card"`, a Library one placed with `library_use` too), or a Library one straight from the Library (`ds://library/li_…`), such as Text in, Word swap or Highlight. It's `ref`, never `src`. `inputs` its values by name; `defaults` (read only) what the graphic declares and this clip doesn't set, which is what it plays for those; `elements` (read only) its layers' names, what `set` takes (a Library element's words are its layers: `set={{ Text: { text: "…" } }}`); `min` (read only) its shortest length; `segment={{ caption: "item_…", segment: "segment:w_…" }}` the caption segment a graphic that calls `useSegment()` is pinned to (`{null}` unpins; see the skill, "Cues and segments") |
| `<captions src graphic segments x y w h>` | Captions from a Caption node; `x y w h` is the box they sit in (always printed), moved like the editor's caption box. `graphic={{ ref, inputs }}` the caption style graphic drawing them (always printed), `segments` a segment's own style by its id (printed when set) (see the skill, "Caption style graphics"). Its `id` is what a graphic's word link names, with the words' ids from the Caption node: `set={{ Phrase: { link: { caption: "item_…", words: ["w_7hd2xa9c", "w_q4nz8r2e"] } } }}`, a row's `at: { caption, words, own: true }` (timing only: the row keeps its own word), a cue on a part that draws no words, or a whole segment `{ caption, segment: "segment:w_…" }` (see the skill, "Graphics that land on the words said"); `fromMs` and `toMs` on a link are read only |

`src` is a file by its **name** in the header's `media` line: a node of this canvas (`hero`, or
`hero_v1` for an older version) or a Library item the timeline already uses.
Another timeline's render is a file too: its output's newest ready render, stored as
`ds://node/<id>?output=video` (kept on one version: `ds://node/<id>@3?output=video`). A timeline
never plays its own render, nor two timelines each other's ("A timeline can't play its own
render."). A motion graphic's render is one too (`ds://node/<id>?output=video` in a `<clip>`); its
still (`?output=still`, a PNG) goes only in an `<image>`.

## Attributes

`id`, `name`, `src`, `start`, `end`, `in`, `out`, `volume`, `style`, `set` (overrides), `text=` on
text, `matte` (a Video node that cuts the clip out), and on a visual clip `x`, `y`, `w`, `h`,
`opacity`, `rotation` and `animated`.

| Attribute | Is |
|---|---|
| `start`, `end`, `in`, `out` | **Seconds**: inside a scene from the scene's start; on a track outside every scene from the video's start; `in` and `out` on the source |
| `volume` | **0 to 100** on every clip (100 is the source as recorded): a voice 80 to 100, music under it about 15, effects 50 to 80, a b-roll's own sound 0 |
| `x`, `y`, `w`, `h` | The clip's box in pixels: its top-left corner, width and height. Printed only when it doesn't fill the frame; a clip without them fills it. On `<captions>`, the box the captions sit in, always printed: keep it low and clear of the face |
| `opacity`, `rotation` | 0 to 1, and degrees. Printed only when they aren't 1 and 0 |
| `style` on `<text>` | `color`, `fontFamily`, `fontSize` (px), `fontWeight` (100 to 1000), `letterSpacing`, `lineHeight`, `textAlign` (`left`, `center`, `right`), `stroke` (the outline: `{ width, color }`, width 0 for none) and `background` (the box: `{ color, paddingX, cornerRadius }` in px, or `null` for none). A box is an object, never a bare colour: `background: { color: "#F2CB6B", paddingX: 24, cornerRadius: 12 }`; sides left out get 24 and 12. Anything else is refused, naming the clip |
| `follow` on a captions `<track>` | The recording the captions follow, by its name in the header's media list (`follow="voice"`): set by default when they or their recording are placed (older captions only when already on its places); written, the track follows it. `follow={null}`: their own timing, kept off (also on a new track's line). Not printed when they follow nothing. Only a captions track takes it |
| `graphic` on `<captions>` | The caption style that draws them, its settings and Text style: `graphic={{ ref: "subtitle", inputs: {…}, text: {…} }}`, `ref` a caption style graphic by its name in the header's media list. Required on a new line; never `{null}` (`references/caption-graphics.md`) |
| `animated` | **Read only**: what is keyframed and when, on the clock `start` is in (`"position 13.2s→17.5s, opacity 13s→13.5s"`). Keyframes change with `keyframe.upsert`, `keyframe.move` and `keyframe.delete` (the `editor` skill) |

The header carries the title (the node's name), `rev`, the aspect, the length, `pending`, the
background, then `variables`, `media` and each caption track's segments (read only: by place
from 0, the id a pin or a segment's style takes, and its words); a graphic's inputs, captions'
styles and effects add a line on how they read when the timeline has them. Objects (`style`, `set`) print their keys in A to Z
order, always the same, so an `old` copied from one print matches the next.

## What an edit means

- A line with no `id` is new; a line that's gone is deleted; a changed `id` is a replacement.
- `set` holds an item's overrides: a dropped key stays, `null` clears it. An element that shows an
  input is changed through the input, not `set` (`PART_FROM_INPUT`).
- `inputs` on `<code>` works like `set`: left out, or a key left out, nothing changes; a key
  written `null` is unset (it plays its default); `inputs={{}}` unsets them all. A video or sound
  input may be a piece, `{ src: "talk", start: 12.4, end: 18 }` in seconds; a file's name becomes
  that file only for a file input or a piece's `src` (a word stays a word). Changing `defaults`
  is refused: set the input in `inputs`. A piece past its file's end is `CLIP_PAST_FILE`, and a
  render refuses it.
- A changed `x`, `y`, `w`, `h`, `opacity` or `rotation` is one `clip.setTransform`; a size is sent
  with both sides as written.
- `animated` is never an edit: changing or deleting it changes nothing (`NOT_AS_WRITTEN`).
- `<template>` is refused: write `<code ref="ds://library/li_…" inputs={{ … }} />` with the Library
  graphic's address.
- Captions print only `src`, `graphic`, the box and, when set, `segments`, so a person's
  hand-placed caption blocks don't print and aren't lost. Captions on a new line name their style
  in the same line: `graphic={{ ref: "subtitle" }}`.
- Removing items answers how many went ("removed 3 items", "removed 1 scene"), including what
  followed: check it's what you meant.

## Checks after an edit

| Code | Means | Do |
|---|---|---|
| `NOT_AS_WRITTEN` | A value landed other than as written, or the line is no longer there | Print again and look at that line |
| `SCENE_HEAD_CUT` | Moving a scene's `start` with its `end` kept cut its head, and what's in it moved too | Change the `end` of the scene before it instead |
| `COVERED` | An opaque full-frame video or picture is on a track above items it hides for their whole time ("@Presenter covers everything under it from 13.00s to 18.00s") | Move its track below what should show over it; a cut-out needs its `matte` |
| `QUIET_VOICE` | A voice at volume 2 or less: written as if volume were 0 to 1 | Write it 0 to 100: 80 to 100 for a voice |
| `HARD_TO_READ` | A text straight on the video or a picture with no box and no outline, or smaller than 3% of the frame's short side (32 px on 1080) | Give it a box (`background`) or an outline (`stroke`); make it bigger (64 px or more on 1080 reads well on a phone) |
| `SAFE_ZONE` | On a vertical video, a text or captions box sits under what Reels, Shorts and similar apps draw: the top bar, the caption and account lines at the bottom, the sides, the buttons on the right. Captions of one track in one box are one warning. It ends with the clear area in pixels ("Inside: x 65–1015, y 250–1470, and x up to 885 below y 883.") | Optional: if the video is for those apps, move the box inside that area; if it isn't clear, ask once (the guide's "Text before anything") |
| `LINK_WORDS_GONE` | A graphic's word link names words that are no longer in its captions (transcribed again, hidden) | Link it to words that are there, or detach it (`code.detachWords`) |
| `LINK_CAPTION_GONE` | A graphic's word link names captions that were deleted | Link it to the captions there are, or detach it |
| `CAPTION_TEXT_SHRUNK` | Segments of captions drawn by a caption style don't fit the caption box at their Size and draw smaller (below 90%); the warning names a box height that holds them | Make the box taller (`h`, about the height named), lower Size, or cut the segments shorter (`caption.reflow`) |
| `CAPTION_SOURCE_GONE` | The recording a captions track follows was deleted from the timeline: the captions stayed where they were, and follow it again once it's back | Put the recording back, follow another one (`follow="…"` on the track's line), or give them their own timing (`follow={null}`) |
| `CAPTION_NOT_FOLLOWING` (info) | Captions came from a recording on the timeline but don't follow it (placed before following was on by default, and set apart from it) | Write `follow="<its name>"` on the track's line if they should sit on the recording; leave them if the offset is meant, or write `follow={null}` to say so |
| `CAPTION_STYLE_BROKEN` | The captions' caption style graphic, or a segment's, can't be drawn: the Library item is gone, the node was deleted, has no ready version or doesn't compile, or it isn't a caption style | Pick another style, or fix the node |
| `LINK_NOT_FILLED` | A graphic's word link landed as written, but its words' times couldn't be filled (the warning says why) | Fix what it names, then write the link again |

Use `doc_check` with the same edits first when the change is large: it answers what would happen
and lands nothing.
