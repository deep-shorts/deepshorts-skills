# Easing and masks

Part of the `editor` skill ("Where a clip sits, and how it moves": a clip's box and
keyframes). A whole move eased on a curve, and what a clip shows through a mask.

## Easing

`keyframe.upsert` makes linear moves. For a curve, set the property's whole animation at once with
`item.setAnimation`: each keyframe's `atMs` is on the **clip's own** clock (0 is the clip's start),
and `timingToNext` is the curve to the next keyframe: `{kind: "linear", easing: {fn, mode}}` with
`fn` one of linear, ease, quad, cubic, sin, circle, exp, bounce, back, elastic, bezier and `mode` in,
out or inOut; `{kind: "spring", config: {damping, mass, stiffness}}`; or `{kind: "hold"}`. The last
keyframe has none. It replaces the clip's animation, so carry over the channels you keep:

```text
doc_edit({canvas: "s_k3f9qm2t", node: "n_e4t7k2vb", message: "Photo pushes in slowly", ops: [{name: "item.setAnimation",
  args: {itemId: "it_photo", animation: {channels: [{id: "it_photo/transform.scale", property: "transform.scale", keyframes: [
    {id: "it_photo/transform.scale#1", atMs: 0, value: [1, 1], timingToNext: {kind: "linear", easing: {fn: "sin", mode: "inOut"}}},
    {id: "it_photo/transform.scale#2", atMs: 4000, value: [1.12, 1.12]}]}]}}}]})
```

In a `doc_script`, `v.item(id).animate("transform.scale", [{at: 0, value: [1, 1], ease: "cubic-out"}, {at: 4000, value: [1.12, 1.12]}])`
does the same for scale, opacity and volume. A key's `ease` is the curve to the next key: `ease`, `quad`,
`cubic`, `sin`, `circle`, `exp`, `bounce`, `back` or `elastic` with `-in`, `-out` or `-in-out`
(`"sin-in-out"`), or `"linear"`, the default; any other name is refused. `hold: true` keeps the value
until the next key.

## Fading music out

A sound fades by keyframes on `audio.volume`, where **1 is the source as recorded and 0 is
silent** (a clip at `volume={40}` in the text is at 0.4 here). Two keys on the clip: its own level a
second before the end, then 0 just inside the end (50 ms before it: a key on the end itself is
refused, "Move the playhead onto the clip first."). For music at 40 that ends at 16.6 s:

```text
doc_edit({canvas: "s_k3f9qm2t", node: "n_e4t7k2vb", message: "The music fades out", ops: [
  {name: "keyframe.upsert", args: {itemId: "it_music", property: "audio.volume", atMs: 15600, value: 0.4}},
  {name: "keyframe.upsert", args: {itemId: "it_music", property: "audio.volume", atMs: 16550, value: 0}}]})
```

In a `doc_script`, `clip.animate('audio.volume', [{at: 15600, value: 0.4}, {at: 16600, value: 0}])`, on
the clip's own clock (0 is its start), where the end itself is fine. The bed `v.music()` places
already fades out over its last second (`fadeOutMs` changes it). Trim first, then fade: a later
trim doesn't move the keys.

## Masks

A clip shows only what's inside its mask (or outside, `invert: true`). `clip.setMask` takes a
`patch`: `enabled`, `shape` (rect, ellipse, linear, mirror, heart, star), `cx` and `cy` (its centre
in canvas pixels, not the clip's), `width`, `height`, `rotation` (degrees), `feather` (a soft edge
in pixels), `roundness` (a rect's corners). `linear` is one feathered edge and `mirror` a band
between two edges; both turn with `rotation`. With `at` (as `clip.setTransform`'s) it keyframes the
mask; the mask's keyframe properties are `mask.position` (`[cx, cy]`), `mask.size`, `mask.rotation`,
`mask.feather`, `mask.roundness`. A wipe is a `linear` mask whose position moves across the clip; a
picture-in-a-circle is an `ellipse`. A cut-out of a person from a video is a matte (`matte="…"`).
