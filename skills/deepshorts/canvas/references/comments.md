# Comments, in full

Part of the `canvas` skill. A comment is a person's note on a whole node: what to change, said where
it belongs. People leave them on the board while they review; you read them, make the change and
close each one.

```text
comment_list({canvas, status?, node?, cursor?})   → {threads: [{id, node: {id, name, deleted}, status, first, by, replies, made_on, now}], cursor?}
comment_read({canvas, thread})                    → {id, status, node: {id, name, deleted, line, made_on, now}, messages: [{id, kind, text, by, at}], next}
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
2. Read what it points at with `node_read` (`next` says how), then make the change with the tools
   that fit: `canvas_edit`, `node_write`, `run`.
3. Close it: `comment_resolve` with a `reply` naming what changed and the version it made:
   `comment_resolve({canvas, thread, reply: "Done: @hero v4, logo smaller"})`. One call adds the
   reply and resolves.
4. Not sure what they mean, the change failed, or it needs the person's choice: `comment_reply`
   with one clear question or the reason, and leave the thread open.
5. Never resolve a thread you didn't act on. A comment that is already fixed (another version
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

## Refusals

- `[NOT_FOUND]` for a thread that isn't on this canvas: `comment_list` shows its threads.
- `[INVALID] text: write something.` or `a comment is 4000 characters at most.`: shorten or
  split it.
- Resolving a resolved thread changes nothing and adds no reply.
