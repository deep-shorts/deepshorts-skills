---
name: graphics
description: Motion graphics as Code nodes on a DeepShorts canvas - the terms (graphic, Element, composition, layer, input, look, cue), the Library first and three levels of editing (inputs; elements, what each layer kind takes; code), placing a Library graphic with library_use, adding a new one with canvas_edit, the loop every graphic goes through (doc_print, doc_edit and its operations, doc_check, node_look on the Live graphic, a render; never node_write for its content), a skill's graphic file and its helpers, size by width and height inputs, rendering a graphic by its outputs (@card.video, a still), lip sync on a voice (mouth cues). Read before placing, changing or rendering a graphic; before writing its code, read graphics-code with skill_get.
metadata:
  version: "40"
  taggable: "true"
---

# Motion graphics

In an installed copy: if a tool refuses something this guide says, see *When something is refused* in the DeepShorts skill.

A graphic is a **Code node**: one component, compiled and drawn frame by frame, that a person
can still edit in the editor: every piece you **name** (its words, type, place, fill, file). It is one
thing in the picture (a title, a stat card, a chart, a drawn object); a picture made of several things
is several graphics, placed together on the timeline. Read `canvas` first.

**Before you write or change a graphic's code**, read `skill_get({skill: "graphics-code"})`: the code
rules, naming what a person edits, words and cues, caption style code, everything code can use, and
the design standards. Code that works but looks amateur is a failure. Placing a Library graphic,
changing its inputs or elements, and rendering need only this page.

For a named motion look, find a Motion graphics skill first (`skill_search({type: "motion-graphics"})`,
see `skills`) and follow it.

## Terms

| Word | Means |
|---|---|
| **Graphic** | A Code node's document: its source, frame, inputs and layer settings |
| **Layer** (an element) | A named piece of it a person can change: words, a box, a list's rows, a picture or video |
| **Input** | A value the code computes with that no layer shows: Speed, a Style, an amount. Zero to three is normal |
| **Card** | What a Library graphic says about itself: how it is driven, its inputs, its layers |
| **Look** | A graphic's input values and element styling, kept as its own Library item |
| **Cue** | A moment in a graphic linked to a word said in the captions, never a time written in code |
| **Beats and sound** | Where the music under a graphic clip falls and how loud it is: the code reads them (`graphics-code`, `useBeats()` and `useSound()`), never a beat's time or a level written in code |
| **Caption style** | A graphic that draws one segment of the captions at a time (`captions`) |

| | An **Element** | A **composition** |
|---|---|---|
| What | One thing a person places: a title, a lower third, a callout (the Library's text families), a component of a drawn picture | A full-frame graphic that nobody would take apart: a logo sting, a backdrop, a map that moves as one |
| Size | Its natural size, the smallest box it is useful at; its Library card has `role: "element"`, `width`, `height`, `minMs` | The video's frame |
| Background | None: it goes over a picture | Its own |
| On the timeline | Placed and timed by the editor; a person moves the whole element | Its layers keep their own places and times |

## A picture is made of components

People change a video by picking a thing and moving, resizing, retiming or removing it. They can only
do that to a clip. So **make each thing once, place it once, and start a new scene only when the
picture changes.**

1. **Look before you write**, in this order: a component already on this canvas, a ready-made one from
   the skill you follow or the Library, then a new one written with that skill's helpers. The same
   thing is never written twice.
2. **Ready-made is used as it is.** Change its words and inputs; don't take it apart.
3. **A new component is one thing a viewer would name, with everything it does.** A hand owns the wave
   it sends out; a cup owns its steam. Things that always move together are one component. A thing that is
   in the picture more than once is a component of its own.
   - **Two of a kind** are one component with another input (`material`: metal, wood), placed twice, when
     they are made of the same parts.
   - **A kind that needs parts of its own is its own component.** Every named part shows on every clip: one
     `wave` that is the noise, its opposite and what is left of both puts twelve things on each, most of
     them empty.
4. **It stays whole when nobody would move a part alone:** a chart, a counter, a lower third, a logo
   sting.
5. **Its frame is its own size, with no background.** A spoon is 870 × 300, not 1080 × 1920: the clip's
   box puts it in the picture. **The ground**: a plain one (a colour, a gradient) is the scene's
   `background`, a still texture a picture on the lowest row. One that does more (a grid, a pattern,
   anything that moves) is a component of its own, full frame on the lowest row.
6. **Place it once**, from the moment it appears until it goes: never a second clip for its next step.
   What it does later is a named part (`<g name="Steam">`) that takes its moment from the words
   (`useWords('Steam')`, a cue: `graphics-code`), never a second written in code or a `step` input. Put
   the moment on a box or a drawn part, not on a text layer: words linked to the voice pull the whole
   clip along with them and leave the captions.
7. **About five named parts in a component, about six rows in a scene.** Name what a person would change
   and what takes a moment, and put the moment on the part that is drawn, never on an empty one. More rows
   than that: join what always moves together, or it is two pictures.

| The picture | Components | Clips |
|---|---|---|
| Two spoons, a thermometer, a finger on each, a title and an answer | `spoon`, `thermometer`, `finger`, `words` | 7, in one scene |
| A list of five tips that fills up | `tip`, `words` | 6, in one scene |
| A bar chart with its title | `chart`, `words` | 2, in one scene |

A Motion graphics skill's page may still draw a whole scene as one graphic with a `step` input. Take its
look, helpers and theme, and build the picture from components.

Decide them before any code: write down the finished picture, its components, where each sits and the
word each arrives on. How they go on the timeline: `editor`, "Scenes follow the picture".

## Library first: three levels of editing

Before writing a graphic, look in the Library (see `library`). Which graphic for what (a title, a
word that changes, words picked out, a list, a backdrop, one big word, a caption style) is the
`typography` skill. Find one by its name or what it does (`library_search({type: "motion-graphic", query: "word
swap"})`; a line has its `description`, `vibe` and length) and read its **card** with `library_get`, its `graphic`: `description` (what it
looks like and how it is driven), `inputs` (a form), `layers` (each `{name, kind, about}`: what
the layer is and which of its settings matter) and `behaviour` (its timing, how it follows the
voice, its background, how it wraps). Its `id`, `li_…`, is what you place. Then change it at the
lowest level that does the job:

| Level | Changes | How |
|---|---|---|
| 1. **Inputs** | How it moves and which variant plays: Style, By, From, Speed, an amount of the motion (strength, depth, wobble) | `library_use` takes `inputs`; on a timeline, the clip's `inputs` (`editor`) |
| 2. **Elements** | A layer's words or rows, its type, its box, its place, size and turn, or hiding it (the kinds below) | `library_use` takes `overrides` by layer name; on a timeline, the clip's `set` (`editor`). A **look** (`library`, "Looks") keeps a graphic's input values and element styling (never words) as its own item; save one with `library_save` and `look` only when the person asks. To keep a finished graphic itself in the Library, see `library`, "Adding to the Library". A look's styling sits under what a clip sets itself |
| 3. **Code** | Anything else: a new move, a new piece, a new layout. Only you; a person uses levels 1 and 2 | Copy it: `library_view` gives its `code`; write that source into a new graphic node with `source.replace`, then change it with `source.edit` |

Never copy a graphic to change a colour, a word or a speed: that is level 1 or 2. Never change a
Global item: a copy is a new graphic on your canvas. Nothing close: write a new one (`graphics-code`), reading the
closest one or two (`library_view`) as references.

### Elements: what each kind of layer takes

A card names each layer and its kind; what it takes comes from the kind, the same on every graphic
(`graphic.elements` is the form of it):

| Kind | Is | Takes |
|---|---|---|
| `text` | Words | `text` (its words), `typography` (`fontFamily`, `fontSize`, `fontWeight`, `lineHeight`, `letterSpacing`, `color`, `textAlign`), `box` behind them, `offset {x, y}`, `scale`, `rotation`, `hidden` |
| `box` | A shape or group the code draws: a band, a mark, a caret, a point, a beam, a card | `box` (`fill`, `borderWidth`, `borderColor`, `borderStyle`, `radius`, `shadow`, `padding`, `opacity`), `typography` when it draws words (its `color` is theirs), `offset`, `scale`, `rotation`, `hidden` |
| `list` | Rows (`useList`): the words that change, steps, items | `items` (its rows), `box`, `offset`, `scale`, `rotation`, `hidden`; the rows' type is the `typography` of the layer that draws them (Word swap's `Ending`, Pull in's `Place`) |
| `media` | A picture or a video (`Media`) | Its file (`src`), `fit`, `trimStart`, `trimEnd`, speed (`rate`), volume (`gain`), `offset`, `scale`, `rotation`, `hidden` |

**A font tag's settings are used as given.** When a skill tags a font (`ds://font/Inter#headline`, or `ds://font/Inter` without a key, whose entry is keyed `font/Inter`), set that family, weight, size and spacing on the text layer's `typography` (`fontFamily`, `fontWeight`, `fontSize`, `lineHeight`, `letterSpacing`) from its `setup.json` entry; a field the entry leaves out keeps the graphic's own.

**A colour of anything a graphic draws is an element, never an input**: a band, mark, caret or
point is a box layer's fill (`set={{ Band: { box: { fill: "#433DF3" } } }}`), a word's colour its
text layer's `typography.color`, and an on/off decoration a layer you hide. The layer's `about`
says which ("its Box fill is the highlight's colour"): on a card, **Box fill** is `box.fill` and
**Colour** (or Text colour) is `typography.color`, also on a box layer that draws strokes or shapes
in its colour (guides, a 3D body, a closing mark): `set={{ Body: { typography: { color: "#433DF3" } } }}`.
The one exception is a full-frame background or reveal that draws everything itself (Flow field,
Cloth reveal, Fluted glass): it has no elements, its colours are one to three paint inputs
(`"x-ds": {"paint": true}`), and every other shade is worked out from them in code.

### A skill's graphic file

A Motion graphics skill (or a flavor) may ship its own graphics as files,
`references/{name}.graphic.tsx` (see `skills`). It is never in the Library and never placed as
it is: you **copy** it into a new graphic node, then it is the canvas's own graphic.

- `skill_get({skill})` lists them in `files`, by path (`references/{name}.graphic.tsx`) and
  size. `skill_get({skill, file})` gives one's **card**, the Library card's shape
  (`description`, `inputs`, `layers`, `behaviour`, `width`, `height`, `durationMs`), or its
  `problems` when it doesn't work: don't use it, tell the person. Pick by the card; read the
  code only to copy it.
- **Copy it**: add a code node (step 3 of the loop below), read the source (`skill_get({skill, file, code:
  true})`), `doc_print` the new node (an edit stands on a read), then one `doc_edit` with `source.replace` (the whole file, header comment included),
  `frame.set` from the header (`width`, `height`, `fps` or 30, `durationInFrames` = `durationMs`
  × fps / 1000, `posterFrame`, `role`, `leadInMs`) and one `input.declare` per field of the
  header's `inputs`. A chip's variation (`setup`: `inputs`, `elements`) goes on as `input.set`
  and `part.set`. Then `doc_check`, as any graphic; it stays Live until a render makes the version.
- It is a level 3 start too: copy it, then change the code with `source.edit` when it is close but
  not right. When the skill says to draw your own topic on it (new shapes, new steps), write the
  whole new source as a second `source.replace`; after that, `source.edit` again. The skill's
  file never changes; only a person adds a new one.

**Writing one** for a person to add: `graphics-code`, its skill graphic file reference.

### A skill's helpers

A Motion graphics skill may ship one helpers file, `references/{slug}.helpers.tsx`: the look's
shared pieces (its palette, sprites, frames), so every graphic in that look is drawn alike and
you write only the subject.

- **Read it first**: the skill's text names its main functions and props; read the whole file
  with `skill_get({skill, file: "references/{slug}.helpers.tsx"})`.
- **Import by name** at the top of the source: `import { Sprite, PAL } from "skill:pixel-art"`.
  On the edit, the server pins the skill's newest helpers to this graphic; `doc_print` shows
  the pin (`lib pixel-art v4`, with `(v5 available)` when there's a newer one). A pin holds
  when the skill changes: a graphic never changes by itself.
- **Set the theme once** when the skill ships one (`## Theme` on its page): wrap the scene in
  `<Theme theme={THEMES.warm}>` (or a brand kit's colours and font by role) and every helper
  draws in it; `useTheme()` reads it only inside `<Theme>`.
- **Pass props** for what the look varies (colours, sizes, a banner): `<Sprite colors={{…}} />`.
  `doc_check` warns on a prop a helper doesn't take.
- `lib.update {slug}` moves the pin to the newest helpers and checks again. `lib.copy {slug}`
  puts the pinned helpers into the source and unpins them: only when their props can't do what
  you need, as that graphic gets no later fixes.

A Design systems skill may ship helpers the same way (its parts: cards, labels, charts), imported
from `skill:{slug}` like any other. When a brand kit tags that system, pass the kit's colours and
font family through the helpers' props rather than editing the helpers; the graphic places the
kit's logo itself.

## The loop

A graphic is a **document**: its source, frame, inputs and layer settings, changed by operations
and stays Live (a Draft) until a render makes its version. Its content is never written with `node_write` (content
and edits are refused: "A motion graphic is edited with doc_edit; only a render makes a version."). Only
a rendered version is used anywhere else (the board's preview, a Video edit, a render); a timeline's render saves the graphics its clips follow first.

1. **Decide the frame and length from what it is.** A component: its own size (both sides even numbers),
   role `"element"`, a few seconds long; its clip holds its last frame for as long as it stays. A
   full-frame graphic: 1080×1920 for reels (9:16), 1920×1080 for
   landscape, 1080×1080 square. Read the size of any image or clip you'll use (`node_read` its
   `media`): a landscape image in a vertical graphic needs a plan.
2. **Design before code**: read `graphics-code`, then settle the hierarchy, palette, font, the
   motion's rhythm, and which pieces a person will edit (each gets a `name`).
3. **Add the node**, a code node with no content (a new graphic's document starts empty). When others
   work on the canvas too, with `canvas_script`: `canvas.add("code", { group: "Graphics", name: "emi_card" })`
   lands whatever they add meanwhile. On your own, `canvas_edit` does as well:
   `edits: [{old: '    <image name="hero" … />', new: '    <image name="hero" … />\n    <code name="emi_card" />'}]`.
   A Library graphic instead: `library_use({canvas, item: "li_…"})` places it already as v1.
4. **Print it**: `doc_print({canvas, node})` gives the frame and inputs on top, then the source
   with line numbers, its `rev`, `draft` and problems. Every `doc_edit` stands on what you last
   printed; an edit never printed is refused: "Print the graphic first (doc_print), then edit it."
5. **Edit it**: `doc_edit({canvas, node, ops, message})`, all the operations as one change. The
   first source of a new graphic is one `source.replace`; after that, change only the lines
   that need it with `source.edit`. A rewrite (another `source.replace`) only when most of it
   changes, as when a skill's graphic is redrawn for a new topic.
6. **Check it**: `doc_check({canvas, node})` until `ok: true`; fix only the lines its
   diagnostics name, with `source.edit`. A `doc_edit` answers only the problems you weren't
   shown yet (one your edit caused is always there) and counts the rest in `openProblems`;
   `doc_check` lists them all. It lists what it changed in `changed`, a line each.
7. **Look at it** before you render: `node_look({canvas, node})` draws the Live graphic as it is
   now, unsaved edits too (`atMs` for the moments that matter: each step's last frame, where text
   is longest). A drawn look is charged a little; a render's frames are free. Look at the whole
   frame first, then with `area: "x,y,w,h"` (the graphic's pixels) on what needs checking: a
   fine edge, small words, Hindi; it is cut at full size and drawn up to 3 times bigger. When a
   detail isn't clear, look again with one or two moments (each drawn bigger), or an `area`, not 8
   at once.
8. **Render it** (`run` it, see "Looking and rendering"): that makes the node's
   next version with its compiled graphic (refused while errors remain).

The operations:

| Operation | Does |
|---|---|
| `source.edit {old, new}` | Replaces `old`, found exactly once in the source now |
| `source.replace {source}` | The whole source (a new graphic's first) |
| `input.set {key, value?}` | An input's value; left out, back to its default |
| `input.declare {key, field?}` | Declares an input as a form field (`type`, `title`, `default`, `minimum`, `maximum`, `multipleOf`, `oneOf`, `items`, `x-ds`); left out, removes it |
| `part.set {part, setting, value?}` | One setting of a named layer (its `name`) or a `Media`, `Sound` or list (its `id`); left out, cleared |
| `lib.update {slug}` | Pins a skill's newest helpers (an import pins them on its own) |
| `lib.copy {slug}` | Puts the pinned helpers into the source and unpins them |
| `frame.set {width?, height?, fps?, durationInFrames?, posterFrame?, background?, role?, leadInMs?, text?}` | The frame; `null` clears a poster frame, background, role, lead-in or Text style. `text` is a caption style's default Text style (`captions`, "Text style"; checked key by key, `{}` or `null` clears it). `role` is how a Video edit places it: `"full-frame"` fills the video (also when left out), `"element"` sits at its own size, `"caption"` makes it a caption style (kept through edits and saves; a caption style placed from the Library starts with it). Set the role a skill's graphic header gives. `leadInMs` (whole ms, at most its length): how long before its first word it starts, kept and built as the role is |

```text
doc_print({canvas: "s_k3f9qm2t", node: "n_b9s6d2jw"})
→ {text: "frame: 1080x1920, 30 fps, 150 frames\n\n   1 | const EmiCard = …", rev: 0, draft: false, diagnostics: []}
doc_edit({canvas: "s_k3f9qm2t", node: "n_b9s6d2jw", message: "First draft",
          ops: [{op: "source.replace", source: "…"}, {op: "frame.set", durationInFrames: 120}]})
→ {rev: 1, diagnostics: [{severity: "error", code: "SYNTAX", message: "Unexpected token (14:3)", line: 14}]}
doc_edit({canvas: "s_k3f9qm2t", node: "n_b9s6d2jw", message: "Fixed line 14",
          ops: [{op: "source.edit", old: "spring({ frame fps })", new: "spring({ frame, fps })"}]})
→ {rev: 2, diagnostics: []}
doc_check({canvas: "s_k3f9qm2t", node: "n_b9s6d2jw"})  → {diagnostics: [], ok: true}
run({canvas: "s_k3f9qm2t", target: ["n_b9s6d2jw"]})   → the version and its render (video)
```

Someone may change the same graphic while you work: `[CHANGED] Asha changed the code just now.`
says what changed since your print and moves your mark; print it again, then edit. `doc_history`
says what others changed since your last print. To go back, `node_write({canvas, node,
baseVersion, fromVersion})` brings an older version back as a Draft: a render then makes it
the next version.

## Looking and rendering

- Before a render, `doc_check` until `ok: true`, then `node_look` the Live graphic where it
  matters (a drawn look, charged a little). Lay out in proportions of the clip so it holds in any
  shape. After a render, `node_look` with `render: "rd_…"` looks at the file itself, free.
- A graphic is usually placed in a Video edit (see `editor`), where it plays as code. To get it
  alone as a file (a post, a download, another tool's input), it **renders its own outputs**, as a
  timeline does. There's no render tool and no Video or Image node made from it.

  ```text
  node_write({canvas: "s_k3f9qm2t", node: "n_c4rd7k2m", outputs: {
    video: {}, still: {format: "png", at: 1.5}, diwali: {inputs: {title: "Diwali offer"}}}})
  run({canvas: "s_k3f9qm2t", target: ["n_c4rd7k2m"], only: "still"})
  ```

  - Every graphic has the output `video` (an MP4 of the whole graphic). Add others with
    `node_write` (`outputs`, the whole map; nothing renders): a
    size or scale, a range in seconds, the graphic's `inputs` for a variant. A still is the
    output `still`, `format: "png"`, its frame `at` in seconds (0, the first, when left out).
  - A run with no `only` renders `video`; another output is run by its name (`only: "still"`).
    Named with a node that renders something else, a run with no `only` is refused: `@card
    renders by its outputs: run it with only: "video".` A render is an MP4 or a PNG still. The
    render makes the version: your Draft is saved first ("Saved for a
    render"). The same version and settings again is `reused`, free.
  - **Size**: every graphic has `width` and `height` inputs (whole pixels, 16 to 7680; left
    out, its frame's). `input.set` sizes the graphic; an output's `inputs` render the same
    version in another shape: `wide: {inputs: {width: 1920, height: 1080}}`. `node_look` and
    `doc_check` take `inputs` too. Lay out in proportions of the frame so each shape holds.
  - A render never changes the Live graphic: its card shows it. Link `@card.video`,
    `@card.still` or `@card.video@3` in a post, a clip or a tool's input.

  Each setting, what's refused, reading a render: `references/rendering.md`.

## References

| Read | For |
|---|---|
| `references/rendering.md` | Rendering a graphic into its outputs: each setting, a PNG still and its frame, variants by `inputs`, what's refused, reading and linking a render |
| `references/lipsync.md` | Lip sync on an Audio node: mouth cues for a drawn avatar |
