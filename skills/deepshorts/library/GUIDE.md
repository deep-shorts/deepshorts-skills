---
name: library
description: Finding and placing the team's and DeepShorts' Library items on a canvas - images, video, music, sound effects, voices, caption styles (caption style graphics with role caption), motion graphics (get one with library_get for its inputs, layers and behaviour; view it for its code) and their looks (a graphic's saved input values) - in three levels (library_search lists, library_get gives one whole, library_view studies code and every beat), with library_use (by id or a random pick), library_save (an item, or a look with `look`; every item's description and details) and library_upload (saving to the Library when the person asks), what a Library node is and how recipes link to it, voices and their providers, items still being prepared, and items removed from the Library. Read before using any library tool, or when the person names their own footage, voice, logo, music or caption style.
metadata:
  version: "22"
---

# The Library

In an installed copy: if a tool refuses something this guide says, see *When something is refused* in the DeepShorts skill.

The Library holds the team's own files (Private) and DeepShorts' (Global): `image`, `video`,
`music`, `sound-effect`, `voice`, `caption-style` and `motion-graphic`. Placing an item makes a **Library node**
on the canvas that uses the item's own file; nothing is copied or charged, and the node is Ready
at once. Read `canvas` first. With several orgs, give any Library tool `canvas` (the canvas you
work in): its team's Library is the one used. Without one, a tool given an item's id works in that
item's org; otherwise pass `org` (the refusal names the orgs).

| Tool | Does |
|---|---|
| `library_search` | **Lists** items: a line each, with its `id` (what you place by), name, scope, status, description and the facts the filters read. Finds items that have every word of `query`, in any order and any form ("whooshes" finds Whoosh), in their name, description or details; best matches first, a name's before the rest. Narrow it with `type`, `scope` (`private`, `global`, `all`) and the filters below; or, with `items: ["li_…"]`, those items' lines by id. Only looks |
| `library_get` | **Gets** one item whole, enough to use it with no other read: its file and stills, `details`, a graphic's **card** (inputs, layers, behaviour, `minMs`, `leadInMs`, size), a voice's whole setting, a look with its base's card, a track's beats in a few lines, a failed item's reason |
| `library_view` | **Views** what only studying an item needs: a graphic's code (to copy) and a track's or sound's every beat and bar. Not a picture, a video or a voice |
| `library_use` | Places a Library node (a motion graphic or a caption style graphic becomes a graphic node, saved as v1; a motion graphic's look becomes its base with the look's values and element settings): by `item` id, or a random `pick` among Ready items matching a type and words. A motion graphic also takes `inputs` and `overrides` (below) |
| `library_save` | Saves a node, an upload, graphic code, a look or a voice to the Library, or updates an item, and writes any item's description and details; Private to the team, only when the person asks (see "Looks" and "Adding to the Library") |
| `library_upload` | A one-time link to send a file from the person's computer, before `library_save` (see "Adding to the Library") |

## The three levels

Each level answers a bigger question, and costs a bigger answer. Stop at the first that does the job:

| Type | List: `library_search` | Get: `library_get` | View: `library_view` |
|---|---|---|---|
| Image | name, description, ratio | file, size, format, `details` (any text in it, exact) | not yet: place it with `library_use`, then `node_look` |
| Video | name, description, ratio, length | file, size, length, `details` (a breakdown by time) | not yet: place it with `library_use`, then `node_look` |
| Music | name, description, length, `tags` (set, use, mood, vocals) | file, tempo, steady stretches, parts, hits, `beats.count`; author and licence | every beat and bar time |
| Sound effect | name, description, length, `tags` (set) | file; author and licence; beats when it has them | its beat times when it has them |
| Voice | name, description, provider, model, language | the whole setting, sample, pace | none: Get is all of it |
| Motion graphic | name, description (when to use it), `vibe`, length | inputs, layers, `elements`, behaviour, `handle`, `minMs`, `leadInMs`, size | its code |
| Caption style | name, description, `vibe` | Text style, inputs, behaviour | its code |
| Look | name, description, `look.baseName` | its values and settings with its base's inputs and layers | its base's code |

- **Place a plain item straight from a search line**: a picture, video, track, sound effect or
  voice needs no `library_get` first.
- **Call `library_get` before you set a graphic's inputs or layers**: a graphic's line has no
  form. Get gives them, and a look's too, with its base's.
- **Call `library_view` to copy a graphic's code** (level 3, `graphics`), or to read every beat of
  a track.
- A list is short on purpose: a default page of any type is small. Never a form, code, beats or a
  link in a line.

### The filters

A filter narrows only the types that take it, and is refused with a type that doesn't:

| Filter | Takes | Types |
|---|---|---|
| `ratio` | `9:16`, `4:5`, `1:1`, `4:3`, `16:9` | image, video |
| `durationMinMs`, `durationMaxMs` | a length in ms | video, music, sound effect, motion graphic, caption style |
| `vibe` | `clean`, `premium`, `tech`, `data`, `playful`, `social`, `paper` | motion graphic, caption style |
| `set` | a set's name, any case (`"Soft bed"`, `"Transition"`) | music, sound effect |
| `use` | what a track is for, as its `tags.use` says (`"Soft background under a voice"`, `"Beat sync"`) | music |
| `vocals` | `true` a voice or singing, `false` instrumental | music |
| `provider`, `model`, `language` | as a voice's line says | voice |

```text
library_search({type: "music", use: "Soft background under a voice", vocals: false, durationMinMs: 60000})
library_search({type: "motion-graphic", vibe: "premium", durationMaxMs: 4000})
```

## Search, then place

Search narrowly: a `type`, a word or two in `query`, and `limit: 5`. Every word must be there, so
fewer words find more. When nothing is found, the answer's `note` says how many items have each
word alone, or the sets DeepShorts' items of that type come in (a sound effect named
`Transition · Whoosh` is in the Transition set): search again with fewer words or a set's name, or
leave `query` out. A query of only common words ("the") is refused. A name or description is what
you search by: looking for a job rather than a name ("a word that changes")? The `typography`
skill names the graphic; then search that name.

```text
library_search({type: "voice", query: "narrator"})
→ {items: [{id: "li_v8k2m4qa", type: "voice", name: "Example narrator", scope: "private", status: "ready", description: "A calm Hindi teacher for long explainers.", voice: {provider: "elevenlabs", model: "eleven_v4", language: "hi"}}]}

library_use({canvas: "s_k3f9qm2t", item: "li_v8k2m4qa", name: "narrator", group: "Voice"})
→ {node: "@narrator", id: "n_q2x7c4wd", line: "  <audio name=\"narrator\" id=\"n_q2x7c4wd\" library=\"li_v8k2m4qa\" state=\"ready\" v=\"1\" />", item: {id: "li_v8k2m4qa", name: "Example narrator"}}

library_use({canvas: "s_k3f9qm2t", pick: {type: "music", query: "calm"}, group: "Audio"})
→ {node: "@music_1", id: "n_f4j9s2wd", item: {id: "li_b2q9w4ze", name: "Calm piano"}, …}
```

A line is enough to place a plain item. Its `description` says what it is and where it fits, and
where not; read it to pick between two. A voice's description is where to read what it is like;
there are no gender or accent fields.

### A graphic's card

A motion graphic's list line has no card. `library_get` gives it, in `graphic`:

```text
library_search({type: "motion-graphic", query: "text in"})
→ {items: [{id: "li_33dmt209", type: "motion-graphic", name: "Text in", scope: "global", status: "ready", durationMs: 3000, vibe: "premium",
   description: "A line of text arrives in the style you pick, by letter, word or line. Use it for a title or a key line; not for a long paragraph."}]}

library_get({item: "li_33dmt209"})
→ {id: "li_33dmt209", type: "motion-graphic", name: "Text in", …,
   graphic: {handle: "text-in", vibe: "premium", durationMs: 3000, minMs: 1000, leadInMs: 700, width: 960, height: 400, role: "element",
             inputs: {type: "object", properties: {look: {type: "string", title: "Style", default: "rise", oneOf: [{const: "rise", title: "Rise"}, …], "x-ds": {level: "look", order: 0}}, …, speed: {…}}},
             layers: [{name: "Text", kind: "text", about: "The text that arrives; its words, font, size, weight, spacing, colour and alignment are set on it…"}],
             elements: {type: "object", properties: {Text: {…}}},
             behaviour: ["The entrance plays from the clip's start and holds to the clip's end…", "By line the text moves as a whole, so linked it is one beat…", "It draws no background…", …]}}
```

The card says how to use it: `inputs` (level 1: how it moves, which variant; a form,
`{type: "object", properties: {key: field}}`, a choice with its `oneOf`, a number with its
`minimum`, `maximum` and `multipleOf`), `layers` (level 2: each by `name` with its `kind` and
`about`, a line on what it is and which settings matter: its **Box fill** is `box.fill`, its
**Colour** (or Text colour) `typography.color`, on a box layer too; what each kind takes is in
`graphics`, "Elements"; `elements` is that as a form; empty for a background or a reveal, whose
colours are paint inputs instead) and `behaviour` (its timing, how it follows the voice, its
background, how it wraps). `minMs` is the shortest clip that still reads it, `leadInMs` how long
before its first word it starts. No `role` means a full-frame graphic. Its **code** is
`library_view`'s: `library_view({item: "li_33dmt209"})` answers `{id, type, name, code}`, the
`/* graphic {…} */` header and the source, only to copy for something no input or element does
(level 3, `graphics`). Which graphic for what job: the `typography` skill.

Place a graphic by its `id`: an `element` goes on a timeline as `<code ref="ds://library/li_33dmt209" start={…} end={…} />`,
its words on its layers by name, `set={{ Text: { text: "Launch day." } }}` (see `editor`); `library_use({canvas, item: "li_33dmt209"})` places it in a canvas as a graphic node, to look at or copy
(see `graphics`, "Library first"). The `handle` (`word-swap`) names it in the `typography` skill;
search for its name to find its `id`.

### A track's beats

A track or sound whose beats are known answers `library_get` with `beats`, the grid in a few
lines: `bpm` and `perBar`, `steady` (the stretches with a steady beat), `firstBars` and `count`
(how many beats). Nothing steady: `bpm: null`, `steady: []`, and a `note`. Beside it, `sound`
says what the sound is like: `lufs` and `peak`, its `sections` (quiet, middle or full, and
whether one climbs or falls), where it `jumps` and `drops`, its `quiet` stretches, and a short
sound effect's `hit`. Older beats have `parts` and `hits` in `beats` instead, and no `sound`,
until they are found again. Read it before you place a song you will cut a video to:

```text
library_get({item: "li_b2q9w4ze"})
→ {id: "li_b2q9w4ze", type: "music", name: "Calm piano", …, beats: {bpm: 120.0, perBar: 4, steady: [[0.0, 15.509]], firstBars: [0.0, 2.0, 4.0, 6.0], count: 31}, sound: {lufs: -16.2, peak: -1.1, sections: [{from: 0.0, to: 8.0, level: "quiet", moves: "climbs"}, {from: 8.0, to: 15.6, level: "full"}], jumps: [8.0], drops: [], quiet: []}}
```

Every beat is `library_view`'s (`times`, `bars`, and the whole `sound` with its curve).

`bars` are places in `times`. Once the track is placed, `@music.beats.times` links every beat with
no read (`canvas`, "A sound's beats"; `music`). A view of a track with no beats is refused.

### Caption styles

A `caption-style` item is a **caption style graphic**: `library_get` gives a `graphic` card like
a motion graphic's, with `role: "caption"`, its settings in `inputs` (none to two: how it moves,
which variant), `behaviour`, `usesKeywords`, sometimes `leadInMs`, sometimes `text` (its default
Text style: font, weight, colours; the track can set its own). Its level 2 is the track's Text
style, not a layer (its one layer, `Words`, is what it draws), and the colour it picks words out in
is that Text style's `accent` (`captions`, "Text style"). It draws captions one segment at a time.
`library_use` places it as a graphic node (role `caption`, saved as v1) to look at, fork, or offer
as the timeline's `caption_style` choice; on a timeline its address goes on the captions'
`graphic` (`captions`, "Caption styles"; `editor`, "Caption style graphics"). Caption style
graphics can't be added to a team's Library by hand.

```text
library_search({type: "caption-style"})
→ {items: [{id: "li_c7k2p9wq", type: "caption-style", name: "Highlight", scope: "global", status: "ready", vibe: "social", durationMs: 3000,
   description: "Captions where the whole phrase is on screen and a coloured box, or a bar under the word, travels to each word as it is said. Use it for short social video; not for long lines."},
  {id: "li_h3m8x2rd", type: "caption-style", name: "Subtitle", …}, …]}
```

`library_get` gives the card (`graphic.text`, `inputs`, `layers`, `behaviour`, `usesKeywords`).
Caption style graphics are listed only as caption styles (`type: "caption-style"`), never among
motion graphics (`type: "motion-graphic"`), and a motion graphic is never a caption style.

A person can also keep a **saved look**: a `caption-style` item with no card and no file, only
`look: {base, values, text, usesKeywords, baseMissing?}`: the base caption style's ref
(`ds://library/<its id>`), its settings (`values`, by input key) and a Text style (`text`).
`library_get` shows it; `library_use` doesn't place it. Apply it on a captions track with
`v.captions({ style: "ds://library/<the look's id>" })` (`captions`, "Saved looks"); a form's
caption style field takes one too. `baseMissing: true` means the base is gone or hidden: pick
another style.

### Looks

A **look** is a saved set of a motion graphic's input values and element styling, kept as its own
`motion-graphic` item: no code, no file, no card of its own, only
`look: {base, baseName, values, elements?, baseMissing?}`. `base` is the graphic's ref
(`ds://library/<its id>`), `baseName` its name, `values` input values by key (only inputs the
base's `graphic.inputs` declares), `elements` style and placement per layer, by layer name
(`{Title: {typography: {fontSize: 80, color: "#FACC15"}, offset: {x: 0, y: -40}}}`): typography,
box, offset, scale, rotation, hidden, and only the ones that layer's kind takes (`graphic.elements`
lists them). A look never holds words or items, a layer's file or timing, or one copy of a repeated
layer (`Words#2`). It follows its base's latest version. A look's list line has `look: {base,
baseName}` and its description (a Global look's says what it does, to pick it by); its
`library_get` also carries **its base's card** in `look.graphic` (inputs and layers), so a look can
be placed and changed in that one read. `baseMissing: true` means the base is hidden or gone:
the look still lists, `look.graphic` is left out, and placing it says "This graphic is no longer
available. Pick another."

```text
library_search({type: "motion-graphic", query: "focus"})
→ {items: [{id: "li_f8c2m4pa", type: "motion-graphic", name: "Focus blur", scope: "private", status: "ready",
   description: "Text in with a soft blur as it lands. Use it for a calm title; not for fast cuts.",
   look: {base: "ds://library/li_33dmt209", baseName: "Text in"}}]}
```

- **Use one** like a graphic: `library_use({canvas, item: "li_f8c2m4pa"})` places its base as a
  graphic node with the look's values as its inputs and its `elements` as the layers' styling. If
  the base changed since the look was saved, a value or layer setting it no longer takes is left
  out and the answer's `note` says which ("Blur no longer exists on Text in, so it was left out.",
  "Text in no longer has Title; left out.").
- **Change it as you place it**: `library_use` takes `inputs` (values by key, as `graphic.inputs`)
  and `overrides` (settings by layer name, as `graphic.elements`; words allowed) for a motion
  graphic: `library_use({canvas, item: "li_f8c2m4pa", inputs: {blur: 1}, overrides: {Text: {text: "Launch day.", typography: {fontSize: 96}}}})`.
  Order: the graphic's own code, the look's values and `elements`, your `inputs`, your `overrides`
  (a later one wins, field by field). Call `library_get` first to read the inputs and layers. An
  input or layer setting the graphic doesn't take is refused with the setting named and nothing is
  placed ("Text in has no setting \"glow\". Its settings: look, by, direction, blur, speed.").
  `inputs` or `overrides` on anything that isn't a motion graphic is refused.
- **On a timeline** a look is no clip of its own (it has no file): write its base with its values,
  `<code ref="ds://library/li_33dmt209" inputs={{ look: "soft_blur", blur: 2.5 }} … />` (the
  look's `base` and `values`; see `editor`). Its `elements` come across as the clip's own settings
  (`set`, see `editor`) when the person places the look in the editor; a clip you write by hand
  carries only what you write. A clip whose `ref` is the look itself is refused:
  "Focus blur is a look: place its graphic, Text in, with the look's settings."
- **Save one** only when the person asks ("save this as our client's title look"): `library_save`
  with `look`, as a new item (`name`, never `item`; no `type`, no `behaviour` or `vibe`: a look's
  type is its base's and it has no card of its own):
  `library_save({name: "Client title", look: {base: "ds://library/li_33dmt209", values: {look: "soft_blur", blur: 2.5}, elements: {Text: {typography: {color: "#FACC15"}}}}, description: "Text in as a soft blur in yellow. Our client's titles; not for captions."})`.
  It is Private to the team, the person its author. The base is always a graphic, never another
  look: for a node placed from a look, save that look's `base` with its values merged with the
  changes. Each value must fit its field (`[INVALID] Blur is at most 3.`); save only the values the
  Style shows (an input with `x-ds.when` that doesn't apply is left out). `elements` only for
  layers the card lists and settings their kind takes; words, items and `Words#2` are refused with
  the layer and setting named. A graphic published before its card had `layers` can't take a look
  with `elements`. A caption look has no `elements`; its `text`, the Text style, is its styling,
  and it needs it.
- **Say what it does**: a look's `description` is what it is and where to use it; write one so
  the next agent can pick it from a list (see "Writing a description").

- `group` names an existing group; left out, the node goes in the Unsorted of `stage` (else of the
  first stage): no group, at the top of the stage.
- Search by a word a person would use in a name or description ("Navneet", "logo", "word swap",
  "calm teacher"): a query matches an item that has every word in its name, description or
  details. Nothing is tagged beyond the `tags` of music and sound effects. Left out, every item of
  the `type` is listed.
- Name the node when you'll link to it (`name: "narrator"`); without a name it's `music_1`, `image_2`…
- A pick is made once: the node keeps that item. Pick again for another.
- `next` in the answer pages a long list (`cursor`).
- Global items are DeepShorts'; Private ones are the team's. When the person says "our logo" or
  "my footage", search `scope: "private"`.

### A skill's Library chips

A skill page can tag a motion graphic, a caption style or a look as a **variation**: the same item
with settings and a name of its own. `skill_get` writes the page's tags out and answers a `setup`
list; the chip's `#key` finds its entry (`name`, `inputs`, `elements`, and for a caption style
`text`). Apply it as the page says; the settings are the starting point:

```text
[@Word swap · Staircase, red](ds://li_c4fy3v6p?type=motion-graphic#staircase-red)
setup: {key: "staircase-red", target: "li_c4fy3v6p", name: "Staircase, red", inputs: {look: "staircase"}, elements: {Ending: {typography: {color: "#DC2626"}}}}
→ library_use({canvas, item: "li_c4fy3v6p", inputs: {look: "staircase"}, overrides: {Ending: {typography: {color: "#DC2626"}}}})
```

- **Fill only blanks.** What the entry sets is the person's choice: leave it as is. Fill what it
  doesn't set (the words, a blank input) from the work; place the words in `overrides` (`text`,
  `items`).
- **A caption style chip** goes on the captions track: `v.captions({style: "ds://library/li_c7k2p9wq", inputs: {…}, text: {…}})` (see `captions`).
- **A look chip** lists only what it changes from the look: the look's own values still apply.
  `library_get` on the look shows the rest.
- A `note` on an entry says what no longer fits (a setting the graphic dropped, or "This graphic
  is no longer available."): skip what it names, tell the person, and don't guess.

### A Library chip in a message

A Library item the person tags in a chat message comes with its Get: just before the message you
get a `library_get({item})` read of each tagged item, as `library_get` answers it but without a
graphic's `elements` (one no longer in the Library brings its refusal). It is the person's pick:
use it; don't search for it or read it again. A graphic's inputs, layers and behaviour are there.
For its `elements`, call `library_get`: the first ask says it is already loaded, a second sends it
whole. Many tags together are cut to one tool result's size: read an item left out with
`library_get`. A chip carries its settings in the link; there is no `setup` to read. Each part,
name and value, is percent-encoded (`el.Font%20name.text` is the layer "Font name"); a `%2E` inside
a name is a dot within that name (`Title%2E1` is the layer "Title.1"):

| Param | Sets |
|---|---|
| `in.{key}` | An input |
| `el.{Layer}.{setting}` | An element setting; a group's field one level deeper (`el.Ending.typography.color`) |
| `el.{Layer}.text`, `el.{Layer}.items` | Pinned words; rows joined by a new line |
| `text.{key}` | A caption style's text style (`text.color`, `text.outline.width`) |
| `name`, `type` | The variation's name, the item type |

```text
[@Word swap · Staircase, red](ds://li_c4fy3v6p?type=motion-graphic&name=Staircase%2C%20red&in.look=staircase&in.speed=2&el.Ending.typography.color=%23DC2626)
→ library_use({canvas, item: "li_c4fy3v6p", inputs: {look: "staircase", speed: 2}, overrides: {Ending: {typography: {color: "#DC2626"}}}})
```

- Read a value by the field's kind: a number as a number, `true`/`false` as a boolean, else text.
- A list input (several choices or media) arrives as one value per line: split it on new lines into a list before passing it in `inputs`.
- A caption style chip: `v.captions({style: "ds://library/li_c7k2p9wq", inputs: {…}, text: {color: "#FFD400", outline: {width: 4}}})`.
- Fill only what isn't set: the person chose what the link sets; fill the rest (words, blank inputs) from the work.
- The label after ` · ` names the variation. A chip with no settings means the AI decides.
- A skill page keeps chip settings in `skill_get`'s `setup` instead (above).

## Using a Library item in a recipe

A model's media setting takes a Library item **directly**, in quotes, with no node placed:
`reference_images={[@hero, "ds://library/li_m4q8z2rw"]}`, `start_image="ds://library/li_p2k8x4wd"`.
The field's nodes come first, then its items; both count toward the model's limit. An item that is gone
(deleted, or not this team's or Global) is refused when the edit or the run comes in: pick another. A
built-in tool's input (render, extract_frame, cut, agent…) takes nodes only, so place the item there.

A placed Library node is linked like any node; the recipe uses the item's file:

| Item | In a recipe |
|---|---|
| Image | `reference_images={[@logo]}`, `start_image={@presenter_face}` |
| Video | `video={@take_2}`, `url={@take_2}` (transcribe), `reference_videos={[@style_clip]}` |
| Music, sound effect | On the timeline (see `editor`) |
| Voice | `voices={[{voice_id: @narrator, text: @script}]}`, no model (see `speech`) |
| Caption style | Read by the timeline's captions (see `editor`, `captions`) |

## Voices

A voice item is a **voice setting**: the provider's **voice id**, the **model** it speaks with, and
what's set on it (language, speed, instructions, the model's other settings). Global voices are
DeepShorts' own (115: Google, Cartesia and Sarvam `bulbul:v4-flash`, each described in its
provider's words); they are read-only, and a person can Copy one to their Library to change it.
Identical voices may exist under different names.

Find one by what it's like: `query` matches a voice's name **and its description**, and
`provider`, `model` and `language` narrow the list. The description is where to read what a voice
is like and what it's best for; there are no use-case, gender or accent fields. Each result's
`voice` shows provider, model and language; `library_get` gives the whole setting:

```text
library_search({type: "voice", provider: "sarvam", language: "hi", query: "calm"})
→ items: [{id: "li_v8k2m4qa", type: "voice", name: "Shubh", scope: "global", status: "ready",
   description: "A warm young Hindi voice for ads and explainers.", voice: {provider: "sarvam", model: "bulbul:v4-flash", language: "hi"}}]
library_get({item: "li_v8k2m4qa"})
→ {id: "li_v8k2m4qa", type: "voice", name: "Shubh", status: "ready", description: "A warm young Hindi voice for ads and explainers.",
   voice: {provider: "sarvam", voiceId: "shubh", model: "bulbul:v4-flash", language: "hi", sampleText: "…",
           sampleSource: "generated", wordsPerMinute: 150}, file: {url: "https://…/sample.mp3"}}
```

`wordsPerMinute` is measured from the spoken sample (about; an uploaded sample has none): see
`speech-direction` for fitting a script to a length. A `processing` voice (its sample is being made) can be
used; a `failed` one can't, and its `failure` says why (usually the provider doesn't know the
voice id). Nothing checks a voice id before its sample is spoken.

Speak with it by linking the node and **no model**: the voice's provider, id, model and settings
are used (see `speech`). If the person tagged a voice in chat, or picked one in a form's Voice
field, that voice is the context: use it this way. An edited voice speaks with its new details
from the next run.

## Not ready, failed, removed

- An item still being prepared (a video being converted, a voice whose sample is being made) is
  listed with `status: "processing"` and can't be placed yet: `[NOT_READY] Example narrator is still
  being prepared, try in a moment.` Do other work and try again shortly.
- A failed item is left out of searches; `library_get` gives its reason.
- An item deleted after you placed it leaves its node flagged `removed-from-library`
  (`node_find({canvas, flag: "removed-from-library"})`). Place another item and relink what used it.

## Adding to the Library

Save only when the person asks ("save this", "put it in our Library"). Never save on your own, and
never to tidy up. A saved item is **Private** to the team, the person its author; saving costs
nothing. DeepShorts' own (Global) items can't be saved over or changed.

**The usual path for a motion graphic or caption style:** make it on a canvas (`graphics`), give
the person the canvas's link, and ask them to check that it plays right. Then they either use the
node's ··· menu › **Save to Library** (or **Update in Library** for one placed from the Library), or
tell you "save it", and you call `library_save`.

`library_save` takes `name` for a new item (two items may share a name), or `item: "li_…"` to
update one of the team's Private items in place: its id, type and role stay. A canvas's graphic
node keeps the copy it placed; a timeline that uses the item follows its updates. Never both. The
source is exactly one of:

| Source | Give | Notes |
|---|---|---|
| A node | `canvas`, `node` (`v` for another version) | Its Ready version: an image, video, audio, motion graphic or caption style, or a timeline's newest render (render it first if it has none). An audio node also needs `type`: `music` or `sound-effect`. A graphic is saved as it plays: its code with its current input values as the defaults |
| A file the person has | `uploadId` and `type` | `image`, `video`, `music` or `sound-effect`; see below |
| Graphic code | `code` and `type` | `motion-graphic` or `caption-style`: the `/* graphic {…} */` header, then the code, as `graphics-code` writes it. It is checked before anything is saved |
| A voice | `provider`, `voiceId` | A new voice needs both; then any of `model`, `language`, `speed`, `instructions`, `settings`, `sampleText` |
| A look | `look: {base, values, elements?, text?}` | A new item of its base's type (see "Looks"): `name`, never `item` or `type`, and no `behaviour` or `vibe` |

Any item takes a `description` and `details` with its source (see "Writing a description").

A **new motion graphic** needs its card, whole or not at all: `description` (what it is and when to
use it) and `behaviour` (a line each on its timing, voice, background and wrapping), and
optionally `vibe` (`clean`, `premium`, `tech`, `data`, `playful`, `social` or `paper`). On an
update, leave them out to keep the item's.

**The words alone:** an item saved without a description leaves other agents nothing to pick it
by. `library_save({item: "li_q7m3x9ta", description: "…", details: "…"})` with no source changes
only those words on one of the team's Private items; a graphic's `behaviour` and `vibe` can go
with them (`behaviour` whole, a line each: a graphic saved from a node's menu may have none). Left
out, a field keeps its value; an empty one clears it.

### Writing a description

Write a description when you save, and give an item one that has none when the person asks.
Nothing writes them for you: they are what you know of the file. It is **1 to 3 sentences, at
most 500 characters**, what it is and where it fits, and where not. Put what a list leaves out in
`details` (up to 10,000 characters). Both are searched.

| Type | `description` | `details` |
|---|---|---|
| Image | What it is, and where to use it and where not | Any text in it, written exactly |
| Video | What it is, and where to use it and where not | A breakdown by timestamp (`0:00 …`, `0:07 …`) |
| Music | Genre or style, instruments, mood, tempo feel, any voice or speech (language, what kind), where it fits under a video | Notes on how it moves, if useful |
| Sound effect | What the sound is and what it suits | Anything more on it, if useful |
| Voice | What it is like, its language and accent, its best use | |
| Motion graphic, caption style | What it is and when to use it, and when not | |

```text
library_save({item: "li_q7m3x9ta", description: "A launch cover in warm orange with the title Launch day. Use it as a thumbnail or opening card; not on a dark reel.", details: "Text in the picture: Launch day"})
library_save({uploadId: "up_p4k8s2zd", type: "music", name: "Calm bed", description: "Soft piano and pads, calm and warm, slow tempo, no voice. Under a calm explainer voice; not for fast cuts."})
```

An image or video can't be looked at yet (see "The three levels"): describe it from what the person
told you or what you made it from, and place it with `library_use` then `node_look` to see it.

On a voice update, give only what changes: fields you
leave out keep their values, and the sample is spoken again only when what the provider hears
changed.

```text
library_save({canvas: "s_k3f9qm2t", node: "n_c4v8r2pa", name: "Launch cover"})
→ {id: "li_q7m3x9ta", type: "image", scope: "private", name: "Launch cover", status: "ready", link: "https://deepshorts.ai/library/?item=li_q7m3x9ta"}
```

**A file on the person's computer:** `library_upload({contentType: "audio/mpeg", sizeBytes: 3400000})`
(no canvas needed, up to 2 GB; PNG, JPEG, WebP, MP4, QuickTime, WebM, MP3, WAV or M4A) answers
`{uploadId, url, method: "PUT", headers, expiresAt}`. PUT the file's bytes to `url` with exactly
those headers before it expires, then `library_save({uploadId, type, name})`.

**You never delete.** There is no delete tool. Give the person the answer's `link`: they open the
item in the Library and rename or delete it there. Do the same when they ask you to remove or
undo a save.

If a tool refuses (`[NOT_READY] @cover has no Ready version to save yet.`), fix what it names and
try again. A file the person gives you for one canvas only goes on the canvas instead
(`upload_media` or `node_write(fromUrl)`, see `canvas`).
