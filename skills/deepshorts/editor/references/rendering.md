# Rendering a timeline

Part of the `editor` skill ("Rendering"): an output's settings, the names it takes and what's
refused, reading a render, and where a render's captions come from.

A timeline renders itself. `run` it: with no `only` it renders `video`; another output is run by
its name (`only: "teaser"`). The render makes the version (your edits are saved first, and so are the graphics its clips follow), and the video lands in it. Its outputs are written whole with
`node_write` (`outputs`, with `node` and nothing else); no version is made and nothing renders.

## An output's settings

| Setting | What it does |
|---|---|
| `format` | `mp4` (the default: plays everywhere) or `mp3` (the sound alone). GIF and WebM aren't offered ("GIF isn't offered any more: pick MP4."). |
| `transparent` | Not on a timeline: "Only a PNG still can be transparent." (a graphic's). |
| `size` | `720p`, `1080p`, `1440p` or `4k`: the short side in pixels, on the timeline's shape (a 9:16 stays 9:16). Left out, the timeline's size. |
| `scale` | 0.25 to 2, instead of `size` (never both). |
| `fps` | 24, 30 or 60. Left out, the timeline's (30). 60 takes about twice as long to render. |
| `range` | `{"scene": 2}`, or `{"from": 1.5, "to": 4}` in seconds. The whole video when left out. |
| `captions` | `true`: its renders keep their words (`@edit.video.captions`), free. Off by default: ask when something reads them. |
| `inputs` | The timeline's variables for this output, by name: plain values and Library items (`ds://library/…`) only, never a node ("Pick a Library item, or change the variable on the timeline."). One output per client, each with its own values. |

- A name is lowercase letters, digits and `_` (up to 40, starting with a letter); `captions` and
  `sound` are kept; 10 outputs at most.
- `video` is always there: left out of the map, it comes back as it is by default. An output
  isn't renamed: add the new one, then take the old one off.
- An output something uses can't be taken off ("@edit's teaser is used by @post: unlink it
  first."). Its past renders stay in History.
- 4K on a 720-wide timeline is refused ("4K is too large for this video: pick 1440p or smaller.").
- Changing an output's settings makes it out of date (`current: false`): render it again.

## Reading a render

`node_read` on a timeline answers:

- `outputs`: each output by name with its `settings` as written, `current` (its newest ready
  render is of the newest version with these settings), `render` (its newest render) and `ready`
  (its newest ready one, when that's another: the newest is being made or failed). A render,
  without captions: `id`, `v` (the version it was made from), `state` (`pending`, `ready`,
  `failed`), `format`, a ready one's `url` and length, a failed one's `failure`, `reused` for a
  copy of an earlier render, and `at`; older ones are in History.
- With `render: "rd_…"`: that render alone under its output (`outputs.video.render`: its file),
  and `outputs.video.captions: {words: n}` when it has captions; their words with `from` and `to`
  (seconds), a word a line as a Caption node's.

`@edit.video` is the newest ready render of `video`: the highest version's, even when a newer
version has none yet (rendering an older version later doesn't move it). A kept `@edit.video@3`
stays on v3's render. What uses it shows Input changed when a newer render lands, and something
that uses it before anything of it is rendered renders it first, in its run. In another
timeline's document a clip on it is `ds://node/<id>?output=video` (kept:
`ds://node/<id>@3?output=video`); a timeline can't play its own render, nor two timelines each
other's.

## Where a render's captions come from

A render holds captions only when its output asks: `captions: true` in its settings (`node_write`
`outputs: {video: {captions: true}}`); left out, it has none and `@edit.video.captions` has no
words. Ask for them when something reads them: a storyboard's `words_from`, a caption lane over
the render, a recipe's input (each is refused while the render has none, saying so). Asked after
it was rendered, they come with the next run of that output, nothing drawn again. They hold the words of what plays, in a Caption node's shape (`words` with times on
the video, speakers, sound tags), read as `@edit.video.captions`:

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
