# Comments, in full

Part of the `canvas` skill. A comment is a person's note on a whole node, on one clip, scene or
moment of a timeline, on a line of its captions, on a layer or moment of a motion graphic, on a layer of an Image Editor's
picture, or drawn on any of these pictures: what to change, said where it belongs. People leave them on the board while they review; you read them, make the change and
close each one.

```text
comment_list({canvas, status?, node?, cursor?})   → {threads: [{id, node: {id, name, deleted}, status, first, by, replies, made_on, now, item?, moment?, drawing?}], cursor?}
comment_read({canvas, thread})                    → {id, status, node: {id, name, deleted, line, made_on, now}, item?, moment?, drawing?, messages: [{id, kind, text, by, at}], next}
comment_reply({canvas, thread, text})             → {id, thread, status}
comment_resolve({canvas, thread, reply?})         → {id, status: "resolved"}
```

## When to handle them

- **Only when the person asks.** A comment arriving is not a request. The changes note tells you
  there are new ones (`canvas_changes`: "3 new comments, 1 reply"); say so and ask:
  "There are 5 new comments: shall I handle them?" Then wait for the answer.
- When the person says "handle the comments" (or names one), go through the open ones, newest
  activity first.
- Listing and reading change nothing and are always fine.

## Handling one thread

1. `comment_read` it first, before you change anything. It gives the whole thread, oldest first,
   the node's line, and `made_on` beside `now`: the version the person was looking at and the
   version it is now. If `now` is newer, check what the node shows now: the comment may already
   be done, or the node may have moved on.
2. Look at and read what it points at as `next` says (`node_read` for a node; `node_look`, then
   `doc_print`, for a timeline's part or a picture's layer), then make the change with the tools that fit:
   `canvas_edit`, `node_write`, `run`, `doc_edit` for a timeline or a picture. After a change to one of those,
   make the same `node_look` again: it draws your edit without a render.
3. Close it: `comment_resolve` with a `reply` naming what changed and the version it made:
   `comment_resolve({canvas, thread, reply: "Done: @hero v4, logo smaller"})`. One call adds the
   reply and resolves. A timeline or a picture not rendered since has no new version: name its revision ("rev 43").
4. Not sure what they mean, the change failed, or it needs the person's choice: `comment_reply`
   with one clear question or the reason, and leave the thread open.
5. A change that needs a run (an image, a clip, a voice) isn't done until it is made. When the person hasn't said yes
   to the cost, write it in the recipe, say so in a `comment_reply`, and leave the thread open.
6. Never resolve a thread you didn't act on. A comment that is already fixed (another version
   did it) can be resolved with a reply that says so and names the version.

## What you see

- `status`: `open` by default; `resolved` or `all` to see the closed ones. People reopen a
  resolved thread when the fix isn't right: it is back on the open list with a `reopened` line,
  and often a new message saying why. Read it again and answer it the same way.
- A person's reply on a resolved thread reopens it. Yours doesn't change the status.
- `by` is who wrote it and what they used: "Sumeet", "Sumeet · DeepShorts agent", "Sumeet ·
  Claude Code". Your own replies and resolves are marked with you in the same way.
- A comment follows its node to the newest version; it is never left on an old one. A node that
  was deleted keeps its threads (`deleted: true`, no line): read and answer them, and say in the
  reply that the node is gone if that is the point.
- Text can name other nodes as `[@name](ds://node/n_…)` tags: node ids are in them.

## A comment on a clip or a scene

On a Timeline node a comment can sit on one part: `item: {kind: clip | scene, id, name, gone}`.

- `id` is the item's id in the timeline, as `doc_print` prints it and `doc_edit` takes it.
- `name` is the clip's name or the scene's place now, with its own name when it
  has one ("scene 3 · Landing"); the comment follows the part
  when it moves.
- `next` looks at just that part, then reads it. `node_look` with `scene="…"` draws a scene's
  start, middle and end; with `around="…"` a clip's entrance, middle and exit. A small clip comes
  with an `area` too: add it to the same look when the words are about a detail (text, an edge, a
  gap). A clip pressed on one frame has that frame first: the words are likely about what shows then.
  A sound has nothing to look at.
- Then `doc_print`, narrowed to it: `scene="…"` for a scene or a clip in one, `from`/`to`
  seconds for a clip on a lane outside the scenes (captions, music, an overlay).
- `gone: true`: the part is no longer in the timeline (deleted, merged, the cut made again);
  `name` is what it was called. Read the comment as one on the whole timeline; if what it asked
  for can't be done any more, say so in the reply.
- The comment lives beside the timeline, never in it: `doc_print` doesn't show it, and your edits
  never move or delete it.

## A comment drawn on an image

On an Image node a person can press a point or draw: `drawing: {what, size, marks}`, a pen stroke, a
box or an arrow each.

- Look first: `node_look({canvas, node, comment: "ct_…"})` is the picture with the drawing on it, on
  the version they drew on. The words say what to do, the drawing says to what: a circle or a box
  round a thing, a cross on each thing meant (and not on the ones to keep), an arrow to a place or a
  way to move, a rough sketch of something to add there. Marks are red unless they have a `color`:
  the words may tell them apart by it ("keep the green one").
- To change that place with an image model, give it the drawn picture, not a description of where:
  1. `node_write({canvas, name: "hero_marked", fromUrl: "ds://comment/ct_…"})` makes it a node.
  2. Change the image's recipe with that node as its only `reference_images`, on
     `gemini-nano-banana-3`, and a prompt that names the thing by its mark: "Remove the three arms
     crossed out in red. Remove every red mark completely and keep everything else exactly the same."
     Name the colours that were drawn.
  3. Look at the result: only that place changed, and no mark is left.
- A change to the whole picture ("warmer light") needs no marks: edit from the clean image.
- When `now` is newer than `made_on`, the drawing is on the older picture: check the comment still
  holds before you change anything.

## A comment drawn on a video

On a Video node the drawing is on one frame: `drawing` has `at` ("0:03.2") and `atMs` too.

- Look at `node_look({canvas, node, comment: "ct_…"})`, that frame with the drawing on it, then at the
  frames round it (`atMs`): the person stopped on one frame, but may mean what happens there.
- To make the video again, write the change in the video's prompt, naming the thing and the time
  ("in the last second the lander stays still"). Never give a video model the drawn frame: the marks
  can stay in the video.
- When the fault is in the picture it starts from (`start_image`), fix that image first, then make
  the video again. `fromUrl: "ds://comment/ct_…"` makes the drawn frame a node for the image model.

## A comment drawn on a timeline, a motion graphic or an Image Editor's picture

The same drawing, on something you edit yourself. On a timeline or a motion graphic it comes with the
`moment` it was drawn on, and moves with its scene. It often names what it is on as well (`item`, its `layer`,
`others`): the clip or layer under the marks, or one the person pressed first. Change that thing, where the marks say.
A place only pressed (one `point`) is about the thing it is on: `next` looks at that thing.

- Look first: `node_look({canvas, node, comment: "ct_…"})` draws that frame, or the picture, as it is
  now with the marks on it. `changed: true` in `drawing` means it was edited since: what they were
  round may have moved, so read the words with what is there now.
- `next` then looks at it without the marks and prints what it is made of. Find what the marks are
  round by its place (`drawing.marks` and `size` are in its own pixels) and time, then change it with
  `doc_edit`: move, resize, remove or add exactly there. An arrow often says where a thing should go.
- Then make the same `node_look` again: the marks stay where they were, so you see whether the change
  is where they asked for it.
- These drawings are never given to an image model, unless the change is to an image it plays: then
  look at that image's own node and change it there.

## A comment on a layer of a motion graphic

On a motion graphic node: `item: {kind: "layer", id, name, gone}`. On a timeline's clip that plays a
graphic: the clip's `item`, with `layer` naming the layer inside it.

- The layer's `id` is its name in the graphic's source (`Title`; `Bar#2` is one copy of a repeated
  one): find it there with `doc_print`, and change it with `doc_edit`.
- `next` is `node_look` at the frame the person was on, with the `area` the layer was in then: look
  at the frame, then close up. The layer may have moved since.
- On a clip, `doc_print` of the timeline names the graphic it plays. Change the clip for this video
  only, or the graphic itself when every place that plays it should change; when the words don't
  say which, ask with `comment_reply`.
- `gone: true`: the source no longer names it.

## A comment on a layer of a picture

On an Image Editor node: `item: {kind: "layer", id, name, gone}`: a layer, or a group with all it holds.

- `id` is the layer's id in the picture: what `doc_print` lists it by and `doc_edit` takes. `name` is
  what it is called now.
- `next` is one `node_look` with the whole picture, the layer alone, and a close crop of where the person
  saw it. It may have moved since: `visible` in `doc_print` says where it shows now.
- `doc_print` the whole picture before you edit: a print of one layer doesn't count as reading it.
- On a group the words are about all it holds. Change the layers inside that they are about.
- `gone: true`: the picture no longer has it. A later layer can take the same id: check that what it is
  still fits the words.

## A comment on a caption line

On a timeline's captions: the clip's `item`, with `line: {id, text}`: one segment of them.

- `line.id` is the segment's id, as `doc_print` lists it (`// segments of item_…`) and the caption ops
  take it. `line.text` is what it said when the comment was written.
- `next` is `node_look` at the frame the person was on, then `doc_print` round it. A fix to the words is the
  captions' own (the `captions` skill); how it looks is the segment's style or the track's.
- If no segment has that id now, the captions were cut again: find the line by its words.

## One comment on several things

`item.others` lists the rest: clips, scenes, layers or caption lines of the same node. The words are about all of
them, so change each one, and look at them together (`next` has one frame, or each one's) before
you resolve it. One that is `gone` is skipped; say so in the reply.

## A comment on a moment

A comment can sit on a time of a timeline's video, or of a motion graphic: `moment: {at: "0:12.6", ms, scene?, gone}`.

- `at` and `ms` are where it is **now**: it is pinned inside its scene and moves with it. The words
  are about what shows or sounds then.
- `next` is `node_look` with that `atMs`, so you see the frame the person saw, then `doc_print` for
  its scene (a graphic: its source). Look before you change anything.
- `gone: true`: its scene is no longer in the timeline; `at` is the time it was. Read the comment as
  one on the whole timeline.

## Refusals

- `[NOT_FOUND]` for a thread that isn't on this canvas: `comment_list` shows its threads.
- `[INVALID] text: write something.` or `a comment is 4000 characters at most.`: shorten or
  split it.
- Resolving a resolved thread changes nothing and adds no reply.
