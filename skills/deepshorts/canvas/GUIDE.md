---
name: canvas
description: How a DeepShorts canvas works and how to change it - the text view (canvas_view, shortening, full), exact-text edits with canvas_edit (add, change, rename, move, delete, stages and groups, refusals), bulk changes with canvas_script (a short JavaScript, one change; your own, or one a flavor or skill ships, run by name with params), recipes as Drafts and runs (run targets, what joins, reuse and fresh, etaSeconds and checkAfterSeconds, run_wait, failures and Not run, run_cancel), reading and writing node content (node_read, node_write, upload_media), a sound's beats (beats on its line, run with only "beats", links, removing them), node_find, node_look, versions, collaboration with others, the comments people leave on nodes and on a timeline's clips and scenes (comment_list, comment_read, comment_reply, comment_resolve, handled only when the person asks), and node links for people. Read first, before any canvas or run tool.
metadata:
  version: "42"
---

# The canvas

In an installed copy: if a tool refuses something this guide says, see *When something is refused* in the DeepShorts skill.

A canvas holds ordered **stages** (the steps of the work) holding **groups** (the kinds of
thing inside a step) holding **nodes**. A node has a
name (`@scene_3`, unique in the canvas), a kind (`image`, `video`, `audio`, `text`, `json`,
`caption`, `code`, `posting`, `input`, `timeline`, `image-editor`), optionally a **recipe** (what it runs: a
tool, a model, its settings and links), and **versions**: every change makes a new one, kept.

You see the structure as text and change it with exact text edits, like editing a file. Each node
line shows its id. The text view names nodes and links by name; everything else you write (tool
arguments, the `canvas_script` SDK) names a node by its id, the `id` on its view line. In a tool
argument, a name only one node has is taken as that node; the SDK refuses a name, with the id to
use. The id stays the same when someone renames the node. A new line you add has no `id` (nor
`state` or `v`): it gets them when it is made, and any copied from another line is left out.

| You want to | Use |
|---|---|
| See stages, groups, nodes, recipes, links, states | `canvas_view` |
| Place, change, link, rename, move, delete nodes; rename, move or delete stages and groups | `canvas_edit` |
| Add a stage or a group (others may be adding theirs too) | `canvas_script` with `canvas.addStage(...)`, `canvas.addGroup(...)` |
| Read a node's content (a script, a JSON), a file's link, who made a version | `node_read` |
| Write a node's content, bring in a file, go back to an old version | `node_write` |
| Run Drafts and what they need; change a recipe that has run | `run`, or `run: true` on `canvas_edit` |
| Wait, look, stop | `run_wait`, `run_status`, `run_cancel` |
| Find nodes by structure | `node_find` |
| Look at any node as it is now: a timeline, a motion graphic, a video, an image (to you only) | `node_look` |
| Ask the person to fill a node, or pick (MCP) | `node_ask` (a form, a file), `node_show` (shows them nodes, to look or pick; not for you to look: that is `node_look`) |
| What others changed (MCP) | `canvas_changes` |
| A file from the person's computer (MCP) | `upload_media`, then `node_write(fromUpload)`; with no shell, an empty node they drop it on (`references/nodes.md`) |

Every tool takes `canvas` over MCP: `"s_k3f9qm2t"` or the canvas's link (`canvas_list` and
`canvas_create` answer both; see `deepshorts`). Our in-app agent has it pinned and never passes
it. `upload_media`, `canvas_changes`, `canvas_list` and `canvas_create` exist over MCP only.

## Every task

1. `canvas_view` the whole canvas before you change anything (a group's view is enough only on
   your first read, or when what you read is too old to check from: otherwise a part shows you
   only that part).
2. Read the content you'll build on: `node_read` the script, the form (`@inputs`), the research.
3. Place the plan as Drafts with `canvas_edit` (nothing is charged), with a `message`.
4. Run it: `run: true` on the edit, or `run` with a target. If the person asks what it costs,
   `estimate` first.
5. Wait the `checkAfterSeconds` it gives, then `run_status` (see Waiting); fix what failed.
6. Check the result on the canvas (`canvas_view`, `node_read`, `node_look`) before you say done.

## The text view

```text
<canvas id="s_k3f9qm2t" title="EV price breakdown" rev="47">
<stage name="Input" id="st_k3f9qm2t">
  <input name="inputs" id="n_b2m6t9xk" fields="video, topic, voice" state="ready" v="1" />
  <group name="Source" id="g_7cy1eawb">
    <caption name="transcript" id="n_d7q4h2yn" tool="transcribe" model="scribe_v2" url={@inputs.video} language="hi" state="ready" v="1" />
  </group>
</stage>
<stage name="Script" id="st_m4q8z2rw">
  <group name="Script" id="g_p2d6n9kx">
    <text name="script" id="n_8t3kq7w2" context={[@analysis]} state="ready" v="3" preview="Scene 1. A student at a desk…" chars="2210" />
  </group>
</stage>
<stage name="Assets" id="st_h7c2x9ed">
  <group name="Visuals" id="g_c8w3t5ma">
    <image name="scene_1" id="n_k3f9qm2t" tool="generate_image" model="gemini-3-pro-image" prompt="A student at a desk, warm light" aspect_ratio="9:16" reference_images={[@hero]} state="ready" v="2" />
    <image name="scene_2" id="n_p4w8d2nh" tool="generate_image" model="gemini-3.1-flash-image" prompt="Close-up of the dashboard screen showing the EMI breakdown, the number 1.38 crore large and…" chars="1240" aspect_ratio="9:16" state="draft" />
    <image name="hero" id="n_h7c2x9ed" library="li_m4q8z2rw" state="ready" v="1" />
  </group>
</stage>
<stage name="Publish" id="st_q9v4b6ne">
</stage>
</canvas>
```

- Stages in their order, each holding its groups in their order, each holding its nodes (one line
  per node, indented one level deeper than its group). An empty stage or group prints its open and
  close lines like any other (`Publish` above), so you add into it by its open line.
- A node needs no group. Node lines straight inside a `<stage>`, before its groups and with no
  `<group>` line (`@inputs` above), are the stage's **Unsorted** nodes: drawn at the top of its
  column with no frame. A lone node (the flavor's Input node, one reference) goes there; a set of
  related nodes gets a group.
  `id` (`st_…`, `g_…`) sits right after `name` on stage and group lines too, and is read-only the
  same way: leave it as it is, give a new line none.
- One line per node. Text values in quotes; numbers, booleans, lists and links in
  braces: `duration_seconds={8}`, `generate_audio={false}`, `aspect_ratio="9:16"`,
  `reference_images={[@hero, @logo]}`, `prompt="Ink. {@script.scenes[1].prompt}"`.
- `tool`, `model` and the settings (named as the model names them) are the recipe. A node with no
  recipe (an upload, a written script, a Library node) has no `tool`.
- **Read-only** (read from the node's versions and jobs, never write them): `state` (draft: never
  run; pending: being made; ready; failed; cancelled. A failed or cancelled run leaves no version:
  the node keeps its last Ready `v` and the reason is the node's `reason`), `pending` on a pending
  node (`queued`: waiting for room; `waiting`: for a node it uses; `making`: being made, `making
  40%` when its progress is known), `v` (the current Ready version), `flags` (input-changed, not-run, removed-from-library), `reason`, `chars`, `preview`,
  `library`, `form`, `fields`.
- `id` (`n_k3f9qm2t`) never changes, even when the node is renamed. It sits right after `name` and is
  read-only: leave it as it is, and give a line you add none (it gets one when it's made). It is
  what you pass to a tool to name the node. Details: `references/text-view.md`.
- `state="pending" v="2"` means v2 is current while v3 is being made. `pending="queued"` for long
  is the org's line of runs (others' clips ahead of it), not a stuck node: `run_status` gives the
  wait.
- A line's recipe is the **recipe in force**: for a node that has run, the recipe its current
  version was made with (after a failed, cancelled or not-run try, the request that try sent);
  for a node never run, the plan you placed.
- **Shortened values**: over ~120 characters a value prints its start, an ellipsis and
  `chars="1240"`. To edit it, read it whole first: `canvas_view({canvas, node: "n_p4w8d2nh", full: true})`.
- A whole canvas prints up to ~300 node lines; groups past that print collapsed
  (`<group name="Visuals" id="g_c8w3t5ma" nodes="48" collapsed />`): read them with `canvas_view({canvas, group: "Visuals"})`.
- `changes` at the top of the answer lists what others did since your last read.

Every attribute, every node kind and every recipe as a line: `references/text-view.md`.

## Changing it: canvas_edit

Each edit is `{old, new}`: `old` is text copied from the view that appears **exactly once**
(spaces included), `new` replaces it. All edits in a call apply together or not at all, as one
change, with your `message`.

**Add a node**: anchor on a line that's there (the node before it, or its group's open line; for a
node with no group, its stage's open line, the new line one level in):

```text
canvas_edit({canvas: "s_k3f9qm2t", message: "Added scene 3's image", edits: [{
  old: '    <image name="hero" id="n_h7c2x9ed" library="li_m4q8z2rw" state="ready" v="1" />',
  new: '    <image name="hero" id="n_h7c2x9ed" library="li_m4q8z2rw" state="ready" v="1" />\n    <image name="scene_3" tool="generate_image" model="gemini-3-pro-image" prompt="The EMI table on a phone, held in one hand" aspect_ratio="9:16" reference_images={[@hero]} />'}]})
→ {applied: ["added @scene_3 (Draft) in Visuals"]}
```

**Change a recipe**: edit the attributes; the read-only ones stay as they were, written as they
were or left out. The rule:

- **A node never run is a plan.** A change to its recipe (tool, model, prompt, settings) saves at
  once, nothing is charged.
- **A node that has run changes its recipe only with a run.** Pass `run: true`: the change travels
  with that run, not the canvas. The canvas's recipe isn't rewritten; the new version records the
  recipe that made it, and the line shows it once that version is Ready.

```text
canvas_edit({canvas: "s_k3f9qm2t", run: true, message: "Scene 1 at 4K", edits: [{
  old: 'aspect_ratio="9:16" reference_images={[@hero]} state="ready" v="2" />',
  new: 'aspect_ratio="9:16" resolution="4K" reference_images={[@hero]} state="ready" v="2" />'}]})
→ {applied: ["@scene_1: resolution 4K (for this run)", "run"],
   run: {run: "rn_h2k8w4qe", state: "running", nodes: [{node: "@scene_1", id: "n_k3f9qm2t", state: "pending"}], …}}
```

Without `run: true` it's refused, and nothing changes:
``[INVALID] Line 14: @scene_1 has run: change its recipe with a run (`run: true`), or it stays as v2 made it.``
While a node is being made its recipe can't change:
`@scene_1 is being made: wait for it or cancel it, then change its recipe.`
Links, names, stages and groups change at once and run nothing. A node never goes back to Draft, and
nothing reruns by itself.

`old` only needs to be unique: a distinctive slice of a line is enough. Rename, move, delete and
groups: `references/edits.md`.

- **Edits apply to the latest text.** Leave `rev` out: the server remembers what it last
  showed you, and your edits stand on that. If others changed other things since and every
  `old` still matches once, your edits land. If someone changed the same thing since you read,
  the whole call is refused with `CHANGED` (see Working with others). If an `old` no longer
  matches, the whole call is refused with the closest real line: `INVALID` when you had read the
  latest, `STALE` when the canvas moved on since you read. Copy that line and try again (after
  `STALE`, read again first: `canvas_changes` or `canvas_view`).
- **Every problem is listed at once**, each with its line:
  `[INVALID] Edit 2: old text not found at rev 47. Closest, line 14: '…' (differs at 'aspect_ratio')`
  (`[STALE] …` with the same words when the canvas moved on since you read),
  `[INVALID] Line 12: gemini-3.1-flash-image takes reference images up to 14, not 16.`,
  `[INVALID] Line 9: @scene_3 would use itself through @prompt_3: links can't make a loop.`
- `[NOT_READY] Read @scene_2's prompt in full first` means `old` touched a shortened value.
- `run: true` runs, in the same call, the Drafts the edit placed or touched (and touched nodes
  whose first run failed or was cancelled) and the nodes that have run whose recipe it changed
  (see Runs). A node you only relinked isn't run: name it in `run`.

## Inputs: links and media

In the text view a link names the node: it points at a node or one part of its output: `@hero`, `@inputs.video` (a form field),
`@script.scenes[1].text` (a JSON path), `@edit.video` (a timeline's render, its words
`@edit.video.captions` when its output asks for captions), `@card.video` or `@card.still` (a motion graphic's renders). Links
decide the run order and flag "Input changed" when the part used changes. No loops: a link that would make one is refused.

A media setting (`reference_images`, `start_image`, `video`, `audio`, `url`…) takes, in order of
preference:

1. **A node link**: `start_image={@scene_1}`.
2. **A Library item**, by its id in quotes, no node placed: `start_image="ds://library/li_…"`,
   `reference_images={[@hero, "ds://library/li_…"]}` (nodes first, then items; both count toward
   the model's limit; see `library`). A built-in tool's input takes nodes only.
3. **An upload or a web file**: `upload_media` and `node_write(fromUpload)`, or
   `node_write(fromUrl)`, make a node; link it. A web link in the setting itself is refused.

A text setting (`prompt`, an agent's `task`, a voice line's `text`) is words with tags in braces:
`prompt="Watercolor, soft light. {@prompts.scene_3}, wide shot."`. Each tag is a link: the run waits
for its node, takes its newest Ready text when it starts, and the version keeps the words sent. A
tag reads a text (`{@script}`), a JSON part (`{@prompts.scene_3}`, `{@script.scenes[1]}`; a part that
isn't words goes as JSON), a form's field (`{@inputs.topic}`), or a Caption node's `.text`, `.words`
or `.lines` (a Video or Audio node's: `{@clip.captions.lines}`; words and lines go one a line, `0.22 →
0.40 | Which`). `{{` and `}}` are plain braces; an `@` with no braces stays a word. A whole value that
is one link still reads (`prompt={@prompts.scene_3}`). A tag to a node that isn't there is refused;
an empty text at the run fails it ("@prompts.scene_3 has no words yet.").
`context={[@research]}` adds manual context links (they flag and order, they pass no data);
`after={[@voiceover]}` adds a manual order link.

## Runs

A recipe node is a **Draft** (a plan) until it runs. `run` takes targets:

| Target | Runs |
|---|---|
| `n_r6v3m8tz` | That node (@scene_3); any input it uses that isn't Ready (Draft, Failed, Cancelled) joins and goes first |
| `n_8t3kq7w2+` | It (@script) and everything after it, in link order |
| `group:Visuals` | The group's Drafts, Failed and Cancelled nodes (its Ready ones stay) |

- Order comes from the links; nodes with no link between them run at once. Ready inputs are
  reused, never run again.
- **The same recipe and inputs on the same node never charge twice** (the answer says
  `reused: true`). `fresh: true` asks for a new take and charges again.
- The price is its own tool, `estimate` (What a run will cost, below); `run` doesn't take it, and
  its answer carries no credits. Wait `checkAfterSeconds`, then `run_status`.
- Running a Ready node makes its next version; what uses it is flagged "Input changed", not
  rerun, unless the target was `n_…+`. Nothing reruns by itself.
- **A change for one run travels with the run**: `changes` changes a node's recipe for this run
  only, for a node the target names (`n_k3f9qm2t` or `n_k3f9qm2t+`; a group target doesn't name
  them). The new version records the recipe that made it; the canvas's recipe isn't rewritten.
  This is how a node that has run gets a new model, prompt or setting:

```text
run({canvas: "s_k3f9qm2t", target: ["n_k3f9qm2t"],
     changes: {"n_k3f9qm2t": {model: "gemini-3.1-flash-image", settings: {resolution: "4K"}}}})
```

  A change for a node the run doesn't name is refused: `@scene_2 (n_p4w8d2nh) isn't in this run:
  name it in the run to change its recipe.` In `changes`, `tool`, `model` and `prompt` replace and a setting
  set to `null` is removed.
- **A timeline or a motion graphic renders itself**: `run({canvas, target: ["n_eeeeeeee"]})`
  renders `video` (`only: "teaser"` another of its outputs; `version: 3` an older version's). The
  render makes the version: its Draft is saved first ("Saved for a render") and the render lands in it; a timeline's render saves the graphics its clips follow first, and a graphic with errors refuses it;
  the answer's node names its `output` and `render`. Named with a node that renders something
  else, or has no outputs, a run with no `only` is refused: `@card renders by its outputs: run it
  with only: "video".` There's no render tool. Link `@edit.video` or `@card.video` where a video
  is needed. An Image Editor node renders the same way: run it, get its picture, read as `@cover`. Outputs and their settings: `editor`,
  "Rendering"; a graphic's (a PNG `still` too): `graphics`, "Looking and rendering".

```text
run({canvas: "s_k3f9qm2t", target: ["n_8t3kq7w2+"]})
→ {run: "rn_c4h8t2qa", state: "running",
   nodes: [{node: "@script", id: "n_8t3kq7w2", state: "pending"}, {node: "@voiceover", id: "n_m5b2k8xc", state: "pending", detail: "waiting for @script"},
           {node: "@voiceover_scenes", id: "n_w3q9h4rj", state: "pending", detail: "waiting for @voiceover"}],
   etaSeconds: 190, checkAfterSeconds: 120, next: "Still running: wait checkAfterSeconds, then run_status"}
```

**Waiting.** `etaSeconds` is the expected time to the end and `checkAfterSeconds` is when to look
next (5 to 120 s); both count down, so read them from each answer. The server isn't your clock:

1. If your client turned the call into a task, there is nothing to do; it polls at that interval
   and the task ends with the run.
2. Otherwise wait `checkAfterSeconds` yourself (do other work, or a shell `sleep`, or your timer),
   then call `run_status`; repeat with the new `checkAfterSeconds` while `state` is `running`.
3. Only if you have no way to wait (a chat connector), call `run_wait`. It holds up to 40 s a
   call; call it again while `settled` is false. `mode: "any"` wakes on the first node to settle.

**Waiting for the person to fill in `@inputs`.** A flavor's Input node with required fields still
empty prints `needs="clip, topic"` and shows **Needs your input** on the board. Give the person the
node's link, end your turn, and read `@inputs` again when they say continue. Only while they fill
it in right now, or when you run with nobody to answer you, `run_wait({canvas, nodes:
["n_b2m6t9xk"]})` on the Input node: it wakes (`woke: "answered"`) when they submit, and `missing`
names what's still empty meanwhile (`references/nodes.md`, "Files and answers from the person").

```text
sleep 120
run_status({canvas: "s_k3f9qm2t", run: "rn_c4h8t2qa"})
```

`run_wait` answers the same run:

```text
run_wait({canvas: "s_k3f9qm2t", run: "rn_c4h8t2qa"})
→ {run: "rn_c4h8t2qa", state: "failed", settled: true, woke: "failed",
   nodes: [{node: "@voiceover", id: "n_m5b2k8xc", state: "failed", reason: "ElevenLabs doesn't know this voice ID."},
           {node: "@voiceover_scenes", id: "n_w3q9h4rj", state: "draft", reason: "Not run: @voiceover failed"}],
   next: "@voiceover failed: run n_m5b2k8xc+ again, changing its recipe in that run if it needs it"}
```

- Quick work (speech, a short transcription, up to ~30 s, no image) may come back done in the
  same call. Images and longer work come back `running` (or as an MCP task in clients that use
  Tasks; the task is the run). `run_status` shows live detail ("Queued, waiting for capacity",
  "rendering 42%") and answers at once.
- **A failure stops only what comes after it** ("Not run: @voiceover failed"); a node that wasn't
  run keeps the version it had and is flagged not-run. A failed run leaves no version, so running the
  failed node again sends **the same request** again. To fix it, change its recipe in that run
  (`run` with `changes`, or `canvas_edit` with `run: true`), then carry on with `n_m5b2k8xc+` (@voiceover and what follows).
- `run_cancel` cancels what hasn't reached a provider, at no cost; what has finishes, is paid
  and lands Ready (listed under `finishing`). When you cancel some nodes, what waited for them
  is Not run; cancelling a whole run cancels every job in it. Drafts stay: delete them with
  `canvas_edit`.
- A run over the consent limit is refused once with `NEEDS_CONFIRM` and its credits: ask the
  person, then run again with `confirm: true`.

## Reading and writing content

The view holds structure; content lives in versions. Read it with `node_read` (text pages by
lines; a media node answers its file in `outputs`: `outputs.image.url`, size, length, stills).
Write it with `node_write`, from exactly one source:

| Source | For |
|---|---|
| `content` | The whole text or JSON (a new script) |
| `edits` | Exact `{old, new}` changes inside a text or a JSON node's text (copied from `node_read`) |
| `fromUrl` | A public image, video or audio link, copied in (≤2 GB, answering within 40 s). Its kind is what the file is, by its own bytes: a link with no extension or a generic type works; a web page is refused |
| `fromUpload` | An `upload_media` id, once its bytes are PUT |
| `fromVersion` | An older version, to go back |
| `outputs` | A timeline's, a motion graphic's or an Image Editor node's outputs (its render settings by name), the whole map, with `node` alone: no `baseVersion`, no version made (`editor`, "Outputs"; `graphics`, "Looking and rendering"; `image-editor`) |

Drafts of a schema node (`draft`, `draftRev`), what a graphic or timeline takes, and the
schema check: `references/node-write.md`.

For an existing node pass `baseVersion`, the `v` you read (0 when it has no Ready version). Give
`node` (an existing node's id) or, for a new node, `name` instead: it needs `kind` (except from a
URL or upload) and can take `group` (a group, or a stage for its Unsorted, by name or id; left
out, the first stage's Unsorted). A `name` already on the canvas is refused
(`@scene_2 is already on the canvas (n_p4w8d2nh): write to it with node "n_p4w8d2nh", or pick another name.`).

```text
node_write({canvas: "s_k3f9qm2t", node: "n_8t3kq7w2", baseVersion: 3,
            edits: [{old: "the number 1.38 crore", new: "₹1.38 crore"}]})
→ {node: "@script", id: "n_8t3kq7w2", v: 4, state: "ready", flagged: ["@voiceover (n_m5b2k8xc)"]}
```

`flagged` lists nodes now "Input changed": rerun them if they should follow. When you write a
node from others (a script from the research), pass `context: ["@n_f6v2s8gm"]` (ids). Uploads, outside
links and JSON views: `references/nodes.md`.

## A sound's beats

An Audio or a Video node can hold its sound's **beats**: where each beat and bar falls, so cuts
and graphics land on the music (what they hold and when to get them: `music`, "A track's
beats"). They are found from the sound, into the same version, as a voice's captions are.

| You want | Do |
|---|---|
| A new sound that brings its beats | Write `beats={{ model: "beat-this" }}` on its line, after its settings and `captions`, and run it. Every later sound of that node brings new ones |
| Beats for a sound that has none (a Library track, an upload, a video) | `run({canvas, target: ["n_m7u2s5ic"], only: "beats"})`: a new version, the same sound. Only the finding is charged; about 15 seconds |
| Its beats failed (the sound landed) | The same `run` again finds them into that version |
| To read them | `node_read`: `outputs.beats`, the map in a few lines (`bpm`, `perBar`, `steady`, `firstBars`, `parts`, `hits`, `count`). A Library track's are in `library_get` before you place it; every beat is `library_view`'s |
| No beats any more | `node_write({canvas, node: "n_m7u2s5ic", baseVersion: 2, remove: ["beats"]})`: the sound stays, later sounds come without them |

- **Links:** `@music.beats` is the whole map and `@music.beats.times` every beat, in seconds from
  the start of the file; the rest by name: `.bars` (which of `times` start a bar,
  counted from 0: places, not seconds; a script's and a graphic's `bars` are times), `.bpm`, `.perBar`,
  `.steady`, `.parts`, `.hits`, `.sure`. In a prompt, `{@music.beats.bpm}`. A run that reads them
  waits for them; with none it is refused: "@music has no beats yet: generate its beats, then run
  this again."
- A sound with no steady beat still lands Ready, and a link to its tempo is refused:
  "@music.beats.bpm has no value: @music has no steady beat."
- Any other kind of node: "Beats go on an Audio or a Video node."

## What a run will cost

Only when the person asks what it costs or gave a budget. `estimate({canvas, target?, by?})`:
free, nothing runs, no wait. `target` left out is every Draft
(and Failed or Cancelled) node on the canvas; `st_…` a stage; `g_…` a group; `n_…` a node (a Ready
one is priced as a new take); `n_…+` it and everything after it. `by` splits the rows: `tool`
(default), `stage`, `group` or `node`; at most 20 rows, then `more`.

```text
estimate({canvas: "s_k3f9qm2t", target: ["n_8t3kq7w2+"]})
→ {credits: <total>, nodes: 9, by: [{tool: "generate_video", credits: <n>, nodes: 4}, …],
   byUse: [{tool: "generate_speech", nodes: 1, rate: "<credits per 100 characters>"}, {tool: "agent", nodes: 1, rate: "by tokens"}]}
```

`credits` is priced from each node's own request. `byUse` is what the request doesn't settle, each
with its rate in words, so say "about 412, plus" those:

- a speech node with any line linked from another node (the whole node);
- transcribe, background removal, and an Audio node's captions, beats or lip sync: by the input's length (lip sync by the seconds it takes);
- a video or avatar with no `duration_seconds` of its own;
- renders (timelines, motion graphics), agent work and research.

A person who asks the price before anything is placed: `plan` instead of `target`, each line one
node as the text view writes it (no `id`), `times` how many of it. It's priced against this
canvas as new takes, nothing placed; a link (`{@scene_1}`) is to a node on the canvas or another
plan line, and what it leaves open (a linked text's length) is in `byUse`. Rows by node name a
line by its `name`, else its place (`line 2`).

```text
estimate({canvas: "s_k3f9qm2t", plan: [
  {line: '<image name="scene_1" tool="generate_image" model="gemini-nano-banana-3" prompt="…" aspect_ratio="9:16" />', times: 5},
  {line: '<video tool="generate_video" model="gemini-omni-1.2-flash" prompt="…" start_image={@scene_1} duration_seconds={5} />'}]})
→ {credits: <total>, nodes: 6, by: [{tool: "generate_image", nodes: 5, credits: <n>}, {tool: "generate_video", nodes: 1, credits: <n>}]}
```

- Ask once the plan is placed (or with `plan` before), and only when the person asks or gave a
  budget. Again only when the plan changes. Not before every run.
- It's a guess: say "about". The run's answers carry no credits; the person sees what was spent
  in the app.
- A big action still refuses once with its credits (`NEEDS_CONFIRM`), and a run with any `byUse`
  node needs credits left even when nothing in it is priced.
- A budget the person gave is yours to keep: `estimate` before each costly step, and stop and ask
  before a run that would pass it.

## Finding and looking

- `node_find` filters by `group`, `kind`, `tool` (`tool: "agent"` finds agent nodes), `state`,
  `flag`, `name` (a part: `scene_`), `maker` (`you`, `agent`, `claude-code`, `person`), `uses`,
  `usedBy` (those two take a node's id). It answers text-view lines, each with the node's id. It doesn't search content.
- `node_look` shows you any moment of a node, to you only, up to 8 on one sheet, each in its own
  shape with its time under it (`frames` lists them). It is the one way to look: **never place a
  node just to see something** (no `extract_frame`, no copy of a render), and **never render only
  to look**. The canvas is the person's, and a node you placed to look at is clutter in their work.
  - **A timeline or a motion graphic** is drawn as it is now, your unsaved edits too, never
    rendered (someone else's unsaved changes are left out and said). Pick its moments one way:
    `atMs: [0, 4200]`, `count: 4` (evenly, 4 when you give none), `scene` (a name, id or number:
    its start, middle and last frame), `around` (a clip's or item's id: its entrance, middle and
    exit) or `changed: true` (what your own last edit
    touched). A graphic takes `atMs` or `count`. Beside the sheet, `notes` names a moment that
    looks black or blank and text that's hard to read on what's behind it. A drawn look costs a
    little, so look where `doc_check` points or at what you changed, not at every frame. Ask for
    3 or 4 moments when you need to read small text; one moment for detail.
  - **A video** gives 4 frames evenly by default, or `count`, or `atMs` (not both), at any size
    and length (`LIMIT`: its frames took too long to find; ask for one moment at a time). **An
    image**: its still. Both are free.
  - **An Image Editor node**: its picture as it is now (`looks`: see `image-editor`).
  - **A render** (`render: "rd_…"`, from `node_read`) is looked at where it is stored.

  Look when a question needs pixels (a crop, text legibility, what a clip shows at a cut). A node
  still being made answers `NOT_READY` naming its run: `run_wait` it, then look. To show the
  person a node, use `node_show`, not this. Nothing is saved and there is no link: write down
  what you saw where the work needs it, because later you keep only a line naming the node and
  the times (`Looked at @clip v2 at 0 s, 4.2 s`); to see it again, ask again with those `atMs`.

```text
node_look({canvas, node: "n_eeeeeeee", around: "item_title"})          → frames, notes + the sheet
node_look({canvas, node: "n_eeeeeeee", render: "rd_…", atMs: [500, 6000, 12000]})
```

## Bulk changes: canvas_script

One call for a whole plan (stages, groups, drafts and their links) or for many similar nodes.

| You have | Use |
|---|---|
| Three or more changes you already know, and nobody has to answer between them | One `canvas_script` |
| One or two changes, or a change to something a person is working on | `canvas_edit` |
| A step the person must OK first | Stop there; a second script after their answer |
| A Library item, a text's content, frames, a search | Their own tools: a script can't (`library_use`, `node_write`) |

On a new canvas: one script for the stages and groups, the texts and Library items into them, then
one script for everything that links them. Log what you'll need next (`log(node.name, node.id)` comes back as `log`), not another
`node_find`.

A script is a short JavaScript. It runs once over the latest canvas (no network, no files, up to
10 s) and every change it makes lands as **one change**. It never calls a provider: name what should run
with `run(...)` at the end, or pass `run: true` to run the Drafts it placed or touched and the
nodes that have run whose recipe it changed. A node that has run changes its recipe only in a
script that runs it, as in `canvas_edit`.

The script, sent as `canvas_script({canvas: "s_k3f9qm2t", source: "…"})`:

```js
const hero = canvas.node("n_h7c2x9ed");     // @hero, by id
for (let i = 1; i <= 10; i++) {
  canvas.add("image", { group: "Visuals", name: "scene_" + i, recipe: {
    tool: "generate_image", model: "gemini-3.1-flash-image", prompt: "Scene " + i,
    settings: { aspect_ratio: "9:16", reference_images: [hero] } } });
}
run(canvas.find({ name: "scene_" }));
```

```text
→ {applied: ["added @scene_1 (Draft) in Visuals", …, "added @scene_10 (Draft) in Visuals"],
   run: {run: "rn_q7m2c9xe", state: "running", nodes: [{node: "@scene_1", id: "n_k3f9qm2t", state: "pending"}, …]}}
```

- A node in a script is named by its id (a name is refused, as in a tool argument); `canvas.find` takes names.
- Stages and groups: `canvas.addStage("Assets")`, `stage.addGroup("Visuals")` (or
  `canvas.addGroup("Visuals", { stage })`, `stage` required). A script never makes a group on the
  fly: `canvas.add(kind, { group })` needs a group that is there; with `{ stage }` instead, or
  neither, the node goes in that stage's (or the first stage's) Unsorted. Details: `references/scripts.md`.
- Plain statements, no function around them. `canvas`, `run`, `log` (or `console.log`; what it prints comes back
  as `log`) and `params` (what you passed as `params`, `{}` when nothing) are there; `fetch`,
  timers and `await` aren't.
- A refusal names the line and the call: `[INVALID] Line 3: canvas.add: There's already a node
  called @scene_1: pick another name.` Nothing is changed; fix the script and send it again.
- Up to 200 changes per script (`LIMIT`): split bigger work into parts, one group at a time.
- `applied` lists the changes, folded past 20 ("+31 more in Visuals"). Deletes and runs ask
  first as canvas_edit's do (`NEEDS_CONFIRM`: ask, then call canvas_script again with
  `confirm: true`).

**A script a flavor or skill ships** (`skill_get` lists them in `scripts`, each with a header
and its code): run it as is by name, `canvas_script({canvas, script: "talking-head-edit/scripts/setup.canvas.js", params: {topic: "Tides"}})`.
Its params are checked against its comment (an unknown one, a wrong type or a missing required
one is refused, naming what it takes) and its defaults filled; a `.timeline.js` runs with
`doc_script`. Or write your own from it: it's a starting point. Either way **line numbers count
from the first line of code**, never the comment.

The SDK, links, reading content, params and every refusal: `references/scripts.md`.

## Working with others

- People, our canvas agent and other agents change the same canvas. Read first: a write stands
  on what the server last showed you (`canvas_view`, `canvas_changes`, a `CHANGED` answer), so
  leave `rev` out. Never read the canvas: `[STALE] Read the canvas first.`
- A write that lands does not change what you have read, and its answer has no `rev`: only
  `canvas_view` and `canvas_changes` answer one. To see what others changed, call
  `canvas_changes` or `canvas_view`. A view that shows part of the canvas
  (one group or node, groups collapsed, or cut for length) counts as reading the rest only when
  you haven't read the canvas yet, or what you read is too old to check from
  (`[STALE] Read the canvas again…`).
- A write is refused when someone else changed the same thing since you read (the same field,
  the node you delete, a node your text names that was renamed or added since). Nothing of it
  lands. The refusal says who, what and the value now:
  `[CHANGED] Sumeet changed @scene_1 · prompt just now.` with `conflicts`, `headline`, `lines`
  and `patch`. Read it, decide (keep theirs, or write again on top of theirs), and write again:
  you have now seen everything up to its `rev`. After 3 refusals on the same field, stop and
  tell the person.
- Answers may carry `others`: "4 changes by others since rev 44: canvas_changes for the list",
  once for those changes (again only when more come).
  Call `canvas_changes({canvas})` (add `patch: true` for the changes as JSON Patch) and read
  those nodes again before you build on them. `canvas_changes` never shows less than everything
  since what you were last shown, whatever `since` you pass.
- In a message to the person, tag a node as `[@name](ds://node/n_k3f9qm2t)`, with its name as it is
  now; a later rename doesn't change old messages.
- A node deleted since is named by its last name and id in answers: `@paint (deleted, n_5nh605s5)`.
- A `node_write` from a `baseVersion` older than a version someone else made since is
  `CHANGED` too (`Sumeet changed @script · version just now.`): read the node again, then write.
- Never quietly undo a person's change. If you must, say so in the edit's `message` and in your reply.

## Comments

People leave comments on a node; you read and close them with `comment_list`, `comment_read`,
`comment_reply` and `comment_resolve`. Handle them only when the person asks, or ask first. Read a
thread before changing anything, resolve it with a reply naming what changed and the version, and
reply with a question (leaving it open) when unsure. `references/comments.md`.

## Versions and going back

Every change has a message, shown in History. The canvas has no Undo or Redo of its
own: going back is a version. People bring an older version back with History's **Restore**,
which makes it current, and its recipe with it (the one a plain rerun then uses);
a change you made to a node's content has **Undo** on your step in the chat, which brings the
version before back as a new version. You have no undo tool: to go back on a node's content use
`node_write(fromVersion)`; to reverse a structure change, make the opposite `canvas_edit`.
Versions are 1 to `v`: `node_read` with `version` reads one, its recipe and who made it (`by`).

## Node links for people

`https://deepshorts.ai/canvas/?id=s_k3f9qm2t&node=n_k3f9qm2t` (the node's id from the view; or `&group=Visuals`) opens the
canvas focused on that node, its sheet open; on a phone an Input node opens its own page. Give
people links instead of pasting content. Only members of the canvas's org can open them. Which
link to give when (the canvas at once, a node to approve, an edit's Live instead of a render,
a file or answers from the person, a form, a post): `references/links.md`.

To ask the person for a file or for answers on the canvas (a file you can't send yourself, a
choice while they're away), place an empty node or an Input node with a form and give its link:
`references/nodes.md`, "Files and answers from the person".

## Posting

A `posting` node (`<posting name="post_reel" tool="post" model="webhook" webhook="wh_…" body={{…}} />`)
is a post. Your run of it never sends: it checks the draft, and a person sends it in the app. Read the
`posting` skill before you write one: what a post takes, its webhook's body, and the link to give.

## Stages, groups and names

- **One stage per step of the work, named by what happens there (Input, Research, Analysis,
  Planning, Assets, Edit, Publish…); one group per kind of thing inside a step (by source, by asset
  type, by scene).** Add a stage (a short plain name) before you put anything in it; add a step in
  the middle only when the work needs it, never a new canvas.
- Add a stage or a group with `canvas_script` (`canvas.addStage(...)`, `canvas.addGroup(...)`): it
  needs no anchor. A `canvas_edit` anchored on the canvas's last lines is stale as soon as someone
  else adds a stage first (`references/edits.md`, Stages and groups).
- A new canvas is empty: add a stage before the first node. A group goes inside a stage; a node
  goes in an existing group, or in no group: then it's in its stage's **Unsorted** (the first
  stage's when no stage is named), at the top of the column with no frame. `node_write`,
  `library_use`, `agent_start` and the SDK never make a group for you: they name a group that is
  there, or leave it out for Unsorted. A flavor's Input node sits in the Input stage's Unsorted
  (older canvases have it in a group called Inputs).
- `needs="clip, topic"` on the Input node: required fields still empty, waiting for the person
  (Needs your input). It goes once they're filled in, by the person or by you (`node_write`).
- The `inputs_*` lines beside it with `form="@inputs"` hold the files of its form, each named
  `inputs_` and the person's name for the file (`inputs_product_demo`; `inputs_{field}` in older
  canvases, and when the name has no letters a node name can take): they belong to the Input
  node and go wherever it goes. Leave them alone (moving, deleting or renaming one on its
  own is refused); move or delete `@inputs` and they follow.
- Unsorted can't be renamed, moved or deleted (it goes by itself when its last node leaves), no
  group can be called Unsorted, and it counts toward no limit. Every stage has its own, so where a
  tool takes a group name it as `Unsorted in Research` (`group:Unsorted in Research` in a run), or
  give the stage's name; the bare name `Unsorted` is refused. To sort its nodes, move their lines
  into a group.
- To move a stage, or a group that holds nodes, use `canvas_script`:
  `canvas.stage("Assets").move({ to: 2 })`, `canvas.group("Visuals").move({ stage: "Assets", to: 1 })`.
  Moving blocks in `canvas_edit` is for small or empty ones (it needs every node line in full).
- Publishing has no special place: a posting node is an ordinary node. Put it in whatever group
  fits, for example one in a stage you name Publish.
- A canvas holds a limited number of stages and groups. When an add is refused for that, merge two
  first (move the nodes of one into another, delete the empty one), then add.
- Name nodes for what they are, lowercase with `_`: `script`, `voiceover`, `scene_3_image`,
  `music`. A variation kept beside the original gets its own name (`hero_warm`).
- Flags to act on: `input-changed` (rerun, or leave it if the change doesn't matter),
  `not-run` (an input failed), `removed-from-library` (pick another item).
