# Old canvases into sessions

Part of the `migrate` guide. Read `canvas` first; `graphics` and `editor` before those parts.

Ask how much to bring, per canvas:

| | Brings |
|---|---|
| **Keep it** | The finished video, the script and the research: to look at and reuse |
| **Work from it** (usual) | Also its footage, images, clips, voice, music and captions |
| **Go on editing** | Also its graphics and its edit, rebuilt: the longest |

## Read it

`get_canvas(canvasId)`; when a group ends with "… 12 more", `get_canvas(canvasId, group)`. Then
`read_node` for what you bring: `content` (its lines start with a number and a tab: take those off;
`offset` for the rest), `media.url`, `recipe` (tool, model, prompt) and `usedBy`. Bring the current
version only. Leave out drafts, failed nodes and what nothing uses, unless asked.

## Make it

1. `session_create({title})`, the canvas's title.
2. One `canvas_script`: stages (`Source`, `Assets`, `Edit`, or what fits) and in them the old groups, by
   label, each group's context as its `note`.
3. The nodes, under their old names:

| Old node | Here |
|---|---|
| `image`, `video`, `audio` | `node_write({canvas, name, group, fromUrl: "<media.url>"})`: copied in, free, up to 500 MB |
| `text` | `node_write`, `kind: "text"` |
| `json` | `kind: "json"`; a `segments` view has the same shape: `schema: "segments"` |
| `captions` of a video | `kind: "caption"`, the JSON as it is (`{text, duration, words: [{word, start, end}]}`, seconds); each word gets its id |
| `captions` of a voice | The same, then `node_write({node: "<the voice>", baseVersion, captionsFrom: "<the caption node>"})`: the voice carries its words |
| `voice` | The Library voice with the same provider and voice id (`library_search` with `provider`, then `library_get`); none: the person adds it in Library |
| `caption_style` | The nearest Library caption style, `library_use` |
| Library `audio`, `music`, `sfx` | `fromUrl`; DeepShorts' own track: the same name in `library_search` first |
| `agent` | Its report, as a text node |
| `edit`'s renders | `video` nodes, as above |

- **The recipe doesn't come with a copied file.** Put the model and prompt in the node's `note`, so it
  can be made again (up to 2,000 characters: the prompt first). Offer a Draft beside it only for what they mean to remake.
- **A copied sound has no length here** (a video keeps its own): note the old
  `media.durationMs`, and use that number in a script where `voice.durationMs` would go.
- Copy a few at a time. A link that doesn't answer is an expired file: skip it and list it.
- Check with `canvas_view`: every node you meant to bring is Ready.

## Graphics

Old graphics are React code too, but their pieces changed, and the old ones are refused
(`PIECE_GONE`). Read `graphics` and `graphics-code` first; a Library graphic that does the same job is
better than converting one.

| Old | New |
|---|---|
| `<Text id="title">` | A tag with a name: `<h1 name="Title">` |
| `<Editable id>` | A named `div` |
| `<Frame id>` | `<AbsoluteFill>`, or a named `div` filling it |
| `useSlot(id, …)`, words the code draws | A component made with `Interactive.create()`, named where it's used |
| `<Media id kind src>`, `<Sound id>`, `useList` | Still there; `src` is the copied node's `media.url` |
| `transform: scale/translate/rotate` on a piece a person edits | `scale`, `translate`, `rotate` |
| `props` given to `validate_node` (`{value, type, description}`) | `input.declare`, one each, `default` its value |
| `width`, `height`, `durationInSeconds` given to it | `frame.set` (`durationInFrames` = seconds × fps) |
| `volume` | The clip's volume on the timeline |

A code node by `canvas_edit`, `doc_print`, then `doc_edit` with `source.replace`, `frame.set` and the
`input.declare`s, `doc_check` until clean, `doc_save`. Don't redesign it on the way.

## Edits

**Bring the finished video first**: it's what the rebuild is compared with. Then read
`get_timeline(canvasId, edit)`: `timelineText` is the edit as it stands, a person's changes included
(`changes` lists theirs), so it wins over the `script` node, which is only how it began. The script is
what you adapt.

| Old script | Here (`editor`, `references/scripts.md`) |
|---|---|
| `video.create({width, height})`, `video.load(base)` | The timeline node's own size; `video.open()` |
| `v.source(url, {durationMs, transcript})` | `v.source(node, {durationMs, transcript: said.words, captions: said})` |
| `v.scene(n).cut / hold / transition / camera.zoom / media / graphic`, `layout.split / cover` | The same |
| `v.words`, `v.phrases`, `v.media.insert`, `v.music`, `v.sfx`, `v.fadeOut` | The same; sounds and music are nodes |
| `kit.node('x').json.words` | `kit.node('x').words` for captions |
| `v.captions({preset})`, `scene.captions`, `v.captions.create` | `v.captions({style: v.choice('caption_style', kit.node('caption_style'))})`; segments and keywords by `doc_edit` |
| `v.text`, `v.template`, `v.shape`, `v.track(…).add`, `item.effects`, `item.mask`, `item.keyframe`, `item.text`, `v.patch`, `kit.composition`, `v.catalog` | Not in the kit: build without them, then add those clips in the timeline's text (`doc_edit`) |
| A named transition or effect | One of `editor`'s, the nearest |
| `lib://…` | A Library node |

1. A timeline in the Edit group, the old size; the assembly as one `doc_script`.
2. `doc_print`, against the old `timelineText`: length, scenes and their order, what's on each track.
   Fix by `doc_edit`, then add the text, shapes and effects.
3. `doc_check`; tell the person in two lines what differs (fonts, a caption style, an effect) and let
   them compare with the old video. Render only when they ask.
