# Transitions

Part of the `editor` skill ("Defaults for every edit": a transition belongs to the scene it
leaves). What each of the 17 does, its settings, its sound, and how to set them.

## Setting them

A transition starts at its own length and settings, shortened to what the two scenes can carry.
Settings go over those starting ones; a key the transition doesn't take is refused, naming the ones
it does, and so are settings that aren't an object.

- Script: `scene.transition('whip-pan', { durationMs: 870, direction: 'right', blur: 40 })`.
  Everything but `durationMs` is a setting.
- Text: `transition={{ ref: "whip-pan", duration: 0.87, params: { blur: 40 } }}`. The print shows
  only the settings changed from their defaults; one left out of the text keeps its value.
- An op, on a transition that's already there (the item is the scene it leaves):

```text
doc_edit({canvas: "s_k3f9qm2t", node: "n_e4t7k2vb", message: "Faster whip, to the right", ops: [{name: "transition.update",
  args: {itemId: "item_scene2", patch: {params: {direction: "right", blur: 40}}}}]})
```

  `params` merges over the settings it has. `patch: {type: "hyperspace"}` changes the type: its
  settings start again from the new type's (with any `params` given over them), and a length still
  at the old type's starting length becomes the new type's; a length someone chose is kept. The
  length alone: `transition.setDuration` `{itemId, durationMs}`.

Numbers are clamped to their range. A colour is any CSS colour (`#FF8A3D`, `rgb(…)`, `hsl(…)`,
`red`). What a person calls "Zoom blur" is `push-blur`.

## Its sound

A transition that moves comes with a sound from the Global Library, at 40%, starting where the
movement hits (the rip, the whip's peak): a reel's cuts sound finished without placing anything.
Cut (`none`) has none, and a transition set before sounds existed stays silent until its type
changes.

| Transitions | Their sound (Global key) |
|---|---|
| `whip-pan` | `transition-whip` |
| `page-turn` | `paper-page-turn` |
| `push-blur`, `lens-zoom`, `slide`, `wipe`, `clock-wipe` | `transition-whoosh` |
| `hyperspace` | `transition-rise` |
| `light-leak`, `fade`, `focus-pull` | `transition-swell` |
| `paper-tear` | `paper-tear` |
| `flip` | `ui-switch-flip` |
| `iris`, `iris-close` | `emphasis-soft-thud-1` |
| `venetian-blinds` | `cloth-rustle-1` |

`none` (a hard cut) has no starting sound but takes one: a sound effect on a hard cut plays from
the cut. A type whose Global sound this environment hasn't published yet starts with none.

- **One place for a cut's sound.** The transition's sound replaces placing one by hand on the SFX
  track at that cut: change it or turn it off on the transition, never add a second.
- **One or two transition types per reel, so one or two transition sounds.** The same sound on
  every cut reads as a style. Turn it off where the cut should be quiet (under a key word, a
  calm reel).
- **The field:** `sound: { ref, volume, trimStartMs, trimEndMs }`, or `null` for none.
  - `ref` is a sound in this session (`ds://node/<id>` follows the node; `ds://node/<id>@<v>`
    keeps a version) or in the Library (`ds://library/<id>`, Global or the team's). A Global sound
    may be named by its key, `ds://library/sound:<key>`; it's stored as that sound's own ref, and
    a key this environment hasn't got is refused, naming it. A file that isn't a sound is refused.
  - `volume`: 1 is as recorded, 0.4 the default; 0 is silent.
  - `trimStartMs` and `trimEndMs` are where it starts and stops on the sound's own clock, to use
    part of a longer sound; left out, the whole sound.
  - A new type keeps a sound you chose or turned off; a starting sound becomes the new type's.
- **Script:** `scene.transition('paper-tear', { sound: null })`, or `{ sound: { src:
  kit.node('rip'), volume: 50, in: 0.1, out: 0.6 } }` (`src` a node or a `ds://` link; `volume`
  0 to 100; `in` and `out` in seconds). Left out, the type's own.
- **Text:** `transition={{ ref: "paper-tear", sound: { src: "rip", volume: 50, in: 0.1, out: 0.6
  } }}`, `src` named as the header's media are; `sound: null` turns it off. The print leaves out a
  starting sound, as it leaves out default settings.
- **An op:** `transition.update` `{itemId, patch: {sound: {ref: "ds://node/n_r1p4x7k2", volume:
  0.5}}}`, or `patch: {sound: null}`; `transition.set` takes `sound` in its `spec`. In an op,
  `volume` is the fraction (0.5), not a percent.
- A sound whose file is gone (a deleted node, a Library item that was removed) plays nothing, and
  the check says so (`TRANSITION_SOUND_MISSING`, naming the scene): choose another or turn it off.

## The 17

| Name | What it does | Settings (default first) |
|---|---|---|
| `none` | Hard cut | |
| `fade` | Cross-fade | `shouldFadeOutExitingScene` (false, true) |
| `slide` | The next scene pushes the old one off | `direction`: from-left, from-right, from-top, from-bottom |
| `wipe` | A straight edge reveals the next scene | `direction`: from-left, from-top-left, from-top, from-top-right, from-right, from-bottom-right, from-bottom, from-bottom-left |
| `flip` | The scene turns over like a card | `direction`: from-left, from-right, from-top, from-bottom; `perspective` 1000 (100–4000 px) |
| `clock-wipe` | A clock hand sweeps the next scene in | |
| `iris` | A circle opens onto the next scene | |
| `whip-pan` | A fast sideways pan with motion blur | `direction`: left, right, up, down; `blur` 24 (0–60 px) |
| `page-turn` | The page peels away in steps | `direction`: left, right; `steps` 8 (2–16) |
| `push-blur` | Zoom blur: the scene pushes through with a soft blur | `blur` 16 (0–40 px), `lift` 0 (0–200 px) |
| `focus-pull` | The old scene blurs out as the next comes into focus | `blur` 16 (0–40 px) |
| `lens-zoom` | A lens-style zoom into the next scene, with an optional shake | `strength` 1 (0.2–1.5), `shake` (true, false) |
| `hyperspace` | Star streaks, then a flash into the next scene | `stars` 260 (50–500), `streakColor` #FFFFFF, `accentColor` #9CC3FF, `flash` (true, false) |
| `iris-close` | Closes to a dot, holds, then opens on the next scene | `color` #000000, `dotSize` 12 (0–40) |
| `venetian-blinds` | Slats turn over to reveal the next scene | `slats` 12 (2–30), `direction`: top-down, bottom-up, center; `shadeColor` #000000 |
| `light-leak` | A warm light sweeps in from an edge and fades into the next scene | `from`: left, right, top, bottom; `intensity` 1 (0–1), `tint` #FF8A3D |
| `paper-tear` | The scene tears like paper | `impact` 1 (0–1) |
