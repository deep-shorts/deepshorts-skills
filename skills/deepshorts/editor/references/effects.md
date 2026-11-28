# Effects

Part of the `editor` skill ("Effects"). The 35 effects a picture or video can carry: which one an
information video needs, their settings, adding and changing them, keyframing a setting, and what
stacks badly.

## What an effect is

A filter on a picture's or video's own pixels (a `<clip>` that is a video, an `<image>`), drawn the
same in the player and the render. Text, shapes, graphics and captions take none ("Effects go on
pictures and videos."): a blur or glow on words is a graphic's code. Something drawn **over** a
clip (a colour wash, a light leak, a frame) is a clip of its own on a track above it, not an effect.

A clip's effects are a list, drawn in order: each one works on the picture the ones before it made.
`doc_print` shows them on the clip's line, read only, each its id and type, `(off)` when turned off:

```text
<image id="it_photo" name="photo" src="ds://node/n_gsys302c" start={1.012} end={6.912} effects="fx-soft linear-progressive-blur, fx-zoom magnify (off)" animated="scale 6.911s, magnify.center 1.311s→3.311s" />
```

Writing `effects="…"` in a text edit changes nothing (`NOT_AS_WRITTEN`: "`effects` only reports
effects. Add one with effect.add, change one with clip.update."). Effects change only by the ops
below.

**Restraint.** One or two effects on a clip, and the same look across a piece: the same effect with
the same settings on every scene's picture, not a new one each scene. An effect serves the words
(hide, point, fix, reveal); a reel where every clip glitches, glows or ripples is hard to watch.

## Which one, for an information video

| The job | Effect | Note |
|---|---|---|
| Captions or a lower title over a busy picture | **Soft Edge Blur** | The bottom blurred, the top sharp. Its start does this |
| Hide a face, a number plate, a phone number, a logo | **Region Blur** | A box with soft edges. Key its corners to follow something that moves |
| A pixelated patch instead | **Pixelate** on a copy of the clip, with a mask over the part (`clip.setMask`, `references/motion.md`) | Pixelate alone does the whole picture |
| Too dark, flat, washed out, too cold; black and white | **Adjust** | Every colour fix in one: never stack several colour fixes |
| Green-screen footage, a stock element on a flat colour | **Color Key** | That colour turns see-through: what's under the clip shows |
| Point at a detail: a figure on a chart, a town on a map | **Magnify** | A lens over it; key its centre to move between details |
| The subject sharp, the rest soft | **Focus Blur** | An oval of focus |
| Soften a background behind a title, or a picture that clears as the voice starts | **Blur**, keyed | Example below |
| A reveal: a product or a title shot, a "new" moment | **Shine** | Sweeps across the clip on its own |
| An exit, a scene breaking apart | **Pixel Dissolve** | Plays across the clip on its own |
| Archive footage, a flashback | **Film Burn**, **Noise**, **Scanlines** | Burn and grain move on their own |
| One brand colour over a picture | **Tint**, or **Duotone** for two | Duotone replaces the picture's colours |

## The 35

Settings by the names `effect.add`, `clip.update` and keyframes use, with their range and the value
an effect starts with (left out: the start is fine). **Moving** effects arrive with two keyframes
(below). A point is `[x, y]` across the picture, `[0, 0]` its top-left and `[1, 1]` its bottom-right.
A colour is `#RRGGBB` (any CSS colour is taken).

**Colour**

| Effect (`type`) | Use it for | Main settings |
|---|---|---|
| Adjust (`color-correction`) | Every colour fix; black and white at `saturation` 0 | `exposure` −5 to 5 (0), `contrast` 0 to 3 (1.1), `saturation` 0 to 3 (1.15), `temperature` −1 to 1 (0.1, warmer up); also `shadows`, `highlights`, `whites`, `blacks`, `tint`, `vibrance` −1 to 1, `pivot` 0 to 1 |
| Tint (`tint`) | A wash of one colour | `color` (#FFFFFF: set yours), `amount` 0 to 1 (0.5) |
| Duotone (`duotone`) | Two brand colours, dark and light | `darkColor` (#14213D), `lightColor` (#FCA311), `threshold` 0 to 1 (0.5) |
| Thermal Vision (`thermal-vision`) | A heat map: energy, science, "where it's hot" | `amount` 0 to 1 (1), `palette` (a list of colours, can't be keyed) |
| Invert (`invert`) | A negative, an X-ray beat | `amount` 0 to 1 (1) |
| Vignette (`vignette`) | Darker corners, the eye to the centre | `amount` 0 to 1 (0.5), `radius` (0.65), `feather` (0.35), `roundness` (1), all 0 to 1; `color` (#000000), `center`; `mode` `color` or `alpha` (corners fade to see-through) |
| Color Key (`color-key`) | Green screen | `keyColor` (#00ff00), `similarity` 0 to 1 (0.18: raise it while green is left), `smoothness` 0 to 1 (0.08), `spillSuppression` 0 to 1 (0.25: the green cast on edges) |

**Blur & Focus**

| Effect (`type`) | Use it for | Main settings |
|---|---|---|
| Blur (`blur`) | Soften the whole picture | `radius` 0 to 100 (12); `horizontal`, `vertical` switches |
| Soft Edge Blur (`linear-progressive-blur`) | Under captions or a title | `start` ([0.5, 0.55]) to `end` ([0.5, 1]) points, `startBlur` (0) to `endBlur` (40), 0 to 200 |
| Focus Blur (`radial-progressive-blur`) | The subject sharp in an oval | `center` ([0.5, 0.4]), `width`, `height` (1), `rotation`, `start` 0 to 1 (0.25, where the blur begins), `startBlur` (0) to `endBlur` (30), 0 to 200 |
| Region Blur (`region-blur`) | Hide one part | `topLeft` ([0.25, 0.15]), `bottomRight` ([0.75, 0.4]), `blurRadius` 0 to 200 (30), `feather` 0 to 200 (10), `roundness` 0 to 1 (0.3) |
| Pixelate (`pixelate`) | Blocks over the whole picture | `blockSize` 1 to 200 (20) |
| Magnify (`magnify`) | A lens on a detail | `center` ([0.5, 0.35]), `magnification` 1 to 10000 % (200), `size` 0 to 4000 px (220), `feather` (6), `opacity` 0 to 1; `shape` `circle` or `square` |
| Zoom Blur (`zoom-blur`) | Speed, impact on a hook | `amount` 0 to 200 (40), `center` (its y counts **from the bottom**, unlike every other point: [0.5, 0.25] zooms from a quarter **up** from the bottom; the editor shows the y as seen), `samples` 1 to 64 (24) |

**Light**

| Effect (`type`) | Use it for | Main settings |
|---|---|---|
| Glow (`glow`) | The picture's bright parts bloom: screens, neon, a product | `radius` 0 to 100 (20), `intensity` 0 to 5 (1), `threshold` 0 to 1 (0.6), `color` |
| Shine (`shine`), moving | A light sweep across | `progress` 0 to 1 (0 → 1), `angle` (30), `haloIntensity` (0.3), `coreIntensity` (0.4) 0 to 1, `haloSigma`, `coreSigma` 1 to 500 (its width) |
| Film Burn (`film-burn`), moving | An old-film burn | `progress` 0 to 1 (0 → 1), `center`, `seed` |

**Texture**

| Effect (`type`) | Use it for | Main settings |
|---|---|---|
| Halftone (`halftone`) | Print dots, a comic or newspaper look | `dotSize`, `dotSpacing` 1 to 200 (8), `rotation` (45), `shape` `circle`, `square` or `line`; `colorMode` `source` (the picture's colours) or `solid` with `dotColor`; `invert` |
| Halftone Linear Gradient (`halftone-linear-gradient`) | Dots growing across the picture | `firstStopDotSize` (starts at 2) to `secondStopDotSize` (40), 0 to 400 (a dot size of 0 leaves the picture **transparent** there); `firstStopPosition`, `secondStopPosition` points; `gridSize` (24); `colorMode` (`solid`: black dots) |
| Chromatic Aberration (`chromatic-aberration`) | A colour-split glitch: tech, error, shock | `amount` 0 to 100 (6), `angle` |
| Scanlines (`scanlines`) | Old TV or monitor lines | `amount` 0 to 1 (0.15), `spacing` 0.1 to 100 (4), `thickness` (1) |
| Gridlines (`gridlines`) | A grid over the picture: blueprint, measuring | `gridSize` 1 to 400 (64), `lineWidth` (2), `lineColor` (#ffffff), `rotation`, `perspective` 0 to 4000 |
| Dot Grid (`dot-grid`) | The picture through dots | `dotSize` 0 to 400 (16), `gridSize` 1 to 400 (20), `invert` |
| Contour Lines (`contour-lines`) | Map-like contour lines: terrain, data | `lineColor`, `lineWidth` 0.1 to 20 (1.5), `spacing` (36), `scale` (220), `complexity`, `smoothness`, `opacity` 0 to 1 |
| Emboss (`emboss`) | A raised, stamped look: coins, stone | `amount` 0 to 1 (0.7), `size` (26), `depth` 0 to 1 (0.75), `lightAngle` (135) |
| Noise (`noise`), moving | Film grain | `amount` 0 to 1 (0.15); `seed` (0 → 1: new grain every frame) |
| Burlap (`burlap`) | Woven cloth, still | `amount` 0 to 1 (0.55), `size` 0.1 to 80 (5), `roughness` (0.7), `color` |
| Speckle (`speckle`) | Dust specks, still | `density` 0 to 1 (0.15), `size` 0 to 50 (4), `randomness` |

**Distort**

| Effect (`type`) | Use it for | Main settings |
|---|---|---|
| Fisheye (`fisheye`) | A lens bulge: action cam, fun | `fieldOfView` 0 to 3.14 (2.5), `center`, `radius` 0.01 to 3 (1), `zoom` 0.1 to 5 (1) |
| Barrel Distortion (`barrel-distortion`) | A gentle lens curve | `amount` 0 to 1 (0.25) |
| Wave (`wave`), moving | A ripple: water, heat, a memory | `amplitude` 0 to 500 (60), `wavelength` 1 to 2000 (240), `direction` `horizontal` or `vertical`; `phase` (0 → π × seconds: a cycle every 2 s) |
| Noise Displacement (`noise-displacement`), moving | A wobbling melt in a circle | `center` ([0.5, 0.5]), `radius` 0.001 to 1 (0.5), `strength` 0 to 200 (36), `grainSize` (8), `feather` (0.25); `seed` (0 → 1) |
| Corner Pin (`corner-pin`) | The picture in perspective: tilted, onto a screen | `topLeft`, `topRight`, `bottomRight`, `bottomLeft` points (0 to 1 of the picture, -1 to 2 allowed): it starts slightly tilted (`topLeft` [0.04, 0.03], `topRight` [0.97, 0], `bottomRight` [1, 1], `bottomLeft` [0, 0.96]); move the corners onto what it should sit on |
| Mirror (`mirror`) | One half reflected onto the other | `direction`, `position` 0 to 1 (0.5), `invert` |
| Pixel Dissolve (`pixel-dissolve`), moving | The picture breaking into blocks | `progress` 0 to 1 (0 → 1), `columns`, `rows` 1 to 400 (10), `feather` (0.15) |

## Add one: `effect.add`

`effect.add` `{itemId, type, params?, id?}` puts one effect at the end of the clip's list with its
start settings, `params` over them. **Give it your own `id`** (letters, digits, `-` and `_`, like
`fx-1a2b3c4d`) when the same edit keys it; left out, one is made, and `doc_print` shows it.

```text
doc_edit({canvas: "s_k3f9qm2t", node: "n_e4t7k2vb", message: "Soft blur under the captions", ops: [
  {name: "effect.add", args: {itemId: "it_photo", type: "linear-progressive-blur", id: "fx-soft", params: {start: [0.5, 0.6], endBlur: 30}}}]})
```

- A number past its range is brought inside it (a Blur `radius` of 300 lands as 100).
- Refused: a type not among the 35 ("That effect isn't available."), a clip that isn't a picture or
  a video ("Effects go on pictures and videos."), a setting the effect hasn't ("That setting doesn't
  apply to this effect."), a value of the wrong kind or a choice it doesn't offer ("That value can't
  be used here."), an id already on the clip.
- The same effect twice on one clip is fine: each has its own id and settings.
- To spread one look over a piece, add it to each scene's picture in one `doc_edit` (one Undo).

## Keyframe a setting

An effect's number, colour or point setting keyframes like a clip's position: `keyframe.upsert`
with `property` `effect.<effectId>.<setting>`, the id from `effects="…"`. Switches, choices and
lists (Thermal Vision's palette) don't: "That setting can't be animated."

- **`atMs` is on the video's clock**, as for every keyframe (inside a scene, add the scene's
  start): where the playhead would be. It must fall on the clip, else "Move the playhead onto the
  clip first". It's stored on the clip's own clock, so the keyframes move with the clip.
- A new effect keyframe is **linear**. For a curve, `item.setAnimation` with the channel's
  `property` (`references/motion.md`); `keyframe.move` and `keyframe.delete` work as for any
  keyframe.
- A number is held inside the setting's range; a colour is stored as `rgba(…)`; a point is
  `[x, y]`.
- `animated` prints it as `<type>.<setting>` (`blur.radius 0s→1.2s`), or `<effectId>.<setting>`
  when the clip has two of that type.

A blur that clears as the voice starts (the b-roll plays from 0 s; the voice starts at 1.2 s), added
and keyed in one edit:

```text
doc_edit({canvas: "s_k3f9qm2t", node: "n_e4t7k2vb", message: "Blur clears as the voice starts", ops: [
  {name: "effect.add", args: {itemId: "it_broll", type: "blur", id: "fx-clear", params: {radius: 30}}},
  {name: "keyframe.upsert", args: {itemId: "it_broll", property: "effect.fx-clear.radius", atMs: 0, value: 30}},
  {name: "keyframe.upsert", args: {itemId: "it_broll", property: "effect.fx-clear.radius", atMs: 1200, value: 0}}]})
```

A lens that moves from one figure on a chart to another (the picture plays from 16.7 s to 22.6 s):

```text
doc_edit({canvas: "s_k3f9qm2t", node: "n_e4t7k2vb", message: "Lens from the first figure to the second", ops: [
  {name: "effect.add", args: {itemId: "it_photo", type: "magnify", id: "fx-zoom", params: {center: [0.3, 0.4], size: 260}}},
  {name: "keyframe.upsert", args: {itemId: "it_photo", property: "effect.fx-zoom.center", atMs: 17000, value: [0.3, 0.4]}},
  {name: "keyframe.upsert", args: {itemId: "it_photo", property: "effect.fx-zoom.center", atMs: 19000, value: [0.7, 0.6]}}]})
```

A colour keys the same way: `property: "effect.fx-tint.color"`, `value: "#D97757"`.

## Change settings, order, on and off, remove: `clip.update`

`clip.update` `{clipId, patch: {effects}}` (the clip's item id is taken) sets the clip's **whole
list**, in draw order: each effect as `{id, type, params}`, with `disabled: true` to turn it off.

- **Send each effect's settings whole.** A setting left out goes back to the effect's own default,
  not its start, and Tint without a colour, Region Blur without its corners or Noise Displacement
  without its centre and radius stops drawing. Keep each `id` and `type` as they are.
- **Removing** an effect is leaving it out: its keyframes go with it, in the same change (one Undo
  brings both back). Moving it up or down, or turning it off, keeps them (an effect that's off keeps
  its keyframes, hidden).
- `clip.update` doesn't check settings as `effect.add` does: copy them from what the effect has.
  Settings aren't printed; read them with a script that only logs (it lands nothing):

```text
doc_script({canvas: "s_k3f9qm2t", node: "n_e4t7k2vb", message: "Read the photo's effects", source: "function render({ video, log }) { log(JSON.stringify(video.open().item('it_photo').clip.effects)) }"})
```

Take the lens off and make the soft blur lighter, keeping it first:

```text
doc_edit({canvas: "s_k3f9qm2t", node: "n_e4t7k2vb", message: "No lens; lighter blur under the captions", ops: [
  {name: "clip.update", args: {clipId: "it_photo", patch: {effects: [
    {id: "fx-soft", type: "linear-progressive-blur", params: {start: [0.5, 0.6], end: [0.5, 1], startBlur: 0, endBlur: 20}}]}}}]})
```

## Moving effects

Six effects arrive playing: `effect.add` gives them two linear keyframes, on the clip's first and
last frame. Change the speed by moving or changing those keyframes; there is no speed setting.

| Effect | Setting | From → to |
|---|---|---|
| Shine, Pixel Dissolve, Film Burn | `progress` | 0 → 1 (swap the values to play it backwards) |
| Noise, Noise Displacement | `seed` | 0 → 1 (new grain every frame) |
| Wave | `phase` | 0 → π × the clip's seconds (a cycle every 2 s) |
| Burlap | — | Stays still (a moving seed makes the weave crawl) |

To play one for part of the clip only (a Shine as the product appears), upsert the two keyframes
where you want them and delete the others.

**A trim doesn't move them.** Shortened, the clip ends before the last keyframe: the sweep stops
partway and `doc_check` warns `KEYFRAME_OUT_OF_RANGE` ("… shine.progress keyframe at 5.88s is
outside the clip (0-3.00s)."). Lengthened, it finishes early and holds. To have it finish at the
new end, key its end value on the clip's last frame (its end less one frame, 33 ms at 30 fps), then
clear what's past the end with `keyframe.delete {itemId, hidden: "after"}`. That clears **every**
setting's keyframes past the end (a scale move's too): key any you keep at the end first.

```text
doc_edit({canvas: "s_k3f9qm2t", node: "n_e4t7k2vb", message: "Shine on the photo", ops: [
  {name: "effect.add", args: {itemId: "it_photo", type: "shine", id: "fx-shine"}}]})
```

```text
doc_edit({canvas: "s_k3f9qm2t", node: "n_e4t7k2vb", message: "Photo cut to 3 s; the shine still finishes", ops: [
  {name: "item.trim", args: {itemId: "it_photo", edge: "end", atMs: 19701}},
  {name: "keyframe.upsert", args: {itemId: "it_photo", property: "effect.fx-shine.progress", atMs: 19667, value: 1}},
  {name: "keyframe.delete", args: {itemId: "it_photo", hidden: "after"}}]})
```

## What stacks badly

Order matters: each effect draws on what the ones before it made.

- **Duotone or Thermal Vision after a colour effect removes it.** They map brightness to their own
  colours, so an Adjust or a Tint before them is lost. Put the colour fix after them, or change the
  Duotone's two colours instead.
- **Halftone Linear Gradient redraws the picture as dots:** a Blur before it is gone. Put it first,
  or use it alone. (Halftone at its start keeps the picture's colours, and what's before it shows.)
- **A Blur after Region Blur blurs everything**, and the hidden part with it; after Noise it smooths
  the grain away.

## When it's refused

| The answer | Means | Do |
|---|---|---|
| "Effects go on pictures and videos." | A text, shape, graphic or captions | Put it on the picture under it, or do it in a graphic's code |
| "That effect isn't available." | Not one of the 35 | Use the 35's `type`s (a brightness fix is Adjust) |
| "That setting doesn't apply to this effect." | A setting it hasn't | The names in the tables above |
| "That value can't be used here." | The wrong kind of value, a choice it doesn't offer | A number, a colour, `[x, y]`, or one of its choices |
| "That setting can't be animated." | A switch, a choice or a list | Change it with `clip.update` |
| "That effect isn't on this clip any more." | A wrong id, or it was removed | `doc_print` and read `effects` |
| "Move the playhead onto the clip first" | `atMs` outside the clip | A time between its start and end, on the video's clock |
| "This setting has too many keyframes." / "This clip has too many animated settings." | 500 keyframes on one setting / 100 animated settings on a clip | Fewer keyframes |
