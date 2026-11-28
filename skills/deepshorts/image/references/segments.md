# Segment boxes

Part of the `image` skill. A **segments** node is a JSON node with the schema `segments`: a list of
boxes over one image, each box the part of the picture that becomes its own layer or animated
piece (a zooming explainer that moves from one part of a master image to the next). The person
sees the boxes drawn over the image on the board and can drag them. The schema itself (fields,
rules, an example) comes with the node's first `node_read` or `node_write`, or with
`skill_get({skill: "schema://segments"})`; it's checked on every Save.

## Shape

```json
{
  "image": "scene_3_image",
  "frameMs": null,
  "background": "#F4EFE6",
  "boxes": [
    { "id": 1, "label": "Bank server", "x": 12.5, "y": 8.0, "width": 30.0, "height": 22.0 }
  ]
}
```

| Field | Rule |
|---|---|
| `image` | Required: the name of an image node. For a video scene, a frame made with `extract_frame` |
| `frameMs` | Optional, 0 or more, or null: for a video scene, the time the frame was taken at |
| `background` | Optional `#RRGGBB` |
| `boxes` | Required, 1 to 20, each `id` a unique integer, 1 or more |
| box `label` | A string, may be empty |
| box `x`, `y`, `width`, `height` | Required. **Percentages of the image**: `x`, `y` 0 to 100; `width`, `height` 2 to 100; keep `x + width` and `y + height` at most 100 |

No other fields, at either level.

## Writing one

1. One segments node per master scene, named for it (`scene_3_segments`).
2. The box ids are the scene plan's sub-part ids, one box per sub-part, so later steps match a
   box to the line of the script it illustrates.
3. Look at the image (`node_frames`), estimate each element's box as percentages, tight with a
   little margin so the cut-out neither clips it nor carries its neighbours.
4. Write it:

```text
node_write({canvas: "s_k3f9qm2t", name: "scene_3_segments", kind: "json", schema: "segments", group: "Visuals",
            context: ["@n_t8m4c6vk"], content: "{\"image\":\"scene_3_image\",\"frameMs\":null,\"boxes\":[…]}"})
```

5. Check by looking at the image again and comparing your percentages with where things sit
   (`x: 12.5, width: 30` spans from an eighth to just under half the width).

For a video scene, place `extract_frame` first (`<image name="scene_3_frame" tool="extract_frame" video={@scene_3_clip} at_ms={1200} />`),
run it, set `image` to `scene_3_frame` and `frameMs` to 1200.

## Fixing boxes later

The person may have dragged boxes, or left a draft. `node_read` it (an open draft is
`draft.content`), change only what was asked, and write it with `baseVersion` and `draftRev`:
the write saves (the schema is kept; leave `schema` out). Never rewrite the boxes from your
memory of the image. Boxes stay inside the picture; nothing checks `x + width` for you.

A refused write names every problem by its path, in plain words (`boxes[1].x: required`,
`boxes[2].id: 1 is used twice (also boxes[0])`), with the part of the schema there. Fix those and
save again.
