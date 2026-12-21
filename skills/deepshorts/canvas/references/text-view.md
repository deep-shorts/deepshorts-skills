# The text view in full

Part of the `canvas` skill. The canvas as text: one line per node, changed with `canvas_edit`.
In this text, nodes and links go by name. Everywhere else you write (tool arguments, the
`canvas_script` SDK) a node goes by its id, the `id` on its line.

## Grammar

```text
view      := header stage* footer
header    := '<canvas id="s_…" title="…" rev="47">'
footer    := '</canvas>'
stage     := '<stage name="Assets" id="st_…">' NL loose* group* '</stage>'      stages in their order; an empty one is its two lines
loose     := '  <' tag attr* ' />'                                a node with no group (the stage's Unsorted), before its groups
group     := '  <group name="Visuals" id="g_…">' NL node* '  </group>'     groups in their order inside the stage; an empty one is its two lines
           | '  <group name="Visuals" id="g_…" nodes="48" collapsed />'   over the view's budget: read the group
node      := '    <' tag attr* ' />'                              one line each, one level deeper than its group
tag       := image | video | audio | text | json | caption | code | posting | input | timeline
attr      := name '=' value                                       `id` comes right after `name`
value     := '"' text '"'                                         text; \" and \n escaped
           | '{' literal '}'                                      number, true, false, a list, a link, a list of links
link      := '@' nodeName ( '.' part )*                           @hero · @inputs.video · @script.scenes[1].text · @edit.video
```

`input` is an Input node (a JSON with a form: a flavor's Fill in, or your own questions for the person).
`timeline` is a Video edit (a document node). It renders itself: its **outputs** (`video` always)
print right after its id, `outputs={{ teaser: { size: "720p", range: { scene: 1 } } }}`, only when
there's more than `video` as it is; `run` it (it renders `video`) and link the render as
`@edit.video`, its words as `@edit.video.captions` when the output says `captions: true`
(`editor`, "Rendering"). A motion graphic's
`<code>` line takes `outputs` the same way (a PNG `still` too), read as `@card.video` or
`@card.still` (`graphics`, "Looking and rendering"). There's no render tool: a recipe with
`tool="render"` is refused ("There's no render tool: a timeline or a graphic renders its own
outputs.").

## Attributes

| Attribute | Meaning | Writable |
|---|---|---|
| `name` | The node's identity; unique; 1 to 80 lowercase letters, digits and `_`, starting with a letter or digit | Yes (a rename) |
| `id` | The node's id (`n_` and 8 characters), made with the node; it never changes, even when the node is renamed. Edits match a line to its node by it; tool arguments name the node by it | No |
| `tool` | The recipe's tool | Yes (with a run, once the node has run) |
| `model` | The recipe's model (left out for one-engine tools) | Yes (with a run, once the node has run) |
| a setting | Each recipe setting by the model's own name, in the model's order | Yes (with a run, once the node has run) |
| `captions` | An Audio recipe's captions, after its settings: `captions={{ model: "scribe_v2", language: "hi" }}`. Every new sound brings its words, read as `@voiceover.captions`; taken off, a sound only (`node_write` `remove: ["captions"]`) | Yes (with a run, once the node has run) |
| `beats` | An Audio or a Video recipe's beats, after its `captions`: `beats={{ model: "beat-this" }}`. Every new sound brings its beats, read as `@music.beats` (the skill, "A sound's beats") | Yes (with a run, once the node has run) |
| `lipsync` | An Audio recipe's lip sync, after its `beats`: `lipsync={{ model: "rhubarb" }}`, optionally with `language`, `mode` (`words`/`phonetic`), `script` (words and `@` tags, like a prompt) and `shapes` (letters of `GHX`, in order); a node with no tool (an upload) may hold `lipsync` alone. Every new sound brings its mouth cues, read as `@voiceover.lipsync.cues`; taken off, a sound only (`node_write` `remove: ["lipsync"]`). Not on any other node ("Lip sync goes on an Audio node."); an old `tool="lipsync"` node is refused when run | Yes (with a run, once the node has run) |
| `outputs` | A timeline's or a motion graphic's outputs by name, each its render settings (format, size or scale, fps, range, values…; a graphic's `png` still and its frame `at`); `video` always there. Written whole (`node_write` `outputs`, or on the line) | Yes |
| `context` | Manual context links, dashed on the board: flag "Input changed", order a run, pass no data | Yes |
| `after` | Manual order links: order a run only | Yes |
| `library` | A Library node's item id | No |
| `form` | A file held by an Input node's form (`form="@inputs"`): it has no card of its own and goes with that node (moved or deleted with it); moving, deleting or renaming it on its own is refused | No |
| `preview` | The first ~120 characters of a text, JSON or caption node's content | No |
| `fields` | An Input node's form fields, by name | No |
| `state` | Read from the node's versions and jobs: draft (never run), pending (being made), ready, failed, cancelled. A failed or cancelled run leaves no version: the node keeps its last Ready one (`v`) and the reason is the node's (`reason`) | No |
| `pending` | On a pending node, right after `state`: `queued` (waiting for room: the org's other jobs or a busy provider), `waiting` (for a node it uses), `making` (being made; `making 40%` when its progress is known). `node_read` answers it too. Left out of a line you copy into `canvas_edit`, or kept: it is read only and never matched | No |
| `v` | The current version (the newest Ready one); absent when none is Ready | No |
| `flags` | input-changed, not-run, removed-from-library | No |
| `reason` | A failed node's reason, shortened | No |
| `chars` | The full length of a shortened value (`chars="prompt:1240, task:410"` when several) | No |

Writing a read-only attribute with another value is refused ("state is set by runs: use run").
Left out of a line, it stays as it was: a short line `<code name="card" id="n_…" />` moved into
another group moves the node, and a recipe edited without its `state` is that edit.

**The id.** Each node line shows it, and an edit matches a line to its node by it, so a renamed
line is still the same node wherever it moved. A line you add has no `id`: it gets one when it's
made, and one you invent is refused (`a new node's line has no id: leave id out, it gets one when
it's made.`). Changing or removing a node's id is refused too (`a node's id can't change: leave id
as it is.`), and so is the same id on two lines (`n_k3f9qm2t is on two lines: a node has one
line.`). A new line can't take the place of a node the same edit deletes (`a new line can't take
the place of @hero in the same edit: delete @hero in one canvas_edit, then add the new node in the
next.`).

Stage and group lines work the same way: `id` (`st_…`, `g_…`) sits right after `name`, read-only. An
id on the canvas is that stage or group (a changed name is a rename; where the line sits is where it
goes); a new line has no id (`a new stage's line has no id: leave id out, it gets one when it's
made.`, the same for a group); an id can't change (`a stage's id can't change: leave id as it
is.`); one id on two lines is refused (`st_… is on two lines: a stage has one line.`). A `<group>`
line outside any `<stage>` is refused (`a group goes inside a <stage>: add a stage first, or put it
in one of …`). Moving a block moves it: a stage's place is its order in the text, a group's stage is
the `<stage>` block it sits in (to move a stage, or a group that holds nodes, use `canvas_script`: `canvas.stage("Assets").move({ to: 2 })`, `canvas.group("Visuals").move({ stage: "Assets", to: 1 })`). An empty stage or group prints its open and close lines like any other (`<stage name="Publish" id="st_…">`, then `</stage>`): add into it by its open line, and take out both lines to delete it. A stage must have no groups and no nodes, and a group no nodes, to be deleted.

A node line straight inside a `<stage>` (one level in, before the stage's groups, no `<group>` line)
is one of the stage's **Unsorted** nodes. Add one there (anchor on the stage's open line), or move a
node's line there from a group (and back) like any move. The Unsorted group has no line of its own:
it's made when a node first lands in it and goes when its last node leaves; it can't be renamed,
moved or deleted, no group can be called Unsorted (`Unsorted is kept for the nodes with no group:
pick another name.`), and it counts toward no limit. A node line straight inside `<canvas>` is
refused (`<text> goes inside a <stage>: straight in (the stage's Unsorted), or in a <group> there.`).
Names: a stage's is 1 to 40 characters, unique in the canvas. A canvas holds a limited number of
stages and groups; when an add is refused for that, merge two first.

**Links.** A link names the node by its name (`{@script}`, `{@script.scenes[1]}`). It is stored by
id and printed back by name, so a rename keeps every link to that node, nested ones too (a voice's
`voice_id: @narrator` inside `voices`), and tags inside words (`prompt="Ink. {@script.scenes[1]}"`,
a voice line's `text: "Hi {@script}"`, an agent's `task`). A link text you copy back unchanged keeps
its node. If a name changed
since you read the view, an `old` with it no longer matches, and a `new` that names a node added or
renamed since you last read the canvas is refused too (`[CHANGED] Sumeet changed @scene_2 just now.`), so a link
can't land on another node that took the name: read the view again.

The recipe a line shows (`tool`, `model`, settings) is the **recipe in force**. For a node never
run it's the plan, and a change saves at once. For a node that has run it's the recipe its current
version was made with (after a failed, cancelled or not-run try, the request that try sent), and a
change goes only with a run (`run: true`): until the new version is Ready the line shows the old
recipe.

## Shortening and partial views

- A value over ~120 characters prints its first ~120, an ellipsis, and `chars`. An edit whose
  `old` touches it is refused with `NOT_READY`. Read it with `full: true` (best with `node` or
  `group`), then copy from that.
- `canvas_view({canvas, group: "Visuals"})` prints the header, that group's stage line, the group and the footer;
  `canvas_view({canvas, node: "n_p4w8d2nh"})` the header, the node's stage line, its group line (none for an Unsorted node) and the node. Edits
  copied from a partial view are matched against the whole canvas; names are unique, so a
  partial view is enough to edit.
- A whole-canvas view prints up to ~300 node lines; a group or node view is never collapsed.

## Every recipe as a line

| Recipe | Line |
|---|---|
| `generate_image` | `<image name="scene_1" tool="generate_image" model="gemini-3-pro-image" prompt="…" aspect_ratio="9:16" resolution="2K" reference_images={[@hero]} />` |
| `generate_video` | `<video name="scene_1_clip" tool="generate_video" model="veo-3.1-fast" prompt="…" start_image={@scene_1} aspect_ratio="9:16" duration_seconds={6} generate_audio={false} />` |
| `generate_avatar` | `<video name="presenter" tool="generate_avatar" model="kling-avatar-v2" start_image={@face} audio={@voiceover} mode="std" />` |
| `generate_speech` | `<audio name="voiceover" tool="generate_speech" model="eleven_v4" voices={[{voice_id: @narrator, text: @script}]} language="hi" captions={{ model: "scribe_v2", language: "hi" }} />` (`captions` when its words are needed) |
| `generate_music` | `<audio name="music" tool="generate_music" model="music_v2_5" prompt="…" length_ms={30000} />` |
| `generate_sound` | `<audio name="whoosh" tool="generate_sound" model="elevenlabs-sound-effects" prompt="…" length_ms={1200} />` |
| `transcribe` | `<caption name="talk_words" tool="transcribe" model="scribe_v2" url={@inputs.video} language="hi" />` (words with no Audio node of their own: a video, a form's recording) |
| `upscale_image` | `<image name="hero_large" tool="upscale_image" model="recraft-crisp-upscale" image={@hero} />` |
| `remove_background` | `<video name="speaker_cut" tool="remove_background" model="robust_video_matting" url={@inputs.video} output_type="alpha-mask" />` |
| `extract_frame` | `<image name="scene_3_frame" tool="extract_frame" video={@scene_3_clip} at_ms={1200} />` |
| `agent` | `<text name="analysis" tool="agent" agent="research" task="…" inputs={[@transcript]} />` |

Nodes with no recipe print their kind and name: a written script
`<text name="script" id="n_8t3kq7w2" state="ready" v="3" preview="…" chars="2210" />`, a Library node
`<audio name="music_1" id="n_f4j9s2wd" library="li_b2q9w4ze" state="ready" v="1" />`, an upload
`<video name="input_video" id="n_t5n7c3hb" state="ready" v="1" />`.

The literal for `voices` (a list of `{voice_id, text}`) follows the same brace rules: links bare
(`@narrator`), words in quotes (`text: "Namaste, doston."`).
