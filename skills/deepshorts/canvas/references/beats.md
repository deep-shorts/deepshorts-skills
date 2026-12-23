# A sound's beats

Part of the `canvas` skill.

An Audio or a Video node can hold its sound's **beats**: where each beat and bar falls, so cuts
and graphics land on the music (what they hold and when to get them: `music`, "A track's
beats"). They are found from the sound, into the same version, as a voice's captions are.

| You want | Do |
|---|---|
| A new sound that brings its beats | Write `beats={{ model: "beat-this" }}` on its line, after its settings and `captions`, and run it. Later sounds of that node bring new ones |
| Beats for a sound that has none (a Library track, an upload, a video) | `run({canvas, target: ["n_m7u2s5ic"], only: "beats"})`: a new version, the same sound. About 15 seconds |
| Its beats failed (the sound landed) | The same `run` again finds them into that version |
| To read them | `node_read`: `outputs.beats` (the grid) and `outputs.sound` (`sections`, `jumps`, `drops`, `quiet`, `hit`); `from`/`to` add the loudness curve. Also in `library_get`; every beat is `library_view`'s |
| No beats any more | `node_write({canvas, node: "n_m7u2s5ic", baseVersion: 2, remove: ["beats"]})`: the sound stays, later sounds come without them |

- **Links:** `@music.beats` is the whole map and `@music.beats.times` every beat, in seconds from
  the start of the file; the rest by name: `.bars` (which of `times` start a bar,
  from 0: places, not seconds; a script's and a graphic's `bars` are times), `.bpm`, `.perBar`,
  `.steady`, `.sound.sections`, `.sound.jumps`, `.sound.curve`, `.sure` (`.parts`, `.hits` still work). In a prompt, `{@music.beats.bpm}`. A run that reads them
  waits; with none it is refused: "@music has no beats yet: generate its beats, then run
  this again."
- A sound with no steady beat still lands Ready, and a link to its tempo is refused:
  "@music.beats.bpm has no value: @music has no steady beat."
- Any other kind of node: "Beats go on an Audio or a Video node."
