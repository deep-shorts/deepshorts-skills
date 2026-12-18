# Caption style graphics in the timeline

Part of the `editor` skill (choosing a style: the `captions` skill, "Caption styles"). Also: how
captions follow their recording (the last section).

Every caption track is drawn by a **caption style graphic** (choosing one: `captions`, "Caption
styles"): it draws one segment at a time in the captions' box. On the `<captions>` line:

```text
<captions id="item_c4p7w2ka" src="voice_words" graphic={{ inputs: { mark: "underline" }, ref: "Highlight", text: { accent: "#FFFC66" } }} segments={{ "segment:w_q4nz8r2e": { text: { accent: "#FF3355" } }, "segment:w_m8d3k6xa": { inputs: {}, ref: "Word pop" } }} x={40} y={1380} w={1000} h={218} />
```

- `graphic={{ ref, inputs, text }}`: the track's style, its settings and its Text style (below). `ref` is the style's name in
  the header's `media`, or its address (`ds://library/li_…`, a canvas graphic node
  `ds://node/n_…`). `inputs` as written are all its settings (a key left out plays its default);
  left out, the same style keeps its values. Captions always have one: `graphic={null}` is
  refused.
- `segments={{ "<segment id>": … }}`: a segment's own: `{ inputs }` a variation of the track's
  style, `{ text }` a variation of its Text style, `{ ref, inputs }` another style, `{}` the track's (explicitly), `null` clears it. A
  segment left out is unchanged. The ids are the header's (`// segments of item_…`); an id that
  names no segment is refused, saying how many there are. A piece of a split segment shows the
  style it inherited (its `ref`, `inputs` and `text`) though nothing is stored on it: change only
  its `text` there and it keeps that style; `{ text }` alone is the track's style with that text.
- **Text style**, `text: { … }` on `graphic` (and `{ text }` in a segment, which changes only the
  keys it names; an `outline: { width }` keeps the track's outline colour). Twelve keys, a key left
  out keeps the style's default, then the base's:

  | Key | Values (base default) |
  |---|---|
  | `font` | a family name, up to 64 characters (Montserrat) |
  | `weight` | 100 to 900 in steps of 100 (800) |
  | `case` | `none`, `upper`, `lower` (none) |
  | `size` | 12 to 400 px on the 1080 by 1920 canvas, a ceiling: words draw at it, smaller only when they don't fit the box (the style's own: 64 for most, Subtitle 44, Word pop 96) |
  | `letterSpacing` | -0.1 to 0.5 em (0) |
  | `lineHeight` | 0.8 to 2.5 (1.2) |
  | `color` | `#RRGGBB` or `#RRGGBBAA` (#FFFFFF) |
  | `accent` | the same (#FACC15) |
  | `outline` | `{ color, width }`, width 0 to 20 px (#000000, 0) |
  | `shadow` | `{ kind: none/soft/glow/extrude, color }` (soft, #000000) |
  | `plate` | `{ kind: none/phrase/line, color, radius }`, radius 0 to 0.5 em, a share of the font size (none, #000000, 0.25) |
  | `align` | `center`, `left` (center) |

  A key or value outside this is refused, naming the key (`text: { case: "title" }`). Switching
  the track's style keeps its `text`. Solo is only a cut: there is no one-word look.
- **Keywords**, `keywords: ["sound", "focus"]` on `graphic` (the track's only): the words a style
  picks out (Stack, Keyword mark), matched ignoring case and punctuation. At most 50, each 1 to
  40 characters, else refused naming the limit. Taken out of `graphic`, they clear; switching the
  track's style keeps them. With none, a style that picks out words takes each segment's longest;
  with a list, a segment with none of them picks nothing (a style reads `segment.hasKeywords`).
- **Segments in a row**: a segment that starts within 0.3 s of the one before (`segment.follows`)
  cuts straight in, fully shown, and the one before it skips its exit (`segment.followed`); after a
  pause each plays its style's entrance and exit.
- **No roles**: a word has no emphasis, spotlight or muted role; keywords pick words out.
- **The box**: `x y w h` on `<captions>`, the op `caption.setLayout` (`{clipId, layout: {x, y,
  width, height}}`, in pixels, any of them); the same box for every style.
- **How the words are cut into segments**: each track is cut by its own `segmentation`, which the
  reflow writes: `caption.reflow` (`{clipId, policy: {maxWordsPerSegment: 3}}`, also
  `maxDurationMs`, `pauseThresholdMs`). Changing the track's style doesn't re-cut it. Once a segment has its own style, the track keeps that cut through a
  new transcript (a new word joins the segment before it); reflow to cut the words afresh.
- The ops: `caption.setGraphic` (`{clipId, graphic: {source: {kind: "node", ref}, values}}`)
  and `caption.setSegmentGraphic` (`{clipId, segmentId, graphic: {source?, values?} | null}`).
- `caption.setGraphic` and `caption.setSegmentGraphic` take `text` beside `values`;
  `caption.setGraphic` takes `keywords` too (given, they replace the track's; `[]` clears; left
  out, they stay).
- **Switching the track to another style** resets every segment's variation (it held the old
  style's settings) to the track's; a segment's own other style stays.
- **New captions name their style**: a new `<captions>` line needs `graphic={{ ref: … }}`
  (`graphic={{ ref: "subtitle" }}` for plain captions); the op `caption.addTrack` takes `graphic`
  (left out, the Library's Subtitle).
- The `caption_style` variable (type `caption-style`) holds a caption style's ref; a track follows
  it through `graphic.source.ref` (`variable.bind` with that path; `v.choice` in a script).
- Refused: a graphic that isn't a caption style (a motion graphic, a node without role
  `caption`): "… isn't a caption style."; a setting the style doesn't have, naming the ones it has;
  a variation on captions with no graphic ("These captions have no caption style to vary").
- `CAPTION_TEXT_SHRUNK` (warning): "2 segments of @Captions (item_…) don't fit the box at Size 80
  and draw smaller (down to 71%). Make the box taller (about h=410) or lower Size." Size is a
  ceiling, so a box too short for the longer segments shows them smaller than the rest. Estimated
  from the size (no fonts on the server): act on it by making the box taller (`h`), lowering Size,
  or cutting segments shorter (`caption.reflow`). A style that shows a word at a time (Word pop,
  Stack) is checked word by word. A new caption track's box is 1000 by 320.
- `CAPTION_STYLE_BROKEN` (warning) names captions whose style, or a segment's, can't be drawn and
  why: the Library item is gone, the node was deleted, has no ready version or doesn't compile, or
  it isn't a caption style. Pick another or fix the node. A style that fails while playing leaves
  only its segment blank in the editor, and stops a render (naming the style and the segment).

In a `doc_script` the same is `v.op("caption.setGraphic", {…})`, `v.op("caption.setSegmentGraphic",
{…})` and `v.op("code.pinSegment", {…})`: a script gets the captions' words, so clearing a
segment's style and pinning by place work there as in `doc_edit`, and `kit.node` of a Caption
node gives each word its `id`.

## Captions follow their recording

Captions placed while the recording their words were transcribed from plays on the timeline
**follow it by default**, and so do captions placed first, once that recording is placed: their
track holds one piece per place it plays and keeps to its words when it's moved, trimmed, split or
sped up. The captions track's line says so: `<track name="Captions" id="…" follow="voice">` (the
recording's name from the header's media list). While it follows, the captions' own timing can't be
changed (refused: "These captions follow their source"); move or trim the recording instead.

| You want | Write on the captions track's line | Or the op |
|---|---|---|
| Them to follow another recording | `follow="voice_v2"` | `caption.syncSource {trackId, source}` |
| Their own timing (a deliberate offset, captions over b-roll) | `follow={null}`: stays off, even when the recording is placed again | `caption.syncSource {trackId, source: null}` |
| New captions that never follow | `follow={null}` on the new track's line | `caption.addTrack {…, source: null}` |

Captions placed before this (an older edit) are never moved on their own: ones already on their
recording's places start following silently; ones set apart from it stay where they are, and the
check notes `CAPTION_NOT_FOLLOWING` (info) with the `follow="…"` that links them. Link them only if
they're meant to sit on the recording.

A followed recording **deleted** leaves the captions where they were, still following it (they
follow it again once it's back), and their timing is free to change; the check warns
`CAPTION_SOURCE_GONE`. Put the recording back, follow another one, or write `follow={null}`.
