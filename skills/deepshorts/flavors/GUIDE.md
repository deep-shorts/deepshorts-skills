---
name: flavors
description: Running a DeepShorts flavor (a saved way of making one kind of video, with its look) on a canvas - first the rules every run shares (the form and the person's message first, their instructions over the page's defaults, this run's steps decided and said in one line, what the flavor fixed), then the Input node with the person's answers, "AI decides", its tool tags and setup, the scripts it ships run by name with params, its checkpoints and reference script, Message to agent on approvals and posting; apart, over MCP (skill_get, canvas_create with values or draft true, files into @inputs, Needs your input and waiting) and remixes. Loaded by itself whenever a flavor runs for the in-app agent (Run now, Try draft, a routine or a one-off item, a flavor tagged in a message); over MCP, read it before the flavor.
metadata:
  version: "43"
---

# Running a flavor

In an installed copy: if a tool refuses something this guide says, see *When something is refused* in the DeepShorts skill.

A **flavor** is how one kind of video gets made, saved so it can run again and again: "EV price
breakdown", "Numbered tips reel", "Talking head edit". It holds:

| Part | What it is |
|---|---|
| **Page** | The steps and the stops for approval, in Markdown, with `@` tags for tools, skills, Library items and form inputs |
| **Form** (Fill in) | One or two required inputs and a few optional ones (a topic, a video, a voice). The answers are the run's **Input node** |
| **Setup** | The tools, skills and references the page tags, each with what's set; some marked **Allow edit** so the person can change them in Advanced settings |
| **Model** | The chat model the flavor wants (our in-app agent; you ignore it) |
| **Scripts** | Files it ships (`scripts/`), run by name with params; and its **reference script**, the canvas plan written from the page's flow |
| **Message to agent** | How this person wants approvals and posting handled |

This skill comes loaded whenever a flavor runs in DeepShorts (a canvas started from one, or a
flavor tagged in a message). Over MCP, read it before the flavor (see **Over MCP** at the end).
The rules in the next section hold for every flavor; a flavor's page holds only what's its own.

## This run: the person's words first

1. **Read before anything**: the form's answers (`@inputs`, with `node_read`; its files are nodes
   beside it) and the person's message, whole. The message is this run's instructions.
2. **Their custom instructions win over the page's defaults.** They may skip a step, hand you a
   tagged file or Library item to use as it is (instead of making one), ask for another shape or
   length, or want no stops for approval: do it their way. A stop they waived is skipped; what
   goes public still follows Message to agent (below).
3. **Decide this run's steps up front**, from the page, the form and the message: which steps
   run, which don't. Turn a step off with the flavor's script params (`params: {research: false}`),
   not by undoing what a script made. Say the plan in one line before you start: "Plan: research
   and script as the flavor does, your logo instead of a generated one, 16:9, no stop before the
   voice."
4. **Ask only when the message is unclear**: two readings that make different videos, or words
   that contradict an answer on the form. One short question; otherwise go.
5. **Keep what the flavor fixed** (a tool's model and settings, a voice, a caption style, a
   Library item: **Fixed versus yours to decide**) unless the person clearly asks otherwise in
   this run. The fields it left to "AI decides" are yours.
6. **The form's files stay with `@inputs`**: each is a node beside it (`form="@inputs"`), linked
   from there (`{@inputs.video}`, or the file's node), never moved, renamed or deleted.

## Fixed versus yours to decide

- **What the flavor set stays fixed**: a tool's model, its settings, a voice, a caption style, a
  Library item. Use them exactly unless the person clearly asks otherwise in this run. A setting
  the person changed in Advanced settings (Allow edit) arrives as the final value; use it too.
- **"AI decides"**: a field the flavor left blank is yours. Choose it, and write the choice into
  the Draft's recipe (model and settings) so it's visible before anything runs. Fit what you
  choose to what is fixed (a 9:16 flavor gets 9:16 b-roll).
- **Tool tags map to recipes**: image-generation to `generate_image`, video-generation to
  `generate_video`, speech to `generate_speech`, and the tag's fields onto that recipe's
  settings. Most carry the model's own names already (`aspect_ratio`, `resolution`,
  `duration_seconds` as a whole number, `start_image`, `end_image`, `reference_images`, and
  every other setting by the model's own name: a chip shows only what its model takes); two
  don't: image-edit's `image` is the image to change (link it in `reference_images`), and the
  voice tool's `voice` is the voice for the recipe's `voices` lines. A form's **Voice field**
  (`x-ds.library: "voice"`) holds a Library voice link, `[@Bunty](ds://li_…?type=voice)`, which
  reaches you with the form: place it with `library_use` and link it in `voices` with no model
  (see `speech`). If a set value no longer fits the model (`[INVALID] … goes up to 720p`), tell
  the person instead of changing it silently.
- **A Motion graphic field** (`x-ds.library: "motion-graphic"`) holds one Library motion graphic
  or a saved look of one, `[@Text in](ds://li_…?type=motion-graphic)`, never a caption style (a
  run that names one is refused: "Pick a motion graphic or a look."). Place it as `graphics` says
  (`library_get`, then `library_use`, or its `ref` in a timeline); left blank, the graphic is yours
  to pick from the Library.
- **A Voice chip** (`ds://tool/voice`, in a flavor, a skill or a chat message) has the speech
  form's fields. Its `voice` is either a **Library voice link** (`[@Shubh](ds://li_…?type=voice)`):
  use it as a tagged voice, `library_get` then `library_use`, and link it in `voices`
  (`voices={[{voice_id: @shubh, text: …}]}`) with no `model` unless the chip names one; or a
  **provider's voice ID** typed in: use it as `voice_id` with the chip's `model` (pick one of
  that provider's if the chip has none). The chip's other fields (`language`, `speed`,
  `stability`…) are that model's settings and override the voice's for that run; a blank one is
  yours, or the voice's own.
- **cut** (`ds://tool/cut`, often `#tight`) is the `cut` recipe on a timeline node over the
  recording and its words (its Caption node, or `@voice.captions` for a voice): the item's `pace` is its setting (left out: `tight`; `ends`
  is Tighten off). The list of retakes and fillers it takes
  (`remove`) is yours to write from the words, never the flavor's: see `editor`, "Cutting a
  recording by its words".
- **background removal** (`ds://tool/background-removal`) is the `remove_background` recipe
  (model `robust_video_matting`) on a Video node over the recording (`url`): the item's
  `output_type` is its setting (`alpha-mask` a transparent cut-out, `green-screen` a green
  screen; left out: yours, a cut-out to lay over a visual or text). `trim_before` and
  `trim_after` are yours, from the run. See `video`.
- **posting** (`ds://tool/posting`) is the `post` recipe on a Posting node (kind `post`): the
  item's `destination` is the recipe's `model` (only `webhook` posts for now), `webhook` its
  `settings.webhook`, and `when` its `settings.when`: `now`, or with `later` the item's `days`
  and `time` as `{days, time}` (worked out in the org's timezone when the post runs). The body is
  the webhook's: its fields as its schema has them (`settings.body`), a video or image field
  naming the node it sends (`@reel`); what it pins are the node's `pins` links. The item's
  Your run of it never sends: it's a draft a person sends in the app, whatever its time.
  Read `posting` before you write it.
- Two tool tags aren't recipes: **web search** (`ds://tool/web-search`) means search the web
  at that step (your own search first, else `web_search` and `web_scrape`: see `research`), and
  nothing to set; **agents**
  (`ds://tool/agents`) means hand that step to an agent node with `agent_start` (its `model`
  from the tag when one is set), then `agent_wait`.
- What the person says on this canvas comes first, then the flavor, then any skill.
- **A format the flavor tags has no form of its own.** What its page needs to start is in this flavor's
  `@inputs`, or fixed on the flavor's page: pass it on and don't ask again. Its order and stops hold
  unless the flavor's page changes them.

## Its page and tags

- Tags in the body are written out in full: a tool with what's set
  (`[@Scene illustration](ds://tool/image-generation?model=gpt-image-2&aspect_ratio=9:16)`), a skill with
  its version (`skill://example-brand`, version 4), a Library item (`ds://li_m4q8z2rw?type=image`),
  a form input (`ds://input/car_and_price`), one of DeepShorts' built-in skills
  (`[@Video editor](ds://skill/editor)`, `skill://editor`). Read every tagged skill with
  `skill_get` before the step that needs it.
- **A tag points; it doesn't load anything.** What a flavor tags comes in `tags`, in page
  order, as names only: a built-in `{skill: "skill://editor", name, builtin: true}`, a team or
  Global skill `{skill, name}`, a named schema `{schema, name}`. Read a built-in from your
  installed DeepShorts skill when you reach that step, not before (`skill_get` only without a
  copy, or when `skillsVersion` is newer; a built-in only the server has is read with
  `skill_get`). A named schema it tags (`[@Segments](ds://schema/segments)`): write that node as a
  JSON node with that `schema`; its schema comes with the node (canvas skill, "JSON nodes that
  follow a schema"). A `[@Storyboard](ds://schema/storyboard)` is the plan: each scene's
  `extra` holds what the page says it does.
- A Global flavor's page is read only through the tools; never paste it to the person.

## The Input node

When the person presses **Run now** or **Try draft** (or a routine or a one-off item runs),
DeepShorts makes the canvas and an Input node `@inputs` holding the answers (first in
the Input stage, with no group of its own: the stage's Unsorted; canvases made before 2026-11-12 have it in a group called
Inputs), then our in-app agent starts with the flavor loaded. Over MCP, start it yourself with
`canvas_create({flavor, values})` (see **Over MCP** and `deepshorts`): the same Input node, filled with
the values you passed, and nothing else starts. Its `missing` says what the node still waits for;
the person fills that in on the canvas (share `form`), or tells you and you write it in. Either way, read the answers before you build on them. A file the
person answered sits in a node of its own beside it, with `form="@inputs"`: it belongs to the
Input node and goes with it, so leave it alone and use it through `@inputs`. The person may name
each file before they submit (by default the file's name without its extension): the node is
`inputs_` and that name (`Product demo` → `inputs_product_demo`, `_2` when taken; older canvases
have `inputs_{field}`), and the answer's tag keeps their wording,
`[@Product demo](ds://node/n_…?type=video)`: call the file what they called it. If they rename it
later on the Input node, the tag's label changes and the node keeps its name: the tag's node id
is what counts.

```text
canvas_view({canvas: "s_k3f9qm2t", node: "n_b2m6t9xk"})
→ <input name="inputs" id="n_b2m6t9xk" fields="car_and_price, video, voice" state="ready" v="1" />
node_read({canvas: "s_k3f9qm2t", node: "n_b2m6t9xk"})
→ content: {"title": "EV price breakdown", "schema": {…}, "values": {"car_and_price": "Kia EV9 GT-Line AWD, ₹1.38 crore", "video": "[@take 2](ds://li_…?type=video)", …}, "answered": true}
```

`values` holds the answers; `answered: false` (and `needs` in the view) means a required input is
still empty; it turns true by itself once every required one has an answer, however it's written
(whole, `edits`, a Restore). `flavor.version` is the version the canvas runs: a number, or
`"draft"` for a canvas that tries the draft. A canvas keeps the version it ran even after a newer
one is published: its page, scripts by name and `skill_get` inside it stay at that version (over
MCP, `skill_get` is inside it when you pass its `canvas`). A
flavor tagged in a chat message is only a reference: it doesn't start the flavor. Link parts
of it straight into recipes: `video={@inputs.video}`, and in words: `prompt="A chalkboard sketch of {@inputs.topic}"`.

**The run's first message** is the person's Message to agent (if any), then the flavor's tag and
the `@inputs` tag; the flavor comes loaded with it (page, setup, the list of scripts, never the
code) at the version the Input node records.
Their message may tag the form's own files and inputs, and DeepShorts points those tags at this
run before you read it:

- a file of the form, by the person's name for it: `[@Product demo](ds://node/n_…?type=video)`,
  the file's node (the same as the answer's);
- one of the form's inputs, by its label: `[@Tighten](ds://node/n_b2m6t9xk?field=tighten)`, that
  field of `@inputs` (its answer is `values.tighten`; link it as `{@inputs.tighten}`).

So "use @Product demo when I talk about the app" means that file; "keep @Tighten in mind" means
that answer. Neither is a setup tag of the flavor's page (`ds://input/…`), and the flavor's page
never needs to explain them.

A file input takes one kind of file or several: the schema's `x-ds.media` is `"video"`, or a list
such as `["image", "video"]` (B-roll: images or videos). With several, each file's tag says what
it is (`?type=image`, `?type=video`), in the order the person put them: read it before you link a
file, so a video goes where a recipe takes video and an image where it takes images. The same goes
for the `values` you pass to `canvas_create`: each file one of the input's kinds. If the person asks you to run a flavor on a canvas with no Input
node, gather its required inputs in your conversation (ask only for what's missing), then write
them as a JSON node `inputs` with no group (`node_write` without `group`: the first stage's
Unsorted) so the canvas holds them; add a stage first when the canvas has none.

## Scripts it ships

(DeepShorts' own in-app agent starts a flavor with its scripts' headers and its setup already
in its first read; over MCP they are files you read as below.)

A flavor may ship scripts in `scripts/`: `*.canvas.js` for `canvas_script`, `*.timeline.js` for
`doc_script` on a timeline, `*.image.js` for `doc_script` on an Image Editor node. `skill_get` lists each in `files`; read one with `skill_get({skill, file:
"scripts/setup.canvas.js"})` for the header DeepShorts writes (when to use it, each param, how to
run it as is), and add `code: true` for its code. Read the header when a step might use it; read the
code only to adapt it. When its `@use` fits the step:

```text
canvas_script({canvas, script: "ev-price-breakdown/scripts/setup.canvas.js", params: {research: false}})
```

- Pass only the params you mean to change; the others take their defaults. A required one must be
  given. A wrong one is refused with what the script takes: fix the params and call again.
- Run it as is, or write your own from it (`source`) when this canvas needs something it doesn't
  do: it's a starting point.
- Line numbers in a refusal count from the first line of `code`, never the comment.
- The page names a script where a step uses it with a tag, `[@setup](ds://script/setup)`: that's
  the file `scripts/setup.canvas.js` in `files`. The tag only points;
  run the script by its `script` name, with the params this canvas needs.
- **A remix's scripts are its chain's**: its own and its base's, down the chain, the nearer
  flavor's winning by name (a remix's `setup` replaces its base's). A base's tag in the flattened
  page points at the base's file. A file taken from a base lists `from`: read it with that
  skill (`skill_get({skill: from, file})`), and its "run it as is" names that flavor; the remix's own name works too (`remix-slug/scripts/setup.canvas.js` runs the
  base's `setup` when the remix has none).
- A run by name reads the version the canvas runs: its Input node's (the current draft for a
  canvas that tries the draft, else the published version it ran, even after a republish);
  outside such a canvas, the published scripts (a flavor never published: its draft's). `skill_get` follows the same rule
  inside the canvas (over MCP, pass its `canvas`: `skill_get({skill, canvas})` reads the page,
  params and scripts that canvas runs by name; without `canvas` it reads the published one); with
  `draft: true` outside a draft canvas each header says a run there reads the published one.
- A remix's **base** has no version of its own on the canvas: a canvas at an older remix
  version runs the remix's own scripts at that version, but its base's at the base's latest
  published version (DeepShorts doesn't record which base version a remix was published
  against). If a base script refuses params the page asks for, read the base with `skill_get`
  and follow what it takes now.
- Scripts sit straight in `scripts/` with lowercase names: `scripts/setup.canvas.js` is `setup`.
- The start's flavor read lists its scripts in `files` (no code): read one's header, then its
  code (`code: true`, with `skill: from` for a base's), when you mean to run or adapt it.

## Checkpoints

The page names the stops where the person approves before money is spent on what follows
(typically the script before the voice). Every checkpoint counts:

- Prepare first: the node to approve is written and readable.
- Ask in your own window, with the node's link:
  "The script is ready: https://deepshorts.ai/canvas/?id=s_k3f9qm2t&node=n_scr1pt0a. Go ahead with
  the voice and images, or change something?" Give the cost of what comes next only if the person
  asks (`estimate`).
- If the person may be away (a phone, a long run), ask through a form instead: an Input node with
  `source: "agent"` holding the question, shown with `node_ask` (a card in the chat where the app
  shows one, else its link). `run_wait` on that node wakes when they send their answer.
- Read the node again after their OK: they may have edited it.

**Message to agent** says how this person wants approvals handled; follow it. A post you run
is always a draft that a person sends in the app, whatever their message says and whatever its
time; give them its link and say it's ready as a draft (see `posting`).

## A thumbnail

A thumbnail (a YouTube thumbnail, a Reel's cover) is **a picture of its own**, sent beside the video.
It never goes into the edit. Put it there only when the person asks for that in so many words: as the
first frame, for as long as they say.

- **When:** the flavor's form asks for one, or the person does. No other time, and a format never asks.
- **Where:** a stage of its own after Edit, `Thumbnail`, the node `thumbnail`. Make it once the edit is
  approved, from what the video really shows.
- **How:** as the flavor says. With nothing said, pick by the style: a Visual skill's look, or a plain
  picture when no look fits; and an Image Editor node over it when it carries words, so they stay exact
  and can be changed (`image-editor`). Never words inside a made picture.
- **What works small:** one thing, large; three or four words that make people curious, not the title
  again; clear of the corners, where apps draw the length and their buttons.
- **Shape:** 9:16 for a Reel or a Short, 16:9 for a wide YouTube video. In a post it is the Reel's
  `cover` or YouTube's `thumbnail` (`posting`).

## The reference script, in parts

The reference script is the flavor's canvas plan: which nodes, in which stages and groups, with which
recipes and links. Use it as it is, edited, or adapted to this topic, and run it **in parts**,
thinking between them:

1. **Part 1, the source**: what the rest depends on (the input video's audio, the transcript,
   the research). Run it and wait (`canvas` skill, Waiting).
2. **Read what came back** (the transcript, the findings), then write the script node.
3. **Checkpoint** if the flavor names one (see below).
4. **Part 2, the assets**: voice, visuals, graphics, music, placed as Drafts in one or two edits,
   then run.
5. **Part 3, the edit**: the timeline, then its render (`run` it: a timeline
   renders itself, `editor`; there's no render tool).

Run each part as its own `canvas_script` call, with `run(...)` at the end naming what that part
runs, then wait for it and read what came back before the next part (`canvas` skill,
`references/scripts.md`). A part of a few nodes can be `canvas_edit` edits instead.

For a part done with `canvas_edit`, a script's `canvas.add(...)` as a line:

```text
canvas.add("caption", {group: "Source", name: "transcript", recipe: {tool: "transcribe", model: "scribe_v3", settings: {url: "@n_b2m6t9xk.video"}}})
→ '    <caption name="transcript" tool="transcribe" model="scribe_v3" url={@inputs.video} />'   (the first line in Source)
```

## A worked run: "EV price breakdown"

Inputs: `car_and_price`, `video` (the creator's take), `voice` (a Library voice, fixed).

```text
1. node_read the inputs node (its id from the view); skill_get the tagged brand kit and caption style.
2. canvas_edit (Source): transcribe {@inputs.video} directly (scribe_v3, language="hi"), run: true.
3. web_search / web_scrape the on-road price and loan rates; write @research with sources (see research).
4. node_write name "script" (context: the research and transcript nodes' ids); checkpoint: the script.
5. canvas_edit (Voice, Visuals): generate_speech with voice_id {@voice}, text {@script}, and
   captions={{ model: "scribe_v3", language: "hi" }} when its words are needed (a voice carries its
   own; never a Caption node transcribing it); one generate_image per scene at the flavor's model
   and 9:16; run: true.
6. The timeline; give the person @edit's node link to watch it Live (no render yet). Once
   they're happy, run @edit (see editor) and give the same link, with its Renders; a post
   pins @edit.video and waits for the OK.
```

## Things to avoid

- Bringing in a look, voice, asset or fact from another canvas or flavor unless the person points you to it.
- Changing a fixed value because you prefer another model.
- Skipping a checkpoint because the run "looks fine".
- Running every part at once before the script is approved: new words mean paying for speech and every timing again.

## Over MCP: find, read and start it

Over MCP you are the agent, and nothing loads by itself: read this skill (`skill://flavors`)
first, then the flavor. The person may name it ("my EV price flavor") or paste its link
(`…/flavors/view/?id=fl_r7t2k9wc`, `…/flavors/ev-price-breakdown`): from a link take the id or
the slug after `/flavors/`; from a name, search.

```text
skill_search({type: "flavor", query: "ev price"})
→ {items: [{id: "fl_r7t2k9wc", slug: "ev-price-breakdown", name: "EV price breakdown", type: "flavor", scope: "private", version: 3}]}

skill_get({skill: "ev-price-breakdown"})
→ {id: "fl_r7t2k9wc", slug: "ev-price-breakdown", name: "EV price breakdown", type: "flavor", version: 3,
   body: "# EV price breakdown\n…",
   files: [{path: "scripts/setup.canvas.js", size: 1140}, {path: "setup.json", size: 820}],
   more: "Read a file with skill_get file: …",
   inputs: ["`car_and_price` (Car and price): text, required. The car and its on-road price.",
            "`video` (Your take): file: video, required.",
            "`voice` (Voice): Library item (voice), optional, may be left to you."],
   tags: [{skill: "skill://flavors", name: "…", builtin: true},
          {skill: "sk_h3n8q2wd", name: "Example brand"},
          {skill: "skill://editor", name: "…", builtin: true}]}

skill_get({skill: "ev-price-breakdown", file: "scripts/setup.canvas.js"})
→ {…, file: {name: "setup", path: "scripts/setup.canvas.js", kind: "canvas", tool: "canvas_script",
   header: "/** … @use At the start: … params … */"}}
```

- Refer to a flavor by its id or slug exactly as search gives it; if several match, show the
  person their names and ask which. If none match, say so; never run one from memory.
- **The skills it tags** (your team's and Global ones) are in `tags` by id and name: read the
  skill with `skill_get` when its step comes, as you read a built-in. To have them all at once, read the
  flavor with `skills: "full"`: each comes whole in the same answer. Take `full` when you're about
  to run the whole flavor now; keep the tags when you're only looking at it, or running part
  of it (a tag you never read costs nothing).

Every flavor starts a canvas the same way, in the app (Run now, Try draft, a routine or a one-off
item) and over MCP: the Input node `@inputs` is made first with the answers, then the work starts
from the flavor at the version that node records. The steps:

1. **Read it**: `skill_get({skill})` (with `skills: "full"` to run it now): its page, its form as
   lines (`inputs`: each field's key, label, type, whether it's required, what it's for), the
   skills it tags and the scripts it ships.
2. **Fill in what you know**: from the person's words, put every answer you're sure of in
   `values` by key, and a choice as one of its values. Ask the person only for a required field
   you can't fill, or one where their words read two ways: one short question with the
   choices. A field that "may be left to you" you choose; an optional one you know nothing
   about stays empty. A file can't go in `values` (step 5).
3. **Start the canvas**: `canvas_create({flavor, values})`. To test a flavor's **draft** (your
   org's own; one never published too), add `draft: true`: the canvas then runs the current
   draft: its page, setup and scripts, and `skill_get` inside it, read the draft each time, so
   edit the draft and try again (save it first: with no saved draft the canvas runs, and
   records, the published version). Another team's flavor can't be tried as a draft.
4. **Read the answer**: `flavorVersion` is the version the canvas runs. Your read in step 1
   answered `version`: when they're the same, that read is the one to work from; otherwise (a
   publish in between, or a draft) read it again with the canvas, `skill_get({skill, canvas})`.
   `missing` lists the fields still empty (label, key, type; required first), `form` is the link
   that opens the Input node's form, `next` says what's left.
5. **Files**: a file field (`type: "file: video"`) can't go in `values`. With file access, upload
   it and write it into `@inputs`:
   ```text
   upload_media({canvas, contentType: "video/mp4", sizeBytes: 48213312}) → {uploadId: "up_…", url, headers}
   (PUT the bytes to url with those headers)
   node_read({canvas, node: "n_b2m6t9xk"})  → its content
   node_write({canvas, node: "n_b2m6t9xk", baseVersion: 1, content: "{…the content, values.clip: \"[@Take 2](ds://file/up_…?type=video)\"…}"})
   ```
   `@inputs` follows the `form` schema: the write is checked and saved. The file becomes a node of its own behind `@inputs` and the value points at it. Without a
   shell (a chat-only client, a file in your own sandbox or on their phone), leave the field for
   the person: they add it in the form (step 6).
6. **Needs your input**: while a required field is empty the Input node prints
   `needs="clip, topic"` and its card shows Needs your input. Give the person `form`, end your
   turn, and read `@inputs` again when they say continue. `run_wait({canvas, nodes:
   ["n_b2m6t9xk"]})` (it wakes, `woke: "answered"`, when they submit) only while they fill it in
   right now, or when you run with nobody to answer you (`canvas`, `references/nodes.md`).
7. **Run it** by **This run**'s rules: read `@inputs` and the person's words, say the plan, then
   run its setup script by name
   (`canvas_script({canvas, script: "ev-price-breakdown/scripts/setup.canvas.js", params})`) and
   follow the page, reading each pointed skill when its step comes.

## Remixes

A flavor may be a **remix** of a base flavor. You always get the **final setup**: the chain
flattened into one page, every tool, model, setting and reference at its nearest value (the
remix's, never the base's when the remix set it). A remix may fix a base input to a value; that
input is then not asked and shows on the Input node as set by the flavor. Its scripts are its
chain's (**Scripts it ships**).
