# Node content, files and uploads

Part of the `canvas` skill: `node_read`, `node_write`, `upload_media`, what a media node
carries, and asking the person for a file or answers on the canvas.

## node_read

```text
node_read({canvas: "s_k3f9qm2t", node: "n_8t3kq7w2", limit: 40})
→ {node: "@script", id: "n_8t3kq7w2", kind: "text", state: "ready", v: 3, content: "Scene 1. A student at a desk…",
   lines: {from: 1, to: 40, total: 61},
   by: "the canvas agent", at: "2026-11-07T10:02:00Z"}
```

- Text, JSON, caption and code nodes answer `content`, paged by lines (`offset` from 1,
  `limit` up to 2000, default 500). Lines come without numbers, so you can copy them into a
  `node_write` edit's `old`.
- Media nodes answer their file in `outputs`, under `image`, `video` or `audio` (`outputs.image.url`,
  `outputs.audio.durationMs`): `url`, `width`, `height`, `durationMs`, `bytes`, and `stills` (`{w540: url}` for an image). Time anything placed after a clip from its
  `durationMs`, not from the length you asked for. A video brought in (an upload, `fromUrl`, a
  form's file) has its `durationMs`, `width` and `height` too, as it's shown (a phone's portrait
  recording reads tall); one brought in before 2026-11-13, or a WebM, may have none.
- A Caption node answers its words as `content`, one a line: its id, start–end in seconds, the
  word, its speaker when there are several (`w_k3f9qm2t 2.86–2.98 How`); `from` and `to`
  (seconds) keep the words that play then, and the first page carries `text` and `language`
  (`captions`, "Reading the transcript").
- An Audio node with captions (`captions` on its recipe, or words written on it) answers both:
  its sound in `outputs.audio` and its words as `content`, the same lines, with
  `outputs.captions: {words: n}`. While its captions are being made it gives what has landed: the
  sound, no `content` yet, and `outputs.captions: {note: "No words yet."}`.
- `recipe` is the recipe in force (the current version's, a failed try's request, or a never-run
  node's plan); `reason` says why its last run failed. `schema` names a JSON node's named schema.
  Its flags, context and order links, Library item and form fields are on its line:
  `canvas_view({canvas, node, full: true})`.
- `v` is the newest; versions are 1 to `v`; `by` and `at` say who made the version read and when;
  `version: 2` reads an older one, with the recipe that made it. What changed between a rejected
  take and the kept one tells you what the person wanted.

## node_write

Exactly one source per call: `content`, `edits`, `fromUrl`, `fromUpload`, `fromVersion`,
`remove`, `captionsFrom`, `outputs` or `draft` (`references/node-write.md`).

| Case | Call |
|---|---|
| A new text node | `node_write({canvas, name: "script", kind: "text", group: "Script", content: "Hook: ₹1.38 crore for an EV?…", context: ["@n_g8a2r5hq"]})` |
| A small fix in a long script | `node_write({canvas, node: "n_8t3kq7w2", baseVersion: 3, edits: [{old: "Scene 4.", new: "Scene 4. (Cut the price line.)"}]})` |
| A small change in a JSON node | `node_write({canvas, node: "n_d3m8w2qa", baseVersion: 2, edits: [{old: '"duration": 30', new: '"duration": 45'}]})`, exact text copied from `node_read` |
| A JSON node that follows a schema | `node_write({canvas, name: "scene_3_segments", kind: "json", schema: "segments", content: "{…}"})`; checked before the version is made (below) |
| A file from the web | `node_write({canvas, name: "car_ref", group: "Visuals", fromUrl: "https://images.example.com/car.jpg"})` |
| Back to an old version | `node_write({canvas, node: "n_8t3kq7w2", baseVersion: 5, fromVersion: 3})` |
| A voice's words fixed | `node_write({canvas, node: "n_m5b2k8xc", baseVersion: 2, edits: [{old: "\"Kiya\"", new: "\"Kia\""}]})`: a new version, the same sound |
| A voice's captions taken off | `node_write({canvas, node: "n_m5b2k8xc", baseVersion: 2, remove: ["captions"]})`: the sound stays; new sounds come without words |

- `baseVersion` is required for an existing node: the `v` you read (0 when none is Ready). If
  someone else made a newer version since, the write is refused, `CHANGED` ("Sumeet changed
  @script · version just now."): read the node again, decide, and write on top of theirs. Your
  own newer version is written over, and the answer lists it in `replaced`.
- The answer's `flagged` lists nodes now "Input changed". Decide whether to rerun them.
- `context` names what you wrote this from (manual context links). Name only what you used, not
  everything you read.
- A changed text never rewrites what uses it: run those nodes again if they should follow.
- `BUSY`: the node's next version is being made right now. Wait for it, or cancel it.

## Files from the web: fromUrl

- http or https, an image, video or audio file (not a web page), up to 2 GB, answering within
  40 s. A link already ours is kept without a copy. It costs no credits.
- `[INVALID] fromUrl is a web page, not a file: use web_scrape, or give the image link.`
- `[INVALID] That link answered 403 at example.com: the site blocks copying.` (404: gone or private;
  5xx: the site is failing.) Download the file and send it with `upload_media`, or give another
  link; the same link will fail again.
- Bring in a file you found (an image search result, a link the person pasted) before you build
  on it; outside links move or expire.

## Files from the person's computer: upload_media (MCP only)

```text
upload_media({canvas: "s_k3f9qm2t", contentType: "video/mp4", sizeBytes: 48100000})
→ {uploadId: "up_t5w9k2md", url: "https://…s3…", headers: {"Content-Type": "video/mp4"}, expiresAt: "2026-11-07T10:17:00Z"}
```

1. Get the exact size in bytes (`stat`, `ls -l`: the link is signed with it, and another size is refused with 403) and the type: `image/png`, `image/jpeg`, `image/webp`,
   `video/mp4`, `video/quicktime`, `video/webm`, `audio/mpeg`, `audio/wav`, `audio/mp4`. Up to 2 GB.
2. PUT the bytes to `url` with exactly the `headers` given, before `expiresAt`:
   `curl -X PUT -H "Content-Type: video/mp4" --data-binary @take2.mp4 "<url>"`.
3. `node_write({canvas, name: "input_video", group: "Source", fromUpload: "up_t5w9k2md"})`.

`NOT_READY` on step 3 means the bytes haven't arrived yet: finish the PUT, then try again.

Sending the bytes needs a shell. Without one, ask the person for the file on the canvas (next
section).

## Files and answers from the person

When you need something from the person (a file you can't send yourself: no shell, one you made
in your own sandbox as on claude.ai or Claude Desktop, one on their phone; choices that later
nodes are built from; or whenever they ask to answer in a form), ask **through a node**: place
it, then call `node_ask` on it. Where your app shows cards (Claude), the person fills it in a
card right in the chat, files up to 2 GB; anywhere else `node_ask`'s answer gives you the node's
link to pass on (`references/links.md`), and they fill it on the canvas or their phone. The same
node is answered in either place, once.

- **One file of a kind you know** (a video, a picture, a sound): place an empty node of that kind
  where it belongs, with a clear name. It has no tool, so it's nothing to run. The file becomes
  the node's first version.

  ```text
  canvas_edit: old '<group name="Source" id="g_s7k2m4qp">'
               new '<group name="Source" id="g_s7k2m4qp">\n    <video name="your_video" />'
  → <video name="your_video" id="n_t5n7c3hb" state="draft" />
  node_ask({canvas, node: "n_t5n7c3hb", ask: "Drop the take you like best."})
  → {kind: "video", card: "shown", next: "The card is in the chat: …"}   (after: state="ready" v="1")
  ```

  On the canvas the person opens it, **Edit**, **Pick**, then drops the file. Several files of
  one kind for one place: give the group's link (`&group=Source`): a file dropped on a group on
  the board becomes a node in it.
- **Several answers, choices or files with answers**: write an Input node with your form,
  `"source": "agent"` and `"answered": false`, and `node_ask` it. Its fields are a flavor form's
  (`writing-skills`, `references/forms.md`); a file field's `x-ds` may set `maxBytes`, `ratio`
  ("9:16") and `maxSeconds`, which the card checks before the file leaves. Write each field the
  later nodes read (`@from_you.tone`), so the answers feed them as a flavor's inputs do. The
  canvas shows **Needs your input** until the person sends it with every required field
  answered; the card says who asks (your app's name).

  ```text
  node_write({canvas, name: "from_you", kind: "json", schema: "form", group: "Source", content: '{"title": "For your reel", "schema": {"type": "object", "required": ["take", "tone"], "properties": {"take": {"type": "string", "title": "Your take", "x-ds": {"media": "video", "ratio": "9:16", "maxSeconds": 60}}, "tone": {"type": "string", "title": "Tone", "oneOf": [{"const": "calm", "title": "Calm"}, {"const": "bold", "title": "Bold"}]}}}, "values": {}, "source": "agent", "answered": false}'})
  → <input name="from_you" id="n_r4d8w2kq" fields="take, tone" needs="take, tone" state="ready" v="1" />
  node_ask({canvas, node: "n_r4d8w2kq"})
  ```

  A flavor's form left open (`canvas_create` without every value) is asked the same way:
  `node_ask` on `@inputs`.
- **Changing what they gave.** `node_ask` on a node filled before opens the card with what it
  holds (`filled: true`): a form's answers and files to change (a field a flavor fixed is shown,
  not changed), or a node's file to replace. Sending makes the node's next version; the card
  tells you which fields changed. Our in-app agent's asks are answered in its own chat, not here.
- **Waiting.** Don't hold a call for it. After `node_ask`, end your turn: the card tells you the
  answers when they're sent (or the person says so); then read the node (`node_read`) and go on.
  Use `run_wait` on an Input node only while they're filling it in right now, or when you run
  with nobody to answer you (it holds up to 40 s a call). An empty node has no run to wait on.
- **Showing results.** To let the person look at a few nodes, or pick one of several takes, call
  `node_show` with them (up to 8; `pick: true` to pick). Their pick comes back to you; nothing is
  written to the canvas, so you act on it.

**In our in-app agent's chat**, a person can also attach the file to a message: place it by its
tag, as below. A chat file is already uploaded, so it needs no `upload_media`.

**A file attached to a chat message** (our in-app agent's chat) is tagged in the message as
`[@IMG.png](ds://file/up_k3f9qm2t?type=image)`. Place it with that link as it is:
`node_write({name: "photo", fromUrl: "ds://file/up_k3f9qm2t?type=image"})` (any message on the
canvas, for as long as the chat keeps it). A tag `ds://file/file_…` names a file that never
reached DeepShorts: ask the person to attach it again.

## JSON nodes that follow a schema

A **named schema** is a built-in JSON Schema with its own editor and card on the board: `form`
(an Input node's form), `segments` (zoom boxes on an image) and `storyboard` (a video's plan,
scene by scene: what's on screen for which words or how long; write it with
`node_write({…, kind: "json", schema: "storyboard", content})`, with `draft: true` while you
build it in steps, and tag the assets each scene uses in its `show`, `@emi_chart`: they show
they're used by it (`node_read`'s `usedBy`, `node_find` with `uses`), and one not made yet is
saved with a note). A page tags one
(`[@Segments](ds://schema/segments)`); `skill_get({skill: "schema://segments"})` reads it. Give
the schema when you make the node (`schema` on node_write, `schema="segments"` on a new `<json>`
line, `canvas.add("json", {schema})`); a recipe's output never has one. Change or take it off
on the node's line: a new schema only when the saved value fits it.

- **The schema comes with the node**: in our chat, the first `node_read` or `node_write` of
  such a node carries it as `shape` (fields, their descriptions with the rules, one example),
  and after that `shape` says it's already loaded. Over MCP, `node_read`'s `shape` is one line
  pointing to it: read it with `skill_get({skill: "schema://segments"})` before you write the
  node.
- **A write saves, checked**: `content` or `edits` make the next version only when the value
  fits. Otherwise it's refused with every problem in plain words (`boxes[1].x: required`) and
  the part of the schema at each path, and nothing changes: fix those and write again.
- **A draft is only when you ask** (`draft: true`): it's shared with the person editing the node
  and needn't fit; the answer lists what doesn't yet (`draft.problems`). `node_read` shows an
  open draft (`draft.content`, `draft.rev`) beside the saved version; edits apply to the open
  draft. Other nodes and links read the saved version only. `draft: "save"` saves the open
  draft as it is, with nothing else sent (refused with its problems when it doesn't fit; the
  draft stays). `draft: "discard"` drops a draft.
- **Pass `draftRev`** (the `draft.rev` or `draftRev` you read) when you write a node someone may
  be editing: a newer draft refuses your write (`STALE`) instead of being written over. A write
  without it on a node whose open draft someone else wrote is refused too ("@boxes has unsaved
  changes by Sumeet…"): `node_read` it, then write with its `draftRev`, or discard the draft. The
  same goes for `draft: true`, `"save"` and `"discard"` over their draft: say its `draftRev`.
  An Input node (`form`) has no draft: write it whole.

```text
node_write({canvas, name: "scene_3_segments", kind: "json", schema: "segments", content: "{…}"})  → v1, checked
node_write({canvas, node: "n_d3m8w2qa", baseVersion: 2, draftRev: 4, edits: [{old: "\"x\": 12", new: "\"x\": 14"}]})  → v3
node_write({canvas, node: "n_d3m8w2qa", baseVersion: 3, draft: true, content: "{…}"})  → the draft, not saved
node_write({canvas, node: "n_d3m8w2qa", baseVersion: 3, draftRev: 6, draft: "save"})  → v4, the draft as it is, checked
node_write({canvas, node: "n_d3m8w2qa", baseVersion: 3, draft: "discard"})  → the draft dropped
```

Read the node first when the person may have edited it on the board, change only what was
asked, and never rewrite it from memory. A shape no schema covers is plain JSON (no `schema`);
the skills that use one describe it (`editor` for cuts).
