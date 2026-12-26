# canvas_script, in full

Part of the `canvas` skill. A script is plain JavaScript statements (no function around them)
that reads the canvas and places, links, changes or deletes nodes. It runs once over the latest
canvas, in its own sandbox, and everything it changes lands as one change.

```text
canvas_script({canvas, source | script, params?, rev?, message?, run?, fresh?, confirm?})
→ {rev, applied: ["added @scene_1 (Draft) in Visuals", …, "run"], log?: [...], run?: {...}}
```

- `rev`: leave it out. The server remembers what it last showed you, and the script stands on
  that: if someone changed the same thing since, the script is refused (`CHANGED`) and nothing
  lands. The script itself always sees the latest canvas.
- `message`: the change's message in History (default "Ran a script: " and its first change).
- `run: true`: also run what the script placed or touched that never ran (Drafts, and nodes whose
  first run failed or was cancelled) and the nodes that have run whose recipe it changed, past
  what its own `run(...)` calls name. `fresh`, `confirm`: as `run`'s.

## What a script has

| Name | What it is |
|---|---|
| `canvas` | The canvas: read it and change it (below) |
| `run(targets)` | What to run once the change lands; call it at the end |
| `console.log(...)` | Printed lines come back in `log` (up to 50 lines, 2,000 characters each) |
| `params` | What you passed as `params` (`{}` when nothing); a `{node}` param is the node's handle, as `canvas.node(id)` gives it |

Not there: `fetch`, timers, `await`, files, the environment. `Math.random()` is seeded and `Date`
is fixed to the call's time.

## The canvas

| Call | Does |
|---|---|
| `canvas.node(ref)` | A node by its id (`"n_k3f9qm2t"`, with or without the `@`), from the view; refused when there's none, and refused for a name (`Use the node's id (n_…) from the view: @scene_2 is n_p4w8d2nh.`) |
| `canvas.find({group?, kind?, state?, name?, tool?})` | Nodes in canvas order; `name` matches a part (`"scene_"`). A search, so it takes names |
| `canvas.stages()` | The stages (handles) in order |
| `canvas.stage(ref)` | A stage by handle, id or name; refused when there's none |
| `canvas.addStage(name, {at?})` | A new stage (a short plain name, 1 to 40 characters), last unless `at` (1 to the count + 1) |
| `canvas.group(ref)` | A group by handle, id or name; refused when there's none |
| `canvas.addGroup(name, {stage, at?, note?})` | A new group in a stage (`stage` is required: a group goes in a stage), last in it unless `at` |
| `canvas.add(kind, {group?, stage?, name, recipe?, inputs?, note?, schema?, outputs?})` | Places a node (a Draft when it has a recipe); `group` is an existing group, by name, id or handle; without one, the node goes in the Unsorted of `stage` (by name, id or handle), else of the first stage. `kind` is the tag the view prints: `canvas.add("timeline", {name: "clip"})` as `<timeline name="clip" />`, `"image-editor"`, `"input"` (a code node with `variant: "timeline"` or `"image-editor"` is the same). `outputs` as in `node.update`: `{teaser: {size: "720p"}}` |
| `canvas.agent(skill, {name, task, group?, stage?, inputs?, grants?})` | An agent node (tool `agent`), in `group`; left out, in the group "Agents" when there is one, else in the Unsorted of `stage` (or the first stage) |

Groups and stages are never made on the fly. A name that isn't there is refused (`There's no group
called Visuals: add it first, like canvas.addGroup("Visuals", { stage }).`); a new canvas has
neither, so add a stage first. A node with no group goes in its stage's Unsorted (made when it first
holds a node, at the top of the column with no frame; it can't be renamed, moved or deleted, and
`stage.groups()` leaves it out). A canvas holds a limited number of stages and groups;
when an add is refused for that, merge two first.

A `recipe` is `{tool, model?, prompt?, settings?, captions?, beats?, lipsync?}`, the same recipe a
text-view line holds; only the model's own settings go in `settings`. `beats` (`{model: "beat-this"}`)
goes on an Audio or a Video recipe, `lipsync` (`{model: "rhubarb"}`) on an Audio one. `captions`
(`{model, language?}`) goes on an Audio recipe: the voice carries its words,
linked as `voice.part("captions")` (`"@n_m5b2k8xc.captions"`). A Caption node is for words with
no Audio node of their own (a video, a form's recording):

```js
const voice = canvas.addGroup("Voice", { stage: "Assets" });   // the stage Assets is there already
canvas.add("audio", { group: voice, name: "voiceover",
  recipe: { tool: "generate_speech", model: "eleven_v4",
    settings: { voices: [{ voice_id: "FZkK3TvQ0pjyDmT8fzIW", text: "@n_8t3kq7w2" }], language: "hi" },
    captions: { model: "scribe_v3", language: "hi" } } });
canvas.add("caption", { group: voice, name: "talk_words",
  recipe: { tool: "transcribe", model: "scribe_v3", settings: { url: "@n_t5n7c3hb", language: "hi" } } });
```

In a script a node is named by its id (the `id` on its view line); its `name` is a field you can read.
The text view you edit with `canvas_edit` names nodes and links by name.

## Nodes and groups

A node handle reads `id`, `name`, `kind`, `group` (its name), `state`, `v` (from its versions and
jobs), `recipe` (the recipe in force, with the script's own changes), `note`, `uses` and `usedBy`
(names), and `content`, and has these calls:

| Call | Does |
|---|---|
| `node.update({name?, recipe?, prompt?, settings?, inputs?, note?, schema?, outputs?})` | `recipe` replaces the recipe (inputs it doesn't name stay); `settings` alone merges, `null` removes a key; `inputs` relinks the fields it names (`{ start_image: still }`, a list for a list field, `null` clears one). Any other key is refused by name. Its line says only what changed |
| `node.link(input, refs)` / `node.unlink(input)` | Sets or clears one input's links |
| `node.move(group, {before?})` | Moves it to an existing group, last or before a node there; `node.move(stage)` (a stage handle) or `node.move(undefined, {stage})` to that stage's Unsorted |
| `node.delete()` | Deletes it |
| `node.field(name)` | A link to an Input node's form field: `form.field("video")` |
| `node.part(path)` | A link to a part of a JSON node: `script.part("scenes[1].prompt")` |

A stage handle reads `id`, `name`, `place`, and has `stage.groups()`, `stage.rename(name)`,
`stage.move({to})` (a place from 1 to the number of stages), `stage.delete()` (only when it has no
groups) and `stage.addGroup(name, {at?, note?})`.

A group handle reads `id`, `name`, `stage` (its stage handle) and `place`, and has
`group.add(kind, {...})` (`canvas.add` in that group), `group.rename(name)` and `group.move({stage?, to?})`: another stage, a place in it, or both (no `to`: last).

## Changing a recipe

A node never run (`state` `"draft"`, `v` 0) is a plan: `node.update` of its recipe saves with the
script. A node that has run (`v` above 0) changes its recipe only in a script that runs it:
`run("n_k3f9qm2t")` (or `"n_k3f9qm2t+"`) naming it, or `run: true`. The change travels with that run;
the canvas's recipe isn't rewritten, and the new version records the recipe that made it.

```js
const s1 = canvas.node("n_k3f9qm2t");                  // @scene_1, has run: v 2
s1.update({ settings: { resolution: "4K" } });
run(s1);                                               // the 4K goes with this run
```

Without a run naming it, the script is refused at the call that made the change:
``[INVALID] Line 2: node.update: @scene_1 has run: change its recipe with a run (`run: true`), or it stays as v2 made it.``
A group target (`"group:Visuals"`) doesn't name its nodes for this. A node being made can't change
its recipe (`@scene_1 is being made: wait for it or cancel it, then change its recipe.`). A setting
the model doesn't take is refused at the call that set it.

## Links

A link is a handle, `"@n_8t3kq7w2"` (a node's id), `"@n_8t3kq7w2.part"` (`"@n_8t3kq7w2.scenes[1].text"`),
`node.field(x)` or `node.part(p)`. A link written with a name (`"@script"`) is refused with the same
message as `canvas.node`. In `inputs` give `{field: link}` or `{field: [link, …]}`. In `settings`, a
top-level value that is a link (or a list of only links) becomes an input link, as
`url={@audio}` does in the text view; a plain string naming no node stays text. A link inside a
setting's object or list (a voice's `text: "@n_8t3kq7w2"`) is stored by id too, and printed back by
name. `prompt` (or an agent's `task`) may be a link too: it becomes words holding that one tag,
`[@script](ds://node/n_8t3kq7w2)`, filled when the run starts. Inside words, write a tag in braces by
id, as the text view does by name: `"Ink. {@n_8t3kq7w2.scenes[1]}, wide shot"`, a voice's
`text: "Hi. {@n_8t3kq7w2}"`, an agent's `task`; for a node this script made, `{@${script.id}}` in a
template string. A name there is refused with the id to write; other braces stay words.

## Reading content

`node.content` is the current version of a text, caption or code node as a string, and of a
JSON node as parsed JSON. Content over 256 KB (or past 2 MB for the whole canvas) and every other
kind aren't sent: reading them refuses, so read those with `node_read` first.

```js
const plan = canvas.node("n_d3m8w2qa").content;          // a JSON node: {scenes: [{prompt}, …]}
const visuals = canvas.addGroup("Visuals", { stage: "Assets" });
plan.scenes.forEach((scene, i) => canvas.add("image", { group: visuals, name: `scene_${i + 1}`,
  recipe: { tool: "generate_image", model: "gemini-3.1-flash-image",
    prompt: canvas.node("n_d3m8w2qa").part(`scenes[${i}].prompt`), settings: { aspect_ratio: "9:16" } } }));
run(canvas.find({ group: "Visuals", state: "draft" }));
```

## run(targets)

`run(...)` takes a handle, `"n_…"`, `"n_…+"` (it and everything after it), `"group:Name"`, a
group handle, or a list of these. Nothing runs inside the script: once the change lands, the
targets run as `run` would (what they use and isn't Ready joins,
consent rules ask first). Each node runs its recipe in force with the script's changes; a failed
node's rerun sends the same request again. A target the script deletes is refused.

## Refusals

A refusal changes nothing. It names the line and the call, in the canvas's own words:

```text
[INVALID] Line 3: canvas.add: scribe_v3 needs a file.
[INVALID] Line 3: canvas.add: There's already a node called @scene_1: pick another name.
[INVALID] Line 1: canvas.node: No node n_z9x4w2qa on the canvas.
[INVALID] Line 1: canvas.node: Use the node's id (n_…) from the view: @scene_2 is n_p4w8d2nh.
[INVALID] Line 2: The script stopped: Cannot read properties of undefined (reading 'forEach')
[LIMIT] The script makes more than 200 changes: split it into parts.
[LIMIT] The script ran over 10 s: split it into parts.
[INVALID] The script couldn't run: it used over 256 MB of memory.
```

- Every operation counts (adding, changing, linking, moving or deleting a node; adding, renaming
  or moving a group): up to 200 a script. Split bigger work into parts, one group at a time.
- A name that's taken is refused. To change nodes an earlier script placed, find them
  (`canvas.find({name: "scene_"})`) and `update` them instead of adding them again.
- `applied` is folded past 20 lines ("+31 more in Visuals"); `canvas_view` shows the result.

## Scripts a flavor or skill ships

A flavor or skill can ship scripts in its `scripts/` folder; the kind is in the file name:
`*.canvas.js` runs with `canvas_script`, `*.timeline.js` with `doc_script` on a timeline,
`*.image.js` with `doc_script` on an Image Editor node. `skill_get` gives each
as `{path, kind, tool, use, params, header, code}`: `header` is a comment DeepShorts writes from
the script's own (when to use it, how to run it as is, each param), `code` is the code alone.

```text
canvas_script({canvas, script: "talking-head-edit/scripts/setup.canvas.js", params: {topic: "Tides", research: false}})
```

- `script` is `"{flavor or skill}/scripts/{file}"` (its slug or id), read from the version this
  canvas runs: the published one (a flavor or skill never published: its draft).
- `params` is checked against the script's comment: an unknown param, a wrong type or a missing
  required one is refused, naming what the script takes; params you leave out take their
  defaults. Types: `boolean`, `number`, `string`, `text` (long text; @tags in it go as written),
  `string[]`, `number[]`, choices (`"en"|"hi"`), and `node` or `node:image` (give a node's id or
  name; the script gets the node). At most 16 KB.
- `script` or `source`, never both. A `.timeline.js` or an `.image.js` sent here is refused, naming `doc_script`.
- Run it as is, or write your own from it (`source`): it's a starting point. A script you write
  needs no comment; `params` with `source` go to it as given, but a source that opens with a
  params comment (copied with its header, say) gets that comment's defaults, and its required
  params must be passed.
- **Lines count from the first line of code**: the comment is left out when it runs, so
  `Line 3` is the code's third line, as `code` shows it.
