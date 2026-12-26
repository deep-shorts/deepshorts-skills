# The timeline text: what the engine accepts

Generated from the timeline engine (timeline@2.13.3) by `make skill-reference` in the server: a test fails when this file is stale. Don't edit it by hand.

## Tags and their attributes

| Tag | Attributes |
|---|---|
| `<timeline>` | `aspect` |
| `<scene>` | `id`, `name`, `says`, `start`, `end`, `in`, `out`, `background`, `transition` |
| `<track>` | `name`, `id`, `follow`, `behind`, `magnetic` |
| `<clip>` | `id`, `name`, `src`, `start`, `end`, `in`, `out`, `x`, `y`, `w`, `h`, `opacity`, `rotation`, `effects`, `animated`, `volume`, `pitch`, `keepPitch`, `matte`, `pending` |
| `<image>` | `id`, `name`, `src`, `start`, `end`, `x`, `y`, `w`, `h`, `opacity`, `rotation`, `effects`, `animated`, `matte`, `pending` |
| `<audio>` | `id`, `name`, `src`, `start`, `end`, `in`, `out`, `animated`, `volume`, `pitch`, `keepPitch`, `pending` |
| `<text>` | `id`, `name`, `text`, `style`, `start`, `end`, `x`, `y`, `w`, `h`, `opacity`, `rotation`, `animated`, `matte`, `pending` |
| `<shape>` | `id`, `name`, `start`, `end`, `x`, `y`, `w`, `h`, `opacity`, `rotation`, `animated`, `matte`, `pending` |
| `<code>` | `id`, `name`, `ref`, `inputs`, `defaults`, `min`, `elements`, `set`, `segment`, `start`, `end`, `x`, `y`, `w`, `h`, `opacity`, `rotation`, `animated`, `volume`, `matte`, `pending` |
| `<captions>` | `id`, `name`, `src`, `graphic`, `segments`, `start`, `end`, `in`, `out`, `x`, `y`, `w`, `h`, `animated`, `pending` |

## What each attribute takes

| Attribute | Takes |
|---|---|
| `aspect` | `aspect` is two whole numbers, like aspect="9:16". |
| `id` | `id` is quoted text, like id="i7". Leave it out for something new. |
| `name` | `name` is quoted text. |
| `says` | `says` is quoted text. |
| `background` | `background` is a scene's backdrop, a colour or gradient in quotes, like background="#112233" or background="linear-gradient(180deg, #0B1E3F, #1B4F8C)", or {null} to take it off. |
| `text` | `text` is quoted text. |
| `src` | `src` is a name from the header's media list, in quotes, or a variable in braces, like src={music}. |
| `ref` | `ref` is a name in quotes. |
| `matte` | `matte` is a name from the header's media list, in quotes, or {null} to clear it. |
| `start` | `start` is a number of seconds, zero or more. |
| `end` | `end` is a number of seconds, zero or more. |
| `in` | `in` is a number of seconds, zero or more. |
| `out` | `out` is a number of seconds, zero or more. |
| `volume` | `volume` is 0 to 100, like volume={80} for a voice or volume={15} for music under it. |
| `x` | `x` is the box's left edge in pixels, like x={90}. |
| `y` | `y` is the box's top edge in pixels, like y={700}. |
| `w` | `w` is the box's width in pixels, more than 0, like w={900}. |
| `h` | `h` is the box's height in pixels, more than 0, like h={200}. |
| `opacity` | `opacity` is 0 to 1, like opacity={0.5}. |
| `rotation` | `rotation` is in degrees, like rotation={-8}. |
| `animated` | `animated` only reports keyframes, in quotes. Change keyframes with keyframe.upsert. |
| `effects` | `effects` only reports effects. Add one with effect.add, change one with clip.update. |
| `pitch` | `pitch` is a percent from 50 to 200, like pitch={120}. |
| `keepPitch` | `keepPitch` is true or false. |
| `behind` | `behind` is true or false. |
| `magnetic` | `magnetic` is true or false: it's the track's own, shown, not set here. |
| `follow` | `follow` is the recording a captions track follows, a name from the header's media list in quotes, like follow="voice", or {null} for the captions' own timing. |
| `style` | `style` is an object in double braces, like style={{ fontSize: 80 }}. |
| `set` | `set` is an object in double braces, like set={{ title: "New" }}. |
| `graphic` | `graphic` is the caption style that draws the captions and its settings, like graphic={{ ref: "highlight-box", inputs: { mark: "underline" }, text: { accent: "#FFD400" }, keywords: ["sound", "focus"] }} (`keywords` a list of words; its colours are the Text style's, `text`). |
| `segments` | `segments` gives segments their own caption style by id: { inputs, text } varies the track's, { ref, inputs } is another style, {} the track's, null clears it, like segments={{ "segment:w_k3f9qm2t": { text: { accent: "#FF3B30" } } }}. |
| `segment` | `segment` pins the graphic to a caption segment: the captions' id and the segment's, like segment={{ caption: "i_captions", segment: "segment:w_k3f9qm2t" }}, or {null} to unpin it. |
| `inputs` | `inputs` is the graphic's values by name, an object in double braces, like inputs={{ "model": "Omni Flash" }}. |
| `defaults` | `defaults` only shows the inputs the graphic declares and this clip doesn't set. Set one in `inputs`. |
| `min` | `min` only shows the graphic's shortest length, in seconds. It's read only. |
| `elements` | `elements` only shows the names `set` takes, the graphic's elements. It's read only. |
| `pending` | `pending` is on its own, or "planned", "generating" or "failed". |
| `transition` | `transition` needs a name, like transition={{ ref: "fade", duration: 0.5 }}, its settings in `params`, like transition={{ ref: "whip-pan", duration: 0.87, params: { blur: 40 } }}, its sound in `sound`, like sound: { src: "rip", volume: 40, in: 0.1, out: 0.9 } (a name from the header's media list, 0 to 100, seconds on the sound) or sound: null for none, or {null} to clear it. |

## A text's style

| Field | Takes | A new text's |
|---|---|---|
| `fontFamily` | A text's fontFamily is a font's name, such as "Inter". | `"Inter"` |
| `fontSize` | A text's fontSize is a number of pixels above 0. | `64` |
| `fontWeight` | A text's fontWeight is a number from 100 to 1000 (400 regular, 700 bold). | `700` |
| `lineHeight` | A text's lineHeight is a number above 0 (1.2 is usual). | `1.2` |
| `letterSpacing` | A text's letterSpacing is a number of pixels (0 is usual). | `0` |
| `color` | A text's color is a colour such as "#FFFFFF". | `"#FFFFFF"` |
| `textAlign` | A text's textAlign is "left", "center" or "right". | `"center"` |
| `stroke` | A text's outline is stroke: {width, color}, such as { width: 4, color: "#000000" }. | `{"width":0,"color":"#FFFFFF"}` |
| `background` | A text's background is a box: {color, paddingX?, cornerRadius?} in pixels, such as { color: "#F2CB6B", paddingX: 24, cornerRadius: 12 }, or null for none. | `null` |

A box's sides left out are a new box's: `{"paddingX":24,"cornerRadius":12}`.

## Keyframes (`keyframe.upsert`: itemId, property, atMs on the timeline in ms, value)

| Property | Value | Clips | Rest value |
|---|---|---|---|
| `transform.position` | tuple2 | image, video, text, code, shape, group | `[0,0]` |
| `transform.scale` | tuple2 (min 0.01; negative mirrors) | image, video, text, code, shape, group | `[1,1]` |
| `transform.rotation` | number | image, video, text, code, shape, group | `0` |
| `transform.opacity` | number | image, video, text, code, shape, group | `1` |
| `mask.position` | tuple2 | image, video, text, code, shape, group | `[0,0]` |
| `mask.rotation` | number | image, video, text, code, shape, group | `0` |
| `mask.roundness` | number (min 0) | image, video, text, code, shape, group | `0` |
| `mask.size` | tuple2 (min 0) | image, video, text, code, shape, group | `[0,0]` |
| `mask.feather` | number (min 0) | image, video, text, code, shape, group | `0` |
| `mask.choke` | number | image, video, text, code, shape, group | `0` |
| `audio.volume` | number (min 0, max 2) | audio | `1` |
| `shape.fill.color` | color | shape | `"rgba(255, 255, 255, 1)"` |
| `shape.fill.opacity` | number (min 0, max 1) | shape | `1` |
| `shape.stroke.color` | color | shape | `"rgba(255, 255, 255, 1)"` |
| `shape.stroke.opacity` | number (min 0, max 1) | shape | `1` |
| `shape.stroke.width` | number (min 0) | shape | `4` |
| `shape.geometry.roundness` | number (min 0, max 0.5) | shape | `0` |
| `shape.geometry.headLength` | number (min 0.01, max 0.99) | shape | `0.01` |
| `shape.geometry.headWidth` | number (min 0.01, max 1) | shape | `0.01` |
| `shape.geometry.shaftWidth` | number (min 0.01, max 1) | shape | `0.01` |
| `shape.geometry.innerRadius` | number (min 0.01, max 1) | shape | `0.01` |
| `shape.geometry.curvature` | number (min 0, max 1) | shape | `0` |
| `shape.geometry.sweep` | number (min 0, max 1) | shape | `0` |
| `shape.geometry.startAngle` | number | shape | `null` |
| `shape.geometry.pointerPosition` | number (min 0, max 1) | shape | `0` |
| `shape.geometry.pointerLength` | number (min 0, max 0.5) | shape | `0` |
| `shape.geometry.pointerWidth` | number (min 0.01, max 1) | shape | `0.01` |
| `effect.<effectId>.<setting>` | a number, a colour or a point [x, y], by the setting (within its range) | image, video | the effect's own |

An effect's setting (timeline@2.8.0): its id from `effects` on the clip's line, its setting by the catalogue's name, like `effect.fx-3a9c1e07.radius`. Switches, choices and lists don't animate. `effect.add` {itemId, type, params?} adds an offered effect with its starting settings; Shine, Pixel Dissolve, Film Burn, Noise, Noise Displacement and Wave arrive moving (two keyframes). A new effect keyframe is linear.

## A graphic clip's inputs

`inputs` are its values by name; `defaults` (read only) are what the graphic declares and the clip doesn't set; `set` changes a part. A video or audio input may be a clip `{ src, start, end }`, seconds into the file:

- `{"src":"talk","start":-2}`: The clip for "clip" starts at -2 s: a start is 0 s or later.
- `{"src":"talk","start":18,"end":12.4}`: The clip for "clip" ends at 12.4 s, before it starts (18 s): give an end after the start.
- `{"src":"talk","start":"12"}`: The clip for "clip" needs its file in `src`, and its start and end in seconds, as numbers.

## What the check says

| Code | Severity |
|---|---|
| `OVERLAP` | error |
| `TRIM_EXCEEDS_SOURCE` | error |
| `HOLD_STEP` | warning |
| `KEYFRAME_OUT_OF_RANGE` | warning |
| `BLACK_FRAME` | error |
| `EMPTY_FRAME` | warning |
| `INVISIBLE_CLIP` | warning |
| `OFFSCREEN_CLIP` | warning |
| `AUDIO_PAST_END` | warning |
| `LETTERBOX` | warning |
| `EMPTY_TRACK` | info |
| `COVERED` | warning |
| `STATIC_SHOT_LONG` | info |
| `MUSIC_OVER_VOICE` | info |
| `QUIET_VOICE` | warning |
| `HARD_TO_READ` | warning |
| `GRAPHIC_TOO_SHORT` | warning |
| `PART_FROM_INPUT` | warning |
| `CLIP_PAST_FILE` | warning |
| `TEXT_OVERFLOWS` | warning |
| `TEXT_WRAPS` | info |
| `VARIABLE_NOT_USED` | warning |
| `LINK_CAPTION_GONE` | warning |
| `LINK_WORDS_GONE` | warning |
| `CAPTION_SOURCE_GONE` | warning |
| `CAPTION_NOT_FOLLOWING` | info |
| `CAPTION_STYLE_BROKEN` | warning |
| `CAPTION_TEXT_SHRUNK` | warning |
| `TRANSITION_SOUND_MISSING` | warning |
| `CLIP_NODE_GONE` | warning |
| `PICTURE_AS_VIDEO` | error |
| `SAFE_ZONE` | warning |
| `CUT_OFF_BEAT` | info |
| `SLOW_OPENING` | info |

## Wrong, then right

Each wrong line is what agents wrote; the words are what the engine answers it, then the line it takes.

### A graphic names its node with `ref`

```text
wrong: <code name="Title" src="title_card" start={0} end={3} />
right: <code name="Title" ref="title_card" start={0} end={3} />
```

The engine: refused: "<code> has no `src`. <code> names its graphic with `ref`."

### A clip's cut-out is its `matte`; `set` is only a graphic's

```text
wrong: <clip name="Speaker" src="talk" start={0} end={3} in={0} out={3} set={{ mask: "talk_cut" }} />
right: <clip name="Speaker" src="talk" start={0} end={3} in={0} out={3} matte="talk_cut" />
```

The engine: refused: "<clip> has no `set`. It takes: id, name, src, start, end, in, out, x, y, w, h, opacity, rotation, effects, animated, volume, pitch, keepPitch, matte, pending."

### Keyframes are ops; `animated` only reports them

```text
wrong: <text name="Sky" text="SKY" start={0} end={3} animation="x" />
right: <text name="Sky" text="SKY" start={0} end={3} />
```

The engine: refused: "<text> has no `animation`. It takes: id, name, text, style, start, end, x, y, w, h, opacity, rotation, animated, matte, pending." (then {name: "keyframe.upsert", args: {itemId, property: "transform.position", atMs, value: [x, y]}})

### A text's font settings go in its style

```text
wrong: <text name="Hook" text="Why it works" start={0} end={3} fontSize={64} />
right: <text name="Hook" text="Why it works" start={0} end={3} style={{ fontSize: 64 }} />
```

The engine: refused: "<text> has no `fontSize`. A text's fontSize goes in its style: style={{ fontSize: … }}."

### A text's background is a box, never a bare colour

```text
wrong: <text name="Tag" text="RAW" start={0} end={3} style={{ background: "#1C1B1A" }} />
right: <text name="Tag" text="RAW" start={0} end={3} style={{ background: { color: "#1C1B1A", paddingX: 24, cornerRadius: 12 } }} />
```

The engine: refused: "@Tag: A text's background is a box: {color, paddingX?, cornerRadius?} in pixels, such as { color: "#F2CB6B", paddingX: 24, cornerRadius: 12 }, or null for none, not "#1C1B1A"."

### A clip ends at `end`, not after a `duration`

```text
wrong: <clip name="Speaker" src="talk" start={0} duration={3} in={0} out={3} />
right: <clip name="Speaker" src="talk" start={0} end={3} in={0} out={3} />
```

The engine: refused: "<clip> has no `duration`. Write where it ends, `end`, in seconds from the same clock as `start`."

### A graphic's words go in its inputs, not over the part that shows one

```text
wrong: <code name="Card" ref="title_card" start={0} end={3} set={{ model: { text: "Omni Flash" } }} />
right: <code name="Card" ref="title_card" start={0} end={3} inputs={{ model: "Omni Flash" }} />
```

The engine: warns: "PART_FROM_INPUT (warning): @Card: model's text comes from the input `model`. Set the input instead (values.model), and take the part's text off."

### A piece of a video ends after it starts, in seconds

```text
wrong: <code name="Card" ref="title_card" start={0} end={3} inputs={{ clip: { src: "talk", start: 18, end: 12.4 } }} />
right: <code name="Card" ref="title_card" start={0} end={3} inputs={{ clip: { src: "talk", start: 12.4, end: 18 } }} />
```

The engine: refused: "The clip for "clip" ends at 12.4 s, before it starts (18 s): give an end after the start."

### A Library element's words are its elements, by the names `elements` prints (timeline@1.12.0)

```text
wrong: <code name="Hook" ref="text_in" start={0} end={3} inputs={{ text: "Launch day." }} />
right: <code name="Hook" ref="text_in" start={0} end={3} set={{ Text: { text: "Launch day." } }} />
```

The engine: refused: "@Hook: this graphic has no input "text". Its inputs: look (Style), speed (Speed). Its words are its elements: set={{ Text: { text: "…" } }}."

### A Style is set by its value, not its label (timeline@1.12.0)

```text
wrong: <code name="Hook" ref="text_in" start={0} end={3} inputs={{ look: "Soft blur" }} />
right: <code name="Hook" ref="text_in" start={0} end={3} inputs={{ look: "soft_blur" }} />
```

The engine: refused: "@Hook: "Soft blur" isn't an option for look (Style). Use one of: "rise" (Rise), "soft_blur" (Soft blur), "pop" (Pop)."

### A text's words fit its box

```text
wrong: <text name="Label" text="Available in the Gemini app" start={0} end={3} x={140} y={600} w={800} h={110} style={{ fontSize: 64, fontWeight: 800, background: { color: "#F2CB6B" } }} />
right: <text name="Label" text="Available in the Gemini app" start={0} end={3} x={140} y={600} w={800} h={180} style={{ fontSize: 64, fontWeight: 800, background: { color: "#F2CB6B" } }} />
```

The engine: warns: "TEXT_OVERFLOWS (warning): @Label: its words take 2 lines but its box fits 1, so the rest is cut off. Make the box taller or wider (h, w), or the text shorter or smaller."
