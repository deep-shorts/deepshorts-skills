# canvas_edit, worked through

Part of the `canvas` skill. In the text you edit, nodes and links go by name; the calls around it
(`canvas_view`'s `node`, `run`, `node_read`) take a node's id. Every example starts from this view (`rev` 47):

```text
<canvas id="s_k3f9qm2t" title="EV price breakdown" rev="47">
<stage name="Script" id="st_m4q8z2rw">
  <group name="Script" id="g_p2d6n9kx">
    <text name="script" id="n_8t3kq7w2" state="ready" v="3" preview="Scene 1. A student at a desk…" chars="2210" />
  </group>
</stage>
<stage name="Assets" id="st_h7c2x9ed">
  <group name="Visuals" id="g_c8w3t5ma">
    <image name="scene_1" id="n_k3f9qm2t" tool="generate_image" model="gemini-3-pro-image" prompt="A student at a desk, warm light" aspect_ratio="9:16" reference_images={[@hero]} state="ready" v="2" />
    <image name="scene_2" id="n_p4w8d2nh" tool="generate_image" model="gemini-3.1-flash-image" prompt="EMI table on a laptop screen" aspect_ratio="9:16" state="draft" />
    <image name="hero" id="n_h7c2x9ed" library="li_m4q8z2rw" state="ready" v="1" />
  </group>
</stage>
<stage name="Publish" id="st_q9v4b6ne">
</stage>
</canvas>
```

## The rules

- `old` appears exactly once in the full view (spaces included). Copy it; never type it from
  memory. A slice of a line is fine when it is unique.
- All edits in one call are matched against the same text, must not overlap, and apply together
  or not at all: one change, your `message`.
- Up to 50 edits a call. For many similar nodes, write a `canvas_script` instead
  (`references/scripts.md`).
- New recipe nodes are Drafts: a plan. Nothing is charged until they run.
- A node never run (`state="draft"`, no `v`) changes its recipe at once. A node that has run (it
  has a `v`) changes its recipe only with a run: `run: true` (below).

## Add several nodes at once

```text
canvas_edit({canvas: "s_k3f9qm2t", message: "Scenes 3 and 4", edits: [{
  old: '    <image name="hero" id="n_h7c2x9ed" library="li_m4q8z2rw" state="ready" v="1" />',
  new: '    <image name="hero" id="n_h7c2x9ed" library="li_m4q8z2rw" state="ready" v="1" />\n    <image name="scene_3" tool="generate_image" model="gemini-3-pro-image" prompt="A showroom floor, an EV under soft spotlights" aspect_ratio="9:16" reference_images={[@hero]} />\n    <image name="scene_4" tool="generate_image" model="gemini-3-pro-image" prompt="A family loading groceries into the EV at dusk" aspect_ratio="9:16" reference_images={[@hero]} />'}]})
→ {applied: ["added @scene_3 (Draft) in Visuals", "added @scene_4 (Draft) in Visuals"]}
```

Add `run: true` to run them in the same call; the answer then carries `run`.

## Change a setting, or a link

```text
edits: [{old: 'prompt="EMI table on a laptop screen" aspect_ratio="9:16" state="draft"',
         new: 'prompt="EMI table on a laptop screen" aspect_ratio="9:16" reference_images={[@scene_1]} state="draft"'}]
→ applied: ["@scene_2: reference_images [@scene_1]"]
```

That's a Draft, so it saves at once. A link change saves at once on any node and runs nothing.

A timeline's `outputs` (its render settings by name) change the same way, on its line, and save
at once: no version is made and nothing renders. `video` left out comes back as it is by default;
an output something uses can't be taken off ("@edit's teaser is used by @post: unlink it
first.").

## Change the recipe of a node that has run

`@scene_1` has run (`v="2"`): its recipe changes only together with a run. With `run: true` the
change travels with that run; the canvas's recipe isn't rewritten, and v3 records the recipe that
made it. Until v3 is Ready the line still shows v2's recipe.

```text
canvas_edit({canvas: "s_k3f9qm2t", run: true, message: "Scene 1 in a café", edits: [{
  old: 'prompt="A student at a desk, warm light"',
  new: 'prompt="A student in a café, warm light"'}]})
→ {applied: ["@scene_1: prompt changed (for this run)", "run"],
   run: {run: "rn_m8d3k2qa", state: "running", nodes: [{node: "@scene_1", id: "n_k3f9qm2t", state: "pending"}], …}}
```

Without `run: true` the call is refused and nothing changes. The same edit with a run and a
`fresh: true` asks for a new take even where that recipe already made a version. A failed node's
plain rerun sends the same request again; change its recipe in the rerun the same way.

## Rename

Change the name and keep the `id`; links to it follow. The id is how an edit knows it is the same
node, wherever the line moved.

```text
edits: [{old: '<image name="hero" id="n_h7c2x9ed" library=', new: '<image name="ev_hero" id="n_h7c2x9ed" library='}]
→ applied: ["@hero renamed @ev_hero"]
```

A line that keeps its id is the same node, whatever its name. Rename `@scene_2` to `@hook` and add a
new `@scene_2` on its own line (no id): the first is a rename, the second a new node.

## Move to another group

Cut and paste: two edits in one call. The moved line keeps its `id`.

```text
edits: [
  {old: '    <image name="hero" id="n_h7c2x9ed" library="li_m4q8z2rw" state="ready" v="1" />\n', new: ''},
  {old: '    <text name="script" id="n_8t3kq7w2" state="ready"', new: '    <image name="hero" id="n_h7c2x9ed" library="li_m4q8z2rw" state="ready" v="1" />\n    <text name="script" id="n_8t3kq7w2" state="ready"'}]
→ applied: ["moved @hero to Script"]
```

To take a node out of every group, paste its line straight inside its `<stage>`, one level in (the
stage's Unsorted, at the top of its column); paste it into a group's block to sort it again.

## Delete

```text
edits: [{old: '    <image name="scene_2" id="n_p4w8d2nh" tool="generate_image" model="gemini-3.1-flash-image" prompt="EMI table on a laptop screen" aspect_ratio="9:16" state="draft" />\n', new: ''}]
→ applied: ["deleted @scene_2"]
```

- Deleting a node others use flags them.
- Deleting a generated or rendered video asks for consent (`NEEDS_CONFIRM`): ask the person, then
  repeat the call with `confirm: true`.
- Deleting a node someone changed since your read is `CHANGED`: read what changed, decide, and
  delete again if it still holds.

## Stages and groups

A stage is one step of the work, a group is one kind of thing inside it. **One stage per step,
named by what happens there (Input, Research, Analysis, Planning, Assets, Edit, Publish…); one
group per kind of thing inside a step (by source, by asset type, by scene).** Add a stage (a short
plain name) before you put anything in it; add a step in the middle only when the work needs it,
never a new canvas.

**Add a stage or a group with `canvas_script`** (`canvas.addStage("Audio")`,
`canvas.addGroup("Music", { stage: "Audio" })`, then `canvas.add(...)` into it): it needs no
anchor, so it lands even when someone else is adding theirs at the same moment. A `canvas_edit`
anchored on the canvas's last lines (`  </group>\n</stage>\n</canvas>`) breaks on a shared
canvas: whoever adds a stage first changes those lines, and your edit is refused as stale or lands
after their stage. If you use `canvas_edit`, anchor on your own stage's or group's lines, never on
the end of the canvas while others work on it.

```text
canvas_script({canvas: "s_k3f9qm2t", source: `
canvas.addStage("Audio");
canvas.addGroup("Music", { stage: "Audio" });
canvas.add("audio", { group: "Music", name: "music", recipe: { tool: "generate_music", model: "music_v2_5", prompt: "Calm lo-fi piano", settings: { length_ms: 30000 } } });
`})
→ applied: ["added stage Audio", "added group Music in Audio", "added @music (Draft) in Music"]
```

Stage and group lines match by `id`, as node lines do. A new line has no `id`; an `id` on the canvas
is that stage or group, so a changed name is a rename and where the line sits is where it goes.

An empty stage or group prints its open and close lines like any other (`Publish` above). Add into
it by its open line, copied with its id, as anywhere else:

```text
edits: [{old: '<stage name="Publish" id="st_q9v4b6ne">',
         new: '<stage name="Publish" id="st_q9v4b6ne">\n  <group name="Posts">\n    <posting name="post_ig" />\n  </group>'}]
→ applied: ["added group Posts in Publish", "added @post_ig in Posts"]
```

Add a stage after an existing stage. `</stage>` appears once per stage, so anchor uniquely: on the next stage's line, or on the stage's last group's closing line plus `</stage>`:

```text
edits: [{old: '<stage name="Publish" id="st_q9v4b6ne">',
         new: '<stage name="Audio">\n  <group name="Music">\n    <audio name="music" tool="generate_music" model="music_v2_5" prompt="Calm lo-fi piano, slow, no vocals, gentle fade at the end" length_ms={30000} />\n  </group>\n</stage>\n<stage name="Publish" id="st_q9v4b6ne">'}]
→ applied: ["added stage Audio", "added group Music in Audio", "added @music (Draft) in Music"]
```

On an empty canvas nobody else is working on, the first edit can be anchored on `</canvas>` (an empty canvas prints only its `<canvas …>` line and `</canvas>`):

```text
edits: [{old: '</canvas>',
         new: '<stage name="Research">\n  <group name="Sources">\n  </group>\n</stage>\n</canvas>'}]
→ applied: ["added stage Research", "added group Sources in Research"]
```

A group goes inside a stage block; a node goes inside a group, or straight inside a stage block (its
Unsorted, before its groups). A `<group>` line outside any
`<stage>` is refused (`a group goes inside a <stage>: add a stage first, or put it in one of …`).

- **Rename**: `{old: '<stage name="Assets" id="st_h7c2x9ed">', new: '<stage name="Visual assets" id="st_h7c2x9ed">'}`.
  Same for a group.
- **Move**: moving a block moves it. After the edit each stage's place is its order in the text,
  each group's stage is the `<stage>` block it sits in and its place is its order there. Cut a
  `<group>` block (with its nodes) and paste it in another stage to move the group. That needs
  every node line in full (a shortened prompt is refused), so it is for small or empty blocks. To
  move a stage, or a group that holds nodes, use `canvas_script`:
  `canvas.stage("Assets").move({ to: 2 })`, `canvas.group("Visuals").move({ stage: "Assets", to: 1 })`.
- **Delete**: a stage must have no groups and a group no nodes. Delete the inner lines in the same
  call (or move them out first). An empty one goes with both its lines, open and close.
- A canvas holds a limited number of stages and groups. When an add is refused for that, merge two
  first: move the nodes and groups of one into another, delete the empty one, and add again.

## Refusals and the fix

| Refusal | Fix |
|---|---|
| `[INVALID] Edit 2: old text not found at rev 47. Closest, line 14: '…' (differs at 'aspect_ratio'). Copy the line from canvas_view.` | Copy the closest line it shows (it is the latest text) and try again |
| `[STALE] Edit 2: old text not found at rev 47. Closest, line 14: '…'` (the same, when the canvas moved on since you read) | Read what changed (`canvas_changes`, or `canvas_view`), then copy the closest line and try again |
| `[INVALID] Edit 1: old text found 2 times (lines 8 and 31): add the line above or below to make it unique.` | Make `old` longer: include the name |
| `[NOT_READY] Read @scene_2's prompt in full first: canvas_view(node: "n_p4w8d2nh", full: true).` | Read it with `full: true`, copy from there |
| `[INVALID] Line 12: gemini-3.1-flash-image takes reference images up to 14, not 16.` | Fit the model's limits (the media skill lists them) |
| `[INVALID] Line 12: reference_images takes images; @script is a text node.` | Link a node of the right kind |
| `[INVALID] Line 9: @scene_3 would use itself through @prompt_3: links can't make a loop.` | Remove the link that closes the loop |
| `[INVALID] seedance-2.6-flash goes up to 1080p.` | Use a value the model takes, or another model |
| `[INVALID] MiniMax H3 can't make 768p without generated audio.` | Each setting is fine alone, not together: change one of those named, or pick another model |
| `[INVALID] @clip: Veo 3.1 on openrouter can't take 1 reference image.` | That provider (or every provider, with no `on`) takes fewer links with these settings: remove a link, change the setting named, or pick another model |
| `[STALE] Read the canvas first.` | `canvas_view` the canvas, then send the same edits |
| `[CHANGED] Sumeet changed @scene_4 · prompt just now.` (with `conflicts`, `headline`, `lines`, `patch`) | Someone changed the same thing since you read; nothing landed. Read the conflicts (who, the value now), decide: keep theirs, or edit again on top of theirs (you have now read up to its `rev`). After 3 refusals on the same field, stop and tell the person |
| `[CHANGED] Sumeet changed @scene_2 just now.` (a node your `new` names) | The name may mean another node now (renamed or added since you read): read the view again, check the link, then edit |
| ``[INVALID] Line 11: @scene_1 has run: change its recipe with a run (`run: true`), or it stays as v2 made it.`` | Send the same edits with `run: true`, or leave the recipe as it is |
| `[INVALID] Line 11: a node's id can't change: leave id as it is.` | Put the line's `id` back as the view shows it (removing it is refused too) |
| `[INVALID] Line 12: a new node's line has no id: leave id out, it gets one when it's made.` | Take `id` off the line you added |
| `[INVALID] Line 5: a new stage's line has no id: leave id out, it gets one when it's made.` (same for a group) | Take `id` off the line you added |
| `[INVALID] Line 5: a stage's id can't change: leave id as it is.` (same for a group) | Put the line's `id` back as the view shows it |
| `[INVALID] Line 9: a group goes inside a <stage>: add a stage first, or put it in one of Input, Assets.` | Put the `<group>` block inside a `<stage>` block, or add the stage first |
| `[INVALID] Line 5: Assets still has 2 groups: move or delete them first, a stage must be empty to delete.` (or `still has 1 node`: its Unsorted nodes) | Move or delete its groups (and nodes) in the same call |
| `[NOT_ALLOWED] Unsorted holds the nodes with no group: it can't be renamed. …` (moved, deleted) | Leave Unsorted as it is: move its nodes into a group instead (it goes by itself once empty) |
| `[INVALID] Unsorted is kept for the nodes with no group: pick another name.` | Name the group something else |
| `[NOT_ALLOWED] This canvas holds … stages at most: merge two first.` (or `This canvas holds … groups at most: merge two first.`) | Merge two (move one's content into the other, delete the empty one), then add |
| `[INVALID] Line 13: a new line can't take the place of @hero in the same edit: delete @hero in one canvas_edit, then add the new node in the next.` | To change @hero, keep its line with its `id`; to replace it (or change its kind), delete it in one `canvas_edit` and add the new node in the next |
| `[INVALID] Line 11: @scene_1 is being made: wait for it or cancel it, then change its recipe.` | wait for it as the `canvas` skill says (or `run_cancel`), then change it with `run: true` |

Every problem in a call is listed at once: fix them all before you send it again.

## When others change it too

- Answers may carry `others`: "4 changes by others since rev 44: canvas_changes for the list",
  once for those changes (again only when more come).
  Call `canvas_changes({canvas})` (add `patch: true` for the changes as JSON Patch) and read
  those nodes again before you build on them. `canvas_changes` never shows less than everything
  since what you were last shown, whatever `since` you pass.
- A view that shows part of the canvas
  (one group or node, groups collapsed, or cut for length) counts as reading the rest only when
  you haven't read the canvas yet, or what you read is too old to check from
  (`[STALE] Read the canvas again…`).
- A node deleted since is named by its last name and id in answers: `@paint (deleted, n_5nh605s5)`.
