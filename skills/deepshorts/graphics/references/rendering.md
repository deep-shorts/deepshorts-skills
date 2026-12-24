# Rendering a motion graphic

Part of the `graphics` skill ("Looking and rendering"): a graphic's outputs, each setting, a
still, what's refused, and reading and linking a render.

A graphic renders its own outputs, as a timeline does (`editor`, "Rendering"). In a timeline it
plays as code; a render is for when someone wants it as a file of its own. There's no render tool:
a recipe with `tool: "render"` is refused ("There's no render tool: a timeline or a graphic renders
its own outputs.").

## Outputs

Every graphic has the output `video`: an MP4 of the whole graphic at its own size and frame rate.
Add others with `node_write` (`outputs`, the whole map, with `node` and nothing else): no version
is made and nothing renders. The text view prints them on its `<code>` line when there's more
than `video` as it is: `<code name="card" id="n_c4rd7k2m" outputs={{ still: { format: "png", at:
1.5 } }} />`.

```text
node_write({canvas: "s_k3f9qm2t", node: "n_c4rd7k2m", outputs: {
  video: {},
  still: {format: "png", at: 1.5},
  clear: {format: "png", at: 1.5, transparent: true},
  teaser: {range: {from: 0, to: 3}, size: "720p"},
  diwali: {inputs: {title: "Diwali offer"}}}})
```

| Setting | What it does |
|---|---|
| `format` | `mp4` (the default: plays everywhere) or `png` (a still: one frame). GIF and WebM aren't offered ("GIF isn't offered any more: pick MP4."). |
| `transparent` | A transparent background: a PNG still only. |
| `size` | `720p`, `1080p`, `1440p` or `4k`: the short side in pixels, on the graphic's shape. |
| `scale` | 0.25 to 2, instead of `size` (never both); 1 is the document's size. |
| `range` | `{"from": 1.5, "to": 4}` in seconds. The whole graphic when left out. A graphic has no scenes. |
| `at` | A still's frame, in seconds. Left out: the graphic's `posterFrame` when it set one, else `0` (the first frame). PNG only. |
| `inputs` | The graphic's inputs for this output only (a variant): one graphic gives several videos without a copy. Plain values and Library items (`ds://library/…`) only, never a node of the board ("Pick a Library item, or change the input on the graphic."). |

- **A still is the output `still`** by convention: `format: "png"` and `at`. It takes no range
  ("@card's still is a picture: pick a frame, not a range."). `video` is
  always a video ("@card's video is always a video: add a still output for a picture.").
- **A still's frame is the first (`0`) unless `at` is set**: a graphic with a lead-in starts
  empty, so give a still an `at` (its poster frame, for one).
- A graphic's output takes no `fps` (it renders at its own frame rate), no `captions` (its render
  has none) and is never an mp3. Only a still is transparent ("Only a PNG still can be
  transparent.").
- A name is lowercase letters, digits and `_` (up to 40, starting with a letter); `captions` and
  `sound` are kept; 10 outputs at most. An output something uses can't be taken off ("@card's
  teaser is used by @post: unlink it first."). Changing an output's settings makes it out of date
  (`current: false`): render it again.

## Running a render

```text
run({canvas: "s_k3f9qm2t", target: ["n_c4rd7k2m"], only: "still"})
```

- **A run with no `only` renders `video`**; another output is run by its name (`only: "still"`).
  Named with nodes that have no outputs, or with a node whose own output differs, a run with no
  `only` is refused: `@card renders by its outputs: run it with only: "video".`
- **A render makes the version.** Your own Draft is saved as the next version ("Saved for a render")
  and that version is rendered. Someone else's is never saved by a render: it renders the last
  version and the run's node `note` says so. A Draft with errors is refused with those
  errors. `version: 3` renders an older version as it is.
- **A render never changes the graphic.** The card and Preview show the live graphic ("Rendering
  · 40%" on the card while it renders); the renders show in its sheet (Edit's Renders, History's
  chips). Only a second render of the same output is refused ("@card is already being rendered:
  wait for it, or stop it.").
- **The same version and settings again** answers the render already made: `reused`, no credits.
  Run with `fresh: true` only when the person asks for it.
- Before anything is made the render is checked, and a refusal lists every problem, each naming
  its clip ("@hook_clip: the file of @broll v2 isn't there any more."): fix them all, then run
  again. `run_status` shows how far it is ("rendering 42%"). A render over 3 minutes asks for
  consent first; a render is at most 60 minutes.

## Reading and using a render

- `node_read` on the graphic lists its `outputs` (`current` when its newest ready render is of the
  newest version with these settings), each with its newest `render` (and its newest `ready` one).
- Link `@card.video` (its newest ready render), `@card.still` or `@card.video@3` (v3's render)
  where a file is needed: a post's `pins`, a clip in a timeline, a tool's input.
- A YouTube thumbnail takes an Image node or `@card.still` (`posting`). A post pins a video
  output, never a still.
- In a timeline `@card.video` plays as a `<clip>`; `@card.still` only as an `<image>` ("@card's
  still is a picture: place it as a picture clip.").
- What links an output shows Input changed when a newer render lands; a timeline that plays the
  graphic as code doesn't.
