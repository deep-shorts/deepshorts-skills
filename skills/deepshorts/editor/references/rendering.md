# Rendering a timeline

Part of the `editor` skill ("Rendering"): an output's settings, the names it takes and what's
refused, reading a render, and where a render's captions come from.

A timeline renders itself. `run` it with `only: "video"` (or another output's name): unsaved
changes are saved first, and the video lands in that version. Its outputs are written whole with
`node_write` (`outputs`, with `node` and nothing else); no version is made and nothing renders.

## An output's settings

| Setting | What it does |
|---|---|
| `format` | `mp4` (the default: plays everywhere), `webm` (for the web; can be transparent), `gif` (a silent loop: keep it short) or `mp3` (the sound alone). |
| `transparent` | A transparent background: WebM or GIF only. |
| `size` | `720p`, `1080p`, `1440p` or `4k`: the short side in pixels, on the timeline's shape (a 9:16 stays 9:16). Left out, the timeline's size. |
| `scale` | 0.25 to 2, instead of `size` (never both); a GIF defaults to 0.5. |
| `fps` | 24, 30 or 60. Left out, the timeline's (30). 60 takes about twice as long to render. |
| `range` | `{"scene": 2}`, or `{"from": 1.5, "to": 4}` in seconds. The whole video when left out. |
| `every` | GIF only: keep every Nth frame (default 2). |
| `loops` | GIF only: left out, it loops forever; 0 plays once. |
| `captions` | `false`: no captions with its renders. On by default and free. |
| `inputs` | The timeline's variables for this output, by name: plain values and Library items (`ds://library/…`) only, never a node ("Pick a Library item, or change the variable on the timeline."). One output per client, each with its own values. |

- A name is lowercase letters, digits and `_` (up to 40, starting with a letter); `captions` and
  `sound` are kept; 10 outputs at most.
- `video` is always there: left out of the map, it comes back as it is by default. An output
  isn't renamed: add the new one, then take the old one off.
- An output something uses can't be taken off ("@edit's gif_teaser is used by @post: unlink it
  first."). Its past renders stay in History.
- `mp4` can't be transparent ("Transparent video needs WebM or GIF (or PNG, for a graphic's
  still)."); a GIF is silent; `every` and `loops` are for a GIF; 4K on a 720-wide timeline is
  refused ("4K is too large for this video: pick 1440p or smaller.").
- Changing an output's settings makes it out of date (`current: false`): render it again.

## Reading a render

`node_read` on a timeline answers:

- `outputs`: each output by name with its `settings` as written, `current` (its newest ready
  render is of the newest version with these settings) and `render`, its newest render's id.
- `renders`: newest first (every output's, at most 20, without captions): `id`, `v` (the version
  it was made from), `output`, `state` (`pending`, `ready`, `failed`), `format`, a ready one's
  `url` and length, a failed one's `failure`, `reused` for a copy of an earlier render.
- With `render: "rd_…"`: that render's file in `media` and its captions as `content` (the
  transcriber's JSON, in seconds) with `captions: true`.

`@edit.video` is the newest ready render of `video`: the highest version's, even when a newer
version has none yet (rendering an older version later doesn't move it). A kept `@edit.video@3`
stays on v3's render. What uses it shows Input changed when a newer render lands, and something
that uses it before anything of it is rendered renders it first, in its run. In another
timeline's document a clip on it is `ds://node/<id>?output=video` (kept:
`ds://node/<id>@3?output=video`); a timeline can't play its own render, nor two timelines each
other's.

## Where a render's captions come from

The render holds the words of what plays, in a Caption node's shape (`words` with times on the
video, speakers, sound tags), read as `@edit.video.captions`:

- a caption clip's words where it's placed, shown or hidden, over whatever else plays there;
- elsewhere each recording's own transcript mapped through its clip (trims, speed, moves): the
  cut's words for a cut, a voice's own captions, else the newest transcription of that very file;
- a rendered video used as a clip brings its own captions, so an edit over `@cut.video` gets the
  cut's words with no step;
- music, sound effects and generated b-roll say nothing.

Nothing said gives empty captions. A recording nobody transcribed has no words there, and the run's
node says so in its `note`: for a voice, "No words for @voice_2 (0:12–0:40): give it captions
(Generate captions on it, or run it with only: "captions") to include it."; for a video, "…:
transcribe it to include it." Give it words (a voice: `run` with `only: "captions"`, never a
Caption node; a video: a Caption node; a paid run, the person's call) and render again if its
words matter.
