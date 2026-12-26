# Timeline scripts

Part of the `editor` skill. `doc_script(canvas, node, source | script, message, params?)` runs a short
JavaScript over the timeline as it is now and lands what it makes as **one change** (one
revision, one Undo). It's the right tool for a first assembly or a change across many scenes or
clips; for a few changes, use `doc_edit`. Print the timeline first (`doc_print`): the change
stands on your read mark, and is refused `CHANGED` when someone else changed the same thing
since.

## Shape of a script

```js
function render({ video, kit, params, log }) {
  const v = video.open()            // the timeline as it is now
  for (const [i, title] of params.titles.entries())
    v.op("clip.rename", { clipId: params.clips[i], name: title })
  log("renamed", params.titles.length)
}
```

- The script is one function. `video.open()` gives the timeline to change; `v.op(name, args)`
  adds one operation, the same `{name, args}` as `doc_edit`'s `ops`. `v.select({ scene, type,
  track, at })` and `v.item(id)` find what's there.
- `params` is what you passed as `params` (`input` is its old name, still the same value);
  `log(...)` lines come back in the answer.
- **A timeline script a flavor or skill ships** (`skill_get` lists it in `scripts`, a
  `*.timeline.js`): run it as is, `doc_script({canvas, node, message, script:
  "talking-head-edit/scripts/first-cut.timeline.js", params: {…}})`, its params checked against its
  comment and defaults filled (a `{node}` param takes a node's id or name and arrives as
  `kit.node(name)` gives it: a node the kit reads, media, a Caption, JSON or text node, a graphic,
  a timeline or an Image Editor node), or write your own from it. Lines count from the first line of code:
  the comment is left out when it runs. Details: the `canvas` skill, `references/scripts.md`.
- At most 2000 operations and 256 KB in one script; on a timeline over 500 KB, 200 operations.
- No network, files or clock, at most 10 s: a script that runs over is stopped ("The script ran
  over 10 s: split it into parts."). `Math.random()` and `new Date()` are seeded, so a rerun
  gives the same change.
- `kit.node('name')` reads a node of the canvas (below); a file can also be named by its ref
  (`ds://node/<id>@<version>`, the media `doc_print` lists).
- A thrown error comes back with your line number; nothing lands.

## Reading the canvas's nodes: `kit.node`

`kit.node('name')` reads a node at its current version, and every clip made from it points at
that version (`ds://node/<id>@<version>`), so a newer version later doesn't move the edit.

| Node | What the read gives |
|---|---|
| Image, video, audio (a Library one placed with `library_use` too) | `src`, `durationMs`, `width`, `height`, `ref`; a voice with captions also `words`, as a Caption node's, so `captions: kit.node('voice')` lays its captions; a sound or video whose beats were found also `beats` (seconds from the start of its file; `null` with none), read on the timeline's clock with `v.beats(clip)` (below, "Cutting on the music's beats") |
| Image Editor node | its newest render, read as an image is; never rendered: `NODE_NOT_READY`, render it first |
| Timeline (its renders) | `outputs.video` (each output by name): its newest ready render, read as a video is, with its captions as `words` when its output asks for them (`captions: true`): `kit.node('cut').outputs.video`. A timeline can't play its own render |
| Caption (a transcript) | `words`: `[{id, word, start, end}]` in **seconds** (`id` is the word's, what a link names), and `ref` |
| JSON (a word list) | `json`, the node's content |
| Motion graphic | a graphic for `scene.graphic(...)` (below) |
| Caption style (a Library caption style placed with `library_use`: a graphic node with role `caption`) | a graphic: `v.captions({ style: v.choice('caption_style', kit.node('caption_style')) })` draws the captions with it and follows the node; `v.captions({ style: "ds://library/li_…", inputs, text, keywords })` a Library one by its ref. Left out, Subtitle. Another style later: `v.op("caption.setGraphic", …)` (the skill, "Caption style graphics") |

Cut a talking head by its words, then caption it:

```js
function render({ video, kit, log }) {
  const raw = kit.node('input_video')
  const said = kit.node('transcript')               // the Caption node made from the video
  const v = video.open()
  const src = v.source(raw.src, { durationMs: raw.durationMs, transcript: said.words, captions: said })
  v.scene(1).cut(src, v.words(0, 11, { expect: 'Stop treating' }))   // words 0 to 11, padded
  v.scene(2).cut(src, v.words(12, 30, { expect: 'civil war' }))
  v.captions({ style: v.choice('caption_style', kit.node('caption_style')) })
  log(v.words(0, 11).text)
}
```

## One scene per storyboard scene

A timeline has **one scene for each storyboard scene**, named after it (its `title`), cut where
its words start. A storyboard scene is one picture: shots and cuts are scenes of their own, a drawing
that fills up is one (the editor skill, "Scenes follow the picture"). Captions, music and sound
effects go on the main timeline's tracks, across the scenes. With a storyboard over the cut's
render's captions (`"words_from": "@cut.video.captions"`, the cut's output with `captions: true`),
its word ranges are the scenes (the cut rendered by itself, `kit.node('cut').outputs.video`):

```js
function render({ video, kit, log }) {
  const cut = kit.node('cut').outputs.video          // the cut, rendered: its captions are its words
  const board = kit.node('storyboard').json          // the plan, scene by scene
  const v = video.open()
  const src = v.source(cut, { durationMs: cut.durationMs, transcript: cut.words, captions: cut })
  board.scenes.forEach((s, i) => {
    const scene = v.scene(i + 1)
    if (s.words) scene.cut(src, v.words(s.words.from, s.words.to))
    else scene.hold(s.duration * 1000)
    scene.named(s.title || 'Scene ' + s.id)
  })
  v.captions({ style: v.choice('caption_style', kit.node('caption_style')) })
  log(board.scenes.length, 'scenes')
}
```

### Scenes over a voice-over

A narrated video (a voice-over, no recording with a picture): the voice is sound, never a
`source` clip. Each scene is a `hold` from its first word to the next scene's first word (the
first from 0, the last to the voice's end), its visual full frame and silent, and the voice plays
whole on a Voice track. `source()` is still called, only so the captions know the words. The
voice carries its captions (`captions` on its recipe), so it gives its own `words`; an old
canvas's voice with a Caption node beside it reads that node's instead (`kit.node('voice_words')`):

```js
function render({ video, kit, log }) {
  const voice = kit.node('voice')                    // an Audio node with captions
  const said = voice                                 // its words: voice.words
  const board = kit.node('storyboard').json          // "words_from": "@voice.captions"
  const v = video.open()
  v.source(voice, { durationMs: voice.durationMs, transcript: said.words, captions: said })
  const spoken = board.scenes.filter((s) => s.words)  // over a voice-over every scene has words
  let at = 0
  spoken.forEach((s, i) => {
    const next = spoken[i + 1]
    const end = next ? Math.round(said.words[next.words.from].start * 1000) : voice.durationMs
    const scene = v.scene(i + 1)
    scene.hold(end - at)
    scene.named(s.title || 'Scene ' + s.id)
    if (s.extra && s.extra.visual) scene.media(kit.node(s.extra.visual), { slot: 'full', volume: 0 })
    at = end
  })
  v.media.insert(voice, { at: 0, dur: voice.durationMs, track: 'Voice', volume: 1 })
  v.music(v.choice('music', kit.node('music')))      // the bed under the voice (0.15 by default), one pick for the video
  v.captions({ style: v.choice('caption_style', kit.node('caption_style')) })
  log(board.scenes.length, 'scenes')
}
```

With no storyboard, name the word each scene starts at (read them with `node_read` on the voice);
the rest is the same:

```js
const starts = [0, 14, 31]                           // each scene's first word
const pictures = ['scene_1', 'scene_2', 'scene_3']
starts.forEach((from, i) => {
  const at = i === 0 ? 0 : Math.round(said.words[from].start * 1000)
  const end = i + 1 < starts.length ? Math.round(said.words[starts[i + 1]].start * 1000) : voice.durationMs
  const scene = v.scene(i + 1)
  scene.hold(end - at)
  scene.media(kit.node(pictures[i]), { slot: 'full', volume: 0, effect: 'zoomIn' })
})
```

A graphic over a scene: `scene.graphic(graphic, { box?, slot?, layer?, words? })`.

```js
const title = v.scene(1).graphic(kit.node('title_card'), { box: { x: 90, y: 300, width: 900, height: 360 }, layer: 'overlay' })
if (title.placed) title.item.inputs.set({ look: 'pop' })    // its inputs; its layers' words: set={{ … }} in doc_edit
```

- For the whole scene, full frame, unless `box` (in the canvas's pixels) or `slot` says where.
  `layer: 'overlay'` puts it over the pictures. One for a whole scene.
- **Several in one scene, a row each** (the components of a drawn picture): make the scene, then
  `v.media.insert(kit.node('spoon'), { at, dur, track: 'Metal spoon', box })` for each, `at` in ms on the
  timeline. `track` names its row; the first one inserted is on top. It answers the clip's handle:
  `.inputs.set({…})`, and `v.op('code.setOverride', { clipId: placed.item.clipId, elementId: 'Label',
  patch: { text: 'wood' } })`.
- `words: v.words(12, 18)` plays it while they're said, only in a scene **cut** from a source: on a
  `hold` (a voice-over's scene) it's refused. There, place it with `doc_edit` at the words' times.

`scene.media(…, { effect: 'zoomIn' })` pushes a still in slowly; a clip longer than its scene is
trimmed, a shorter one slowed (not below 0.25×). Storytelling's `assemble` script is this, with
checks.

- `scene.named(title)` names a scene once `.cut()` or `.hold()` has made it. Renaming one later:
  `{name: "clip.rename", args: {clipId: "<the scene's id>", name: "Hook"}}` (a scene's id stands
  for its clip), or `name="Hook"` on its `<scene>` line in the text.
- A scene with a `duration` and no words (a title card, a cutaway) is a `.hold(ms)`; put what it
  shows on its own tracks (`scene.graphic(...)`, `scene.media(...)`).

- **Name nodes in quotes** (`kit.node('transcript')`, or `'transcript'` passed to a helper): a
  JSON or Caption node's content and a sound's beats are sent only when the script names it, up
  to 2 MB in all (a JSON node 256 KB; words as many as fit, over an hour of speech). `NODE_NOT_LOADED` says why it wasn't sent and what to do.
- `kit.node('transcript', { version: 2 })` reads an older version (a literal number).
- `v.words(from, to, { expect })` takes word indices from the Caption node (`node_read` it first)
  and refuses `WORDS_MISMATCH` when the words there aren't `expect`; `v.phrases(from, to)` splits
  a range at its pauses.
- `NODE_NOT_READY`: the node has no ready version (still running, failed, or never run).
  `NODE_NOT_FOUND` lists the names there are.

## Cutting on the music's beats

When the music leads the video, a script cuts on the song's beats (getting them: `music`, "A
track's beats"; planning in bars and the rules: `music-and-sound`, "When the music leads").
`v.beats(clip)` answers where the beats of the song a clip plays fall on the timeline, in ms,
through the clip's start, trim and speed. The order is fixed: **the song goes on the timeline
first, then `v.beats`, then the cuts.** `v.music()` can't come first (it needs the picture), so
place the song with `v.music.insert`:

```js
function render({ video, kit, log }) {
  const song = kit.node('music')                       // named in quotes, so its beats are sent
  const v = video.open()
  const bed = v.music.insert(song, { at: 0, dur: song.durationMs, volume: 0.4 })   // 1. the song
  const m = v.beats(bed)                               // 2. its beats on the timeline
  if (!m) throw new Error('No steady beat under this clip')   // nothing lands
  const shots = ['shot_1', 'shot_2', 'shot_3']
  let at = 0
  shots.forEach((name, i) => {                         // 3. the cuts: a new shot every second bar
    const scene = v.scene(i + 1)
    scene.hold(m.bar(2 * i + 2) - at)
    scene.media(kit.node(name), { slot: 'full' })
    at = scene.endMs
  })
  v.op('item.trim', { itemId: bed.id, edge: 'end', atMs: at })   // 4. the song ends with the last shot
  bed.animate('audio.volume', [{ at: at - 1000, value: 0.4 }, { at, value: 0 }])   // and fades out
  log(m.bpm, m.perBar, m.bars)
}
```

| `v.beats(clip)` gives | Is |
|---|---|
| `beats`, `bars`, `hits` | Every beat, the start of every bar and the strongest moments inside the clip: lists of ms on the timeline |
| `beat(n)`, `bar(n)` | One of them by its number, from 0. Past the last is refused: "That music has 16 beats in the timeline: beat(40) isn't one. n is a whole number from 0." |
| `near(ms)` | The beat closest to a time |
| `parts` | The song's stretches inside the clip, `{from, to, energy}`, energy `quiet`, `middle` or `full` |
| `bpm`, `perBar` | The tempo as it plays (the file's, times the clip's speed) and the beats in a bar |

- **`v.beats` can be `null`: check it.** The song has no steady beat under that clip, or its
  beats were never found (`node_read` on the song says which, in `outputs.beats`). With no steady beat, cut on the
  song's sections and jumps instead: `kit.node('music').beats.sound.sections` (`{from, to, level}`) and
  `.sound.jumps` (older beats have no `sound`: read `parts` and `hits`; both names work on newer
  beats too). `.sound.curve` is its loudness a second (`curve[i]` is second i to i + 1; 1 is its loud level).
  They are in **seconds from the start of the file**, so on a clip placed at 0 with
  no trim a section's `from` is `from * 1000` ms. Never make up beat times from a tempo.
- **A song's intro often has no steady beat** (one track has none for its first 30 s): `v.beats`
  counts only inside the song's `steady` stretches, so check `steady` and `firstBars` before you pick
  the trim, and start the clip inside a steady stretch when the cuts follow the beat.
- **The clip** is what `v.music.insert()` or `v.music()` answered, or a song already on the
  timeline, `v.select({ track: 'Music' })`.
- **Start later in the song** (at its full part, past a long intro) with `trim`, the ms of the file
  to leave out: `v.music.insert(song, { at: 0, dur: song.durationMs - from, trim: from, volume: 0.4 })`.
  Take `from` from `firstBars` or a part's `from` in the song's map, times 1000. `v.beats` counts
  from there, so `bar(0)` is the first bar that plays. `v.music.insert` also takes `rate` (speed).
- **Count each cut from a beat's own time**, as `m.bar(n) - at` does above: a scene ends on a
  whole frame, and lengths added up one after another drift off the music.
- **Cuts stay where the script put them.** After another song ("swap the music"), or a new trim or
  speed of this one, build the edit again on a fresh timeline (the skill, "A script makes scenes once"). A
  graphic that reads the beats or the sound follows by itself (`graphics-code`, "Moving on the music's
  beats" and "Moving with the sound").
- **A graphic clip follows the graphic's newest version, but keeps the input values it was placed
  with.** A change to a graphic's code is a draft until the graphic is rendered (`run` with
  `only: "video"`); the timeline plays it from then. Its inputs were copied onto the clip when it was
  placed: after renaming, adding or dropping an input, set the clip's again
  (`placed.item.inputs.set({…})` on what `scene.graphic` answered).
- **You can't hear the result: check it by its numbers and its frames.** Log `m.bars` and compare
  them with the scene starts `doc_print` shows (each within a frame of a bar). In a render, look
  at the frames just before and after a cut, `node_look` with `atMs` (`canvas`, "Finding and
  looking"): the picture changes between them. A time inside a frame answers the next frame, so
  ask about 50 ms either side of the cut.

## After it lands

`doc_check`, then `doc_print` the parts you changed. The answer's `ops` says how many operations
landed (0: nothing changed).
