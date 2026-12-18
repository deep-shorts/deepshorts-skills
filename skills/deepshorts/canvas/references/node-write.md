# node_write: drafts and schema nodes

`node_write` takes exactly one source per call: `content`, `edits`, `fromUrl`, `fromUpload`,
`fromVersion`, `remove` (`["captions"]`, `["beats"]`, `["lipsync"]`, or several: each its own
version), `captionsFrom`, `outputs` or `draft` alone. A call with none, or with two, is refused `INVALID`, listing the sources.

## Motion graphics and timelines

Both are code nodes: `content` and `edits` are refused (use `doc_edit`; only a render makes a
version). `fromVersion` brings an older version back as one change of the document, a Draft, not
saved. A new one is added with `canvas_edit` (a code node, no content), its source written with
`doc_edit` (`source.replace`) and checked with `doc_check`.

## A JSON node that follows a schema

A node with a `schema` is checked on every write. `content` and `edits` make the next version only
when the value fits; otherwise the write is refused `INVALID` with every problem and the schema's
part at each path, and nothing changes. In our chat the node's schema comes with the answer
(`shape`, the first time); over MCP, read it with `skill_get({skill: "schema://{name}"})` before you
write (`node_read`'s `schema` names it).

## Drafts (schema nodes only)

A draft is the node's work in progress, shared with the person editing it; it needn't fit the
schema. Other nodes and links read the saved version only.

- `draft: true` with `content` or `edits` writes the draft, not a version. The answer lists what
  doesn't fit yet. `edits` apply to the open draft when there is one.
- `draft: "save"`, with nothing else sent: saves the open draft as it is, checked. It becomes the
  next version when it fits; else it is refused `INVALID` with its problems and the draft is kept.
- `draft: "discard"`: drops the draft; the saved version stands.
- Left out, the write saves, checked.
- Never on an Input node (a form): it is answered whole.
- `draftRev`: the draft revision you read (`node_read`'s `draft.rev` or `draftRev`). A draft write,
  save or discard over an open draft someone else wrote needs it, else it is refused `STALE`
  naming them: read the node, then write with its `draftRev`, or discard the draft.
