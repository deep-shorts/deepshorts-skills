# The timeline's operations

Generated from the timeline engine's operations file by `make skill-reference` in the server: a test fails when this file is stale. Don't edit it by hand.

`doc_edit` and `doc_check` take `ops` as `{name, args}`; a script's `v.op(name, args)` takes the same. Needed arguments first, the rest in [brackets]; (ms) marks milliseconds. A field `by` a key takes the fields of the kind that key names. A refused operation answers `Edit N of M` with what it takes and what you sent.

## `canvas.update`: Change project settings

- `patch`: object
  - [`width`]: number
  - [`height`]: number
  - [`fps`]: 24 | 30 | 60
  - [`background`]: string

## `caption.addTrack`: Add captions

- `name`: string
- `ref`: `ds://${string}`
- `start`: number
- `durationMs`: number (ms)
- [`trimStart`]: number
- [`graphic`]: object
  - `source`: CodeSource
  - `values`: Record<string, unknown>
  - [`text`]: CaptionTextStyle
  - [`keywords`]: string[]
  - [`look`]: `ds://${string}`
- [`position`]: "top" | "bottom"
- [`id`]: string
- [`clipId`]: string
- [`source`]: `ds://${string}` | null

## `caption.edit`: Edit captions

- `clipId`: string
- `edit`: object, by `kind`:
  - `kind: "hideWords"`
    - `tokenIds`: string[]
    - `hidden`: boolean
  - `kind: "retime"`
    - `tokenId`: string
    - [`startMs`]: number | null (ms)
    - [`endMs`]: number | null (ms)
  - `kind: "split" | "merge" | "join" | "newLine"`
    - `tokenId`: string

## `caption.reflow`: Reflow captions

- `policy`: object
  - [`maxWordsPerSegment`]: number
  - [`maxDurationMs`]: number (ms)
  - [`pauseThresholdMs`]: number (ms)
- and one of, 1:
  - `clipId`: string
- and one of, 2:
  - `trackId`: string

## `caption.setGraphic`: Change caption style

- `graphic`: object
  - `source`: CodeSource
  - `values`: Record<string, unknown>
  - [`text`]: CaptionTextStyle
  - [`keywords`]: string[]
  - [`look`]: `ds://${string}` | null
- and one of, 1:
  - `clipId`: string
- and one of, 2:
  - `trackId`: string

## `caption.setLayout`: Move captions

- `layout`: object
  - [`x`]: number
  - [`y`]: number
  - [`width`]: number
  - [`height`]: number
- and one of, 1:
  - `clipId`: string
- and one of, 2:
  - `trackId`: string

## `caption.setSegmentGraphic`: Change a caption segment's style

- `clipId`: string
- `segmentId`: string
- `graphic`: object
  - [`source`]: object | object
  - [`values`]: Record<string, unknown>
  - [`text`]: CaptionTextStyle

## `caption.syncSource`: Sync captions to source

- `trackId`: string
- `source`: `ds://${string}` | null

## `caption.toggleSegment`: Hide caption segment

- `clipId`: string
- `segmentId`: string

## `caption.update`: Edit caption words

- `clipId`: string
- `words`: Record<string, object | null>
  - each value: object | null
    - [`text`]: string
    - [`emoji`]: string

## `clip.rename`: Rename clip

- `clipId`: string
- `name`: string

## `clip.replaceRef`: Replace media

- `clipId`: string
- `ref`: `ds://${string}`
- [`itemId`]: string
- [`sourceDurationMs`]: number (ms)
- [`minMs`]: number | null (ms)

## `clip.setMask`: Change mask

- and one of, 1:
  - `clipId`: string
  - `patch`: object
    - [`width`]: number
    - [`height`]: number
    - [`shape`]: "linear" | "rect" | "ellipse" | "mirror" | "heart" | "star"
    - [`rotation`]: number
    - [`source`]: "shape" | "matte"
    - [`enabled`]: boolean
    - [`cx`]: number
    - [`cy`]: number
    - [`feather`]: number
    - [`roundness`]: number
    - [`invert`]: boolean
    - [`matte`]: object
- and one of, 2:
  - `itemId`: string
  - `patch`: object
    - [`width`]: number
    - [`height`]: number
    - [`shape`]: "linear" | "rect" | "ellipse" | "mirror" | "heart" | "star"
    - [`rotation`]: number
    - [`source`]: "shape" | "matte"
    - [`enabled`]: boolean
    - [`cx`]: number
    - [`cy`]: number
    - [`feather`]: number
    - [`roundness`]: number
    - [`invert`]: boolean
    - [`matte`]: object
  - `at`: object
    - `property`: "transform.position" | "transform.scale" | "transform.rotation" | "transform.opacity" | "mask.position" | "mask.size" | "mask.rotation" | "mask.feather" | "mask.roundness" | "mask.choke" | "audio.volume" | "shape.fill.color" | "shape.fill.opacity" | "shape.stroke.color" | "shape.stroke.opacity" | "shape.stroke.width" | "shape.geometry.roundness" | "shape.geometry.headLength" | "shape.geometry.headWidth" | "shape.geometry.shaftWidth" | "shape.geometry.innerRadius" | "shape.geometry.curvature" | "shape.geometry.sweep" | "shape.geometry.startAngle" | "shape.geometry.pointerPosition" | "shape.geometry.pointerLength" | "shape.geometry.pointerWidth" | `effect.${string}.${string}`
    - `atMs`: number (ms)
    - `value`: string | number | [number, number]
- and one of, 3:
  - `itemId`: string
  - `clearAnimation`: true

## `clip.setTransform`: Move or resize clip

- and one of, 1:
  - `clipId`: string
  - `patch`: object
    - [`x`]: number
    - [`y`]: number
    - [`width`]: number
    - [`height`]: number
    - [`scaleX`]: number
    - [`scaleY`]: number
    - [`rotation`]: number
    - [`opacity`]: number
    - [`lockAspectRatio`]: boolean
- and one of, 2:
  - `patches`: Record<string, object>
    - each value: object
      - [`x`]: number
      - [`y`]: number
      - [`width`]: number
      - [`height`]: number
      - [`scaleX`]: number
      - [`scaleY`]: number
      - [`rotation`]: number
      - [`opacity`]: number
      - [`lockAspectRatio`]: boolean
- and one of, 3:
  - `itemId`: string
  - `patch`: object
    - [`x`]: number
    - [`y`]: number
    - [`width`]: number
    - [`height`]: number
    - [`scaleX`]: number
    - [`scaleY`]: number
    - [`rotation`]: number
    - [`opacity`]: number
    - [`lockAspectRatio`]: boolean
  - `at`: object
    - `property`: "transform.position" | "transform.scale" | "transform.rotation" | "transform.opacity" | "mask.position" | "mask.size" | "mask.rotation" | "mask.feather" | "mask.roundness" | "mask.choke" | "audio.volume" | "shape.fill.color" | "shape.fill.opacity" | "shape.stroke.color" | "shape.stroke.opacity" | "shape.stroke.width" | "shape.geometry.roundness" | "shape.geometry.headLength" | "shape.geometry.headWidth" | "shape.geometry.shaftWidth" | "shape.geometry.innerRadius" | "shape.geometry.curvature" | "shape.geometry.sweep" | "shape.geometry.startAngle" | "shape.geometry.pointerPosition" | "shape.geometry.pointerLength" | "shape.geometry.pointerWidth" | `effect.${string}.${string}`
    - `atMs`: number (ms)
    - `value`: string | number | [number, number]

## `clip.update`: Change clip

- `clipId`: string
- `patch`: Record<string, unknown>

## `code.applyLook`: Apply look

- `clipId`: string
- `look`: `ds://${string}`
- `base`: `ds://${string}`
- `values`: Record<string, unknown>
- [`elements`]: Record<string, object>
  - each value: object
    - [`text`]: string
    - [`link`]: WordLink
    - [`typography`]: Partial<TypographyStyle>
    - [`items`]: (string | Record<string, string | number | WordLink>)[]
    - [`src`]: string | object
    - [`trimStart`]: number
    - [`trimEnd`]: number
    - [`rate`]: number
    - [`fit`]: "cover" | "contain" | "fill"
    - [`gain`]: number
    - [`at`]: number
    - [`offset`]: object
    - [`scale`]: number
    - [`rotation`]: number
    - [`hidden`]: boolean
    - [`surface`]: SurfaceStyle
    - [`box`]: BoxStyle

## `code.detachWords`: Detach from captions

- `clipId`: string

## `code.linkWords`: Link graphic to words

- `clipId`: string
- `target`: object
  - `part`: string
  - or, 1:
  - or, 2:
    - `row`: number
    - `field`: "at"
- `link`: object
  - `caption`: string
  - `words`: [string, string]
  - [`segment`]: string
  - [`own`]: true
  - [`fromMs`]: number (ms)
  - [`toMs`]: number (ms)
- [`beforeMs`]: number (ms)
- [`afterMs`]: number (ms)

## `code.pinSegment`: Pin graphic to a caption segment

- `clipId`: string
- `caption`: string
- `segment`: string | number | null

## `code.resetOverride`: Reset graphic element

- `clipId`: string
- `elementId`: string

## `code.setLinkOwn`: Use my own words

- `clipId`: string
- `target`: object
  - `part`: string
  - or, 1:
  - or, 2:
    - `row`: number
    - `field`: "at"
- `own`: boolean

## `code.setOverride`: Change graphic element

- `clipId`: string
- `elementId`: string
- `patch`: object
  - [`text`]: string | null
  - [`link`]: WordLink | null
  - [`items`]: (string | Record<string, string | number | WordLink>)[] | null
  - [`src`]: string | object | null
  - [`trimStart`]: number | null
  - [`trimEnd`]: number | null
  - [`rate`]: number | null
  - [`fit`]: "cover" | "contain" | "fill" | null
  - [`gain`]: number | null
  - [`at`]: number | null
  - [`offset`]: object | null
  - [`scale`]: number | null
  - [`rotation`]: number | null
  - [`hidden`]: boolean | null
  - [`typography`]: object | null
  - [`surface`]: object | null
  - [`box`]: object | null

## `code.setValues`: Change graphic inputs

- `clipId`: string
- `values`: Record<string, unknown>

## `cut.pause`: Set a pause

- `words`: string
- `afterMs`: number (ms)
- `beforeMs`: number (ms)
- `lengthMs`: number | "keep" (ms)

## `cut.restore`: Bring words back

- `words`: string
- `fromMs`: number (ms)
- `toMs`: number (ms)

## `cut.strike`: Strike words

- `words`: string
- `fromMs`: number (ms)
- `toMs`: number (ms)

## `doc.replace`: Restore project

- `doc`: object
  - `version`: 2
  - `id`: string
  - `canvas`: CanvasConfig
  - `tracks`: Track[]
  - `items`: Record<string, TrackItem>
  - `clips`: Record<string, Clip>
  - `variables`: Record<string, Variable>
  - `anchors`: Record<string, Anchor>
  - [`cut`]: CutRecord

## `effect.add`: Add effect

- `itemId`: string
- `type`: string
- [`params`]: Record<string, unknown>
- [`id`]: string

## `item.add`: Add clip

- `clip`: object, by `type`:
  - `id`: string
  - `name`: string
  - `type: "audio"`
    - `ref`: `ds://${string}`
    - `volume`: number
    - `muted`: boolean
    - [`pitch`]: number
    - [`keepPitch`]: boolean
  - `type: "caption"`
    - `ref`: `ds://${string}`
    - `changes`: CaptionChanges
    - `graphic`: CaptionGraphic
    - `layout`: CaptionLayout
    - `segmentation`: CaptionSegmentationPolicy
  - `type: "code"`
    - `source`: CodeSource
    - `values`: Record<string, unknown>
    - `overrides`: Record<string, ElementOverride>
    - `transform`: Transform
    - [`mask`]: ClipMask
    - [`volume`]: number
    - [`muted`]: boolean
    - [`minMs`]: number (ms)
    - [`follow`]: WordFollow
    - [`segment`]: SegmentPin
    - [`look`]: `ds://${string}`
  - `type: "image"`
    - `ref`: `ds://${string}`
    - `transform`: Transform
    - `effects`: ClipEffectInstance[]
    - `fit`: "cover" | "contain" | "fill"
    - [`mask`]: ClipMask
    - [`cornerRadius`]: number
  - `type: "scene"`
    - `transform`: Transform
    - [`says`]: string
    - [`sourceStartMs`]: number (ms)
    - [`sourceEndMs`]: number (ms)
    - [`kind`]: string
    - [`background`]: string
    - [`mask`]: ClipMask
  - `type: "shape"`
    - `shape`: ShapeProps
    - `transform`: Transform
    - [`mask`]: ClipMask
  - `type: "text"`
    - `text`: string
    - `style`: TextStyle
    - `transform`: Transform
    - [`mask`]: ClipMask
  - `type: "video"`
    - `ref`: `ds://${string}`
    - `transform`: Transform
    - `effects`: ClipEffectInstance[]
    - `volume`: number
    - `muted`: boolean
    - `fit`: "cover" | "contain" | "fill"
    - [`pitch`]: number
    - [`keepPitch`]: boolean
    - [`mask`]: ClipMask
    - [`cornerRadius`]: number
- `item`: object
  - `id`: string
  - `clipId`: string
  - `start`: number
  - `duration`: number
  - `trimStart`: number
  - `playbackRate`: number
  - [`loop`]: boolean
  - [`animation`]: TrackItemAnimation
  - [`transitionToNext`]: TransitionSpec
  - [`pending`]: Pending
- [`trackId`]: string
- [`newTrack`]: object
  - [`id`]: string
  - [`name`]: string
  - [`position`]: "top" | "bottom"
  - [`sceneId`]: string
  - [`overlay`]: boolean
  - [`behind`]: boolean

## `item.delete`: Delete clips

- `itemIds`: string[]

## `item.duplicate`: Duplicate clip

- `itemId`: string
- [`newItemId`]: string
- [`newTrack`]: object
  - [`id`]: string
  - [`name`]: string
  - [`position`]: "top" | "bottom"

## `item.move`: Move clip

- `itemId`: string
- [`start`]: number
- [`trackId`]: string
- [`newTrack`]: object
  - [`id`]: string
  - [`name`]: string
  - [`position`]: "top" | "bottom"
  - [`sceneId`]: string
  - [`overlay`]: boolean
  - [`behind`]: boolean

## `item.setAnimation`: Change animation

- `itemId`: string
- `animation`: object
  - `channels`: AnimationChannel[]
  - [`timeOffsetMs`]: number (ms)

## `item.split`: Split clip

- `itemId`: string
- `atMs`: number (ms)
- [`newItemId`]: string

## `item.trim`: Trim clip

- `itemId`: string
- `edge`: "start" | "end"
- `atMs`: number (ms)
- [`sourceDurationMs`]: number | null (ms)

## `item.update`: Change clip timing

- `itemId`: string
- `patch`: object
  - [`trimStart`]: number
  - [`start`]: number
  - [`duration`]: number
  - [`playbackRate`]: number
  - [`loop`]: boolean
- [`sourceDurationMs`]: number | null (ms)

## `keyframe.delete`: Delete keyframe

- `itemId`: string
- and one of, 1:
  - `property`: "transform.position" | "transform.scale" | "transform.rotation" | "transform.opacity" | "mask.position" | "mask.size" | "mask.rotation" | "mask.feather" | "mask.roundness" | "mask.choke" | "audio.volume" | "shape.fill.color" | "shape.fill.opacity" | "shape.stroke.color" | "shape.stroke.opacity" | "shape.stroke.width" | "shape.geometry.roundness" | "shape.geometry.headLength" | "shape.geometry.headWidth" | "shape.geometry.shaftWidth" | "shape.geometry.innerRadius" | "shape.geometry.curvature" | "shape.geometry.sweep" | "shape.geometry.startAngle" | "shape.geometry.pointerPosition" | "shape.geometry.pointerLength" | "shape.geometry.pointerWidth" | `effect.${string}.${string}`
  - `atMs`: number (ms)
- and one of, 2:
  - `hidden`: "before" | "after"

## `keyframe.move`: Move keyframe

- `itemId`: string
- `keyframeIds`: string[]
- `atMs`: number (ms)
- [`value`]: string | number | [number, number]

## `keyframe.setTiming`: Change keyframe timing

- `itemId`: string
- `keyframeIds`: string[]
- `timing`: object, by `kind`:
  - `kind: "hold"`
  - `kind: "linear"`
    - [`easing`]: EasingSpec
  - `kind: "spring"`
    - [`config`]: object
    - [`durationRestThreshold`]: number

## `keyframe.upsert`: Set keyframe

- `itemId`: string
- `property`: "transform.position" | "transform.scale" | "transform.rotation" | "transform.opacity" | "mask.position" | "mask.size" | "mask.rotation" | "mask.feather" | "mask.roundness" | "mask.choke" | "audio.volume" | "shape.fill.color" | "shape.fill.opacity" | "shape.stroke.color" | "shape.stroke.opacity" | "shape.stroke.width" | "shape.geometry.roundness" | "shape.geometry.headLength" | "shape.geometry.headWidth" | "shape.geometry.shaftWidth" | "shape.geometry.innerRadius" | "shape.geometry.curvature" | "shape.geometry.sweep" | "shape.geometry.startAngle" | "shape.geometry.pointerPosition" | "shape.geometry.pointerLength" | "shape.geometry.pointerWidth" | `effect.${string}.${string}`
- `atMs`: number (ms)
- `value`: string | number | [number, number]

## `pending.fail`: Mark clip as failed

- `itemId`: string
- `error`: string

## `pending.fill`: Fill in clip

- `itemId`: string
- [`ref`]: `ds://${string}`
- [`durationMs`]: number (ms)

## `pending.set`: Mark clip as in progress

- `itemId`: string
- `pending`: object
  - `state`: "planned" | "generating" | "failed"
  - `label`: string
  - [`progress`]: number
  - [`jobId`]: string
  - [`error`]: string

## `scene.add`: Add scene

- [`afterId`]: string | null
- [`id`]: string
- [`name`]: string
- [`durationMs`]: number (ms)

## `scene.delete`: Delete scene

- `id`: string

## `scene.make`: Move to new scene

- `itemIds`: string[]
- [`id`]: string
- [`name`]: string

## `scene.merge`: Merge scenes

- `id`: string

## `scene.move`: Move scene

- `id`: string
- `toIndex`: number

## `scene.split`: Split scene

- `atMs`: number (ms)
- [`newSceneId`]: string

## `scene.trim`: Trim scene

- `id`: string
- `edge`: "start" | "end"
- `durationMs`: number (ms)

## `shape.update`: Change shape

- `clipId`: string
- `patch`: object
  - [`geometry`]: object | object | object | object | object | object | object
  - [`fill`]: Partial<ShapeFill>
  - [`stroke`]: Partial<ShapeStroke>

## `track.add`: Add track

- `kind`: "audio" | "visual"
- [`sceneId`]: string
- [`behind`]: boolean
- [`id`]: string
- [`name`]: string
- [`position`]: "top" | "bottom"

## `track.delete`: Delete track

- `trackId`: string

## `track.rename`: Rename track

- `trackId`: string
- `name`: string

## `track.reorder`: Reorder tracks

- `trackId`: string
- `toIndex`: number

## `track.setHidden`: Hide track

- `trackId`: string
- `hidden`: boolean

## `track.setMagnetic`: Join clips

- `trackId`: string
- `magnetic`: boolean

## `track.setMuted`: Mute track

- `trackId`: string
- `muted`: boolean

## `track.setVolume`: Set track volume

- `trackId`: string
- `volume`: number

## `transition.remove`: Remove transition

- `itemId`: string

## `transition.set`: Add transition

- `itemId`: string
- `spec`: object
  - `type`: "fade" | "slide" | "wipe" | "flip" | "clock-wipe" | "iris" | "none" | "whip-pan" | "page-turn" | "push-blur" | "focus-pull" | "lens-zoom" | "hyperspace" | "iris-close" | "venetian-blinds" | "light-leak" | "paper-tear" | "book-flip" | "crosswarp" | "cross-zoom" | "dissolve" | "dreamy-zoom" | "film-burn" | "linear-blur" | "ripple" | "swap" | "zoom-blur" | "zoom-in-out"
  - [`id`]: string
  - [`durationMs`]: number (ms)
  - [`params`]: Record<string, unknown>
  - [`timing`]: object | object
  - [`effects`]: ClipEffectInstance[]
  - [`audio`]: "crossfade" | "cut" | "overlap"
  - [`sound`]: TransitionSound | null
  - [`disabled`]: boolean

## `transition.setDuration`: Set transition length

- `itemId`: string
- `durationMs`: number (ms)

## `transition.update`: Change transition

- `itemId`: string
- `patch`: object
  - [`audio`]: "crossfade" | "cut" | "overlap"
  - [`type`]: "fade" | "slide" | "wipe" | "flip" | "clock-wipe" | "iris" | "none" | "whip-pan" | "page-turn" | "push-blur" | "focus-pull" | "lens-zoom" | "hyperspace" | "iris-close" | "venetian-blinds" | "light-leak" | "paper-tear" | "book-flip" | "crosswarp" | "cross-zoom" | "dissolve" | "dreamy-zoom" | "film-burn" | "linear-blur" | "ripple" | "swap" | "zoom-blur" | "zoom-in-out"
  - [`durationMs`]: number (ms)
  - [`params`]: Record<string, unknown>
  - [`timing`]: object | object
  - [`effects`]: ClipEffectInstance[]
  - [`sound`]: TransitionSound | null
  - [`disabled`]: boolean

## `variable.add`: Add variable

- `type`: "number" | "boolean" | "image" | "video" | "audio" | "text" | "color" | "choice" | "caption-style" | "node"
- `name`: string
- `value`: unknown
- [`options`]: string[]
- [`id`]: string
- [`label`]: string

## `variable.bind`: Use variable

- `path`: string | string[]
- `id`: string
- and one of, 1:
  - `clipId`: string
- and one of, 2:
  - `itemId`: string

## `variable.remove`: Remove variable

- `id`: string

## `variable.unbind`: Stop using variable

- `path`: string | string[]
- and one of, 1:
  - `clipId`: string
- and one of, 2:
  - `itemId`: string

## `variable.update`: Change variable

- `id`: string
- `patch`: object
  - [`label`]: string
  - [`name`]: string
  - [`value`]: unknown
  - [`options`]: string[]
