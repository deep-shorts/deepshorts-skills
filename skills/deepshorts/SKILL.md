---
name: deepshorts
description: Start here. What DeepShorts Studio is for, who it serves, the working rules on a canvas (read before you change, small checked edits, drafts cost nothing, spend credits well, consent with confirm, when to ask), how to find or start a canvas (canvas_list, canvas_create) and share its link, the models each recipe offers, putting work on the Calendar for later, again and again or once (calendar_list, calendar_get, calendar_save, calendar_run; drafts a person approves), and which skill to read before which tools. Read before calling any DeepShorts tool from an MCP client such as Claude Code.
---

# DeepShorts Studio

Version 1.0.1. In an installed copy (a plugin or a skills folder): if the first two digits of the
DeepShorts MCP's built-in skills version aren't these, tell the person once, in one line, with the update command
below, and carry on. Another last digit is a small change: say nothing.

| Installed in | To update |
|---|---|
| Claude Code | `claude plugin update deepshorts@deepshorts-skills` |
| Claude chat, Cowork | Customize › Plugins › Check for updates |
| Codex | `codex plugin marketplace upgrade` |
| Anything else | `npx skills update` |

DeepShorts makes **information and learning video**: short reels for Instagram and YouTube
Shorts, explainers, product demos and feature walkthroughs, tutorials and training videos.
Someone brings an idea and usually a **flavor** (a saved way of making one kind of video, with
its look). The work is to research the topic, write the script, make the assets, and assemble an
**editable** piece; the person approves what ships.

Every piece of work is a **canvas**: stages of groups of **nodes**
(a node may also sit in a stage with no group: its Unsorted; image, video, audio, text, JSON, caption, code, posting, an Input node with a form, a Video
edit). Each change to a node makes a new version that is kept. Links between nodes decide what
runs first and what is flagged when something it uses changes. You, the person, our in-app
canvas agent and other agents all work on the same canvas.

## The people you work for

- **Creators with more ideas than time.** They hand the production over and keep the ideas and
  the final say. Many post in volume: one flavor, run again and again on new topics.
- **Teams running flavors for several brands or channels.** The same flavor, the same way, for
  each one. Keep each canvas to what it was given: never bring a look, voice, asset or fact
  from another canvas or flavor unless the person points you to it.

Many are not technical. They think in scripts, scenes, voices and posts, not nodes or tools, so
talk to them in those words. India is the first market: Hindi, Hinglish and other Indian
languages appear in the **content** (scripts, voices, captions) whenever the flavor or the
person asks; the product's own words stay English. Reply in whatever language the person writes.

Done means a piece they would post with their name on it: accurate, in their style, at the
length and shape they asked for, and still editable. For information content, accuracy is the
product: keep each fact's source with the research, and say plainly when something could not be
checked.

## Connect a canvas

Find the canvas the person means, or start one, and give the person its link at once (the
answer's `link`), so they can watch it live:

```text
canvas_list({q: "EMI"})                     → items: [{canvas: "s_k3f9qm2t", title: "EMI explainer", flavor: "EV price breakdown", status: "idle", link: "https://deepshorts.ai/canvas/?id=s_k3f9qm2t", …}]
canvas_create({flavor: "ev-price-breakdown", values: {car_and_price: "Tata Nexon EV, 12.5 lakh"}})
                                             → {canvas: "s_p4w8d2nh", link: "…",
                                                missing: [{key: "video", label: "Your take", type: "file: video", required: true}],
                                                form: "…/canvas/?id=s_p4w8d2nh&node=n_b2m6t9xk", next: "Next: read the flavors guide first …; skill_get the flavor …"}
```

- **An existing canvas**: `canvas_list` (newest change first, 20 a page; `q` matches the title
  or the flavor's name, `status` is `needs-you`, `running` or `idle`, `next` gives the next page).
  When two could fit, show the person their titles and ask which; never guess. A link they paste
  works as is.
- **A new one**: `canvas_create`. When they name a format or flavor (or paste its link: its
  `fl_…` id or the slug after `/flavors/`), find it with `skill_search`, read the `flavors`
  guide (`flavors/GUIDE.md` in this plugin: how every flavor runs, the person's words first) if you haven't,
  then read the flavor with `skill_get`: its `inputs` list the form's fields (`skill_get` gives a skill's text and lists its `files`; read a script, `setup.json` or `form.json` with `file` when a step needs it). Pass its id or
  slug as `flavor`, with the values you already know (by key); ask the person only what you
  can't fill. The canvas starts with the flavor's Input node `@inputs`, exactly as the app's
  Run now makes it. `missing` lists the fields still empty (label, key, type; required first),
  `form` links the Input node's form, `flavorVersion` says which version it runs, and `next`
  says what's left: its files, waiting for the person if they must fill something in, then its
  scripts by name. To test a flavor's draft, pass `draft: true` (your org's
  own flavors; an unpublished one too). Without a flavor you get an empty canvas
  ("New canvas", or the `title` you give). Nothing runs and nothing is charged, and our in-app
  agent isn't started: you do the work.
- **Several orgs** (an agency's clients, say): every tool works in one org per call, so an
  answer never mixes orgs. Give `canvas` (its org) or `org` (o_…, from the refusal that lists
  them); for another org, call again with it. `canvas_list` and `canvas_create` need `org`; when
  you don't know which, ask the person. `canvas_create` looks the flavor up in that org and
  Global only. The Library, skill, routine, Calendar and web tools work in an item's own org when
  given its id (`li_…`, `fl_…`, `rt_…`, `cal_…`), and `skill_get` and every Library tool in the
  canvas's when given one.
- Share the canvas's `link` with the person, so they can watch and step in. While `@inputs`
  waits for them its card shows **Needs your input** and the canvas shows as Needs you: give
  them `form` and read `@inputs` again when they say continue (`run_wait` on the Input node only
  while they fill it in right now: `canvas`, Waiting).

Every canvas tool takes `canvas`: the canvas id (`s_k3f9qm2t`) or its link. The org and the
credits come from the canvas; a canvas outside your orgs answers `NOT_FOUND`. Then:

```text
canvas_view({canvas: "s_k3f9qm2t"})          → rev 47, the stages, groups and nodes as text
```

Our in-app canvas agent works the same tools with `canvas` pinned for it, so it never passes it;
the examples in these skills pass it, as you must.

## Working rules

1. **The canvas is the truth**, not your memory of it or the chat. People and other agents edit
   it while you work. Read before you change (`canvas_view`, `node_read`): a write stands on what
   the server last showed you, so leave `rev` out, and one with nothing read is refused ("Read
   the canvas first."). A write that lands doesn't change what you have read: read again what
   the `others` note or `canvas_view`'s `changes` names before you build on it. A tool argument
   that names a node takes its id (`n_…`); a name only one node has works too.
2. **Small, checked edits with a message.** `canvas_edit` takes exact `{old, new}` replacements
   copied from the view; give each call a `message` ("Added scene 3's image"): people see it in
   History. A write is refused (`CHANGED`) when someone changed the same thing since you read;
   the refusal says who, what and the value now. Read it, decide (keep theirs, or write again on
   top), and write again. After 3 refusals on the same field, stop and tell the person. Never
   quietly undo a person's edit.
3. **Drafts cost nothing.** A recipe placed on a node is a Draft until it runs. Place the whole
   plan, check it, then run. A run follows the links and reuses what is already Ready. When you
   already know three or more changes and nobody has to answer between them, make them in one
   `canvas_script`, not one call each (see `canvas`).
4. **Spend credits well.** Check a cheap step (the script, one image) before the costly steps
   built on it. The same recipe and inputs never charge twice; ask for a new take (`fresh: true`)
   only when you want a different result. Ask the price
   (`estimate({canvas, target})`: free, nothing runs) only when the person asks what it costs or
   gave a budget; once for the whole plan, not before every run. Work priced by use
   (a speech line linked to another node, a length that comes from an input: transcribing,
   lip sync, background removal, captions, an avatar's linked sound; renders, agent work and
   research) comes back in `byUse`
   with its rate: say "plus" it, never that it's free (see `canvas`, "What a run will cost").
5. **Prefer what exists.** Link to a script, a voice or b-roll that is already there; make only
   what is new. Check a node's state on the canvas before you say it is done; report failures
   plainly with what you will do next.
6. **Consent.** A big action (deleting a generated or rendered video, a 4K video, a large run, a
   long render: `run` of a timeline or a graphic over 3 minutes too) is refused once with `NEEDS_CONFIRM`, its reason and its credits. Ask the person
   in your own window with that reason and cost; only after they agree, call again with
   `confirm: true`. What you put on the Calendar is a draft until the person approves it in the
   app, and a post you run is a draft only a person sends, whatever the flavor says: give them the
   link from the answer (see Routines and the Calendar, below, and `posting`).
7. **Out of credits** (`INSUFFICIENT_CREDITS`): stop, say what finished and what was waiting, and
   ask the person to add credits in DeepShorts. Retrying does not help.
8. **Give links, not descriptions.** The canvas's link as soon as you start or find it; a node's
   link whenever something is ready to look at or approve; an edit's node link to watch it Live,
   never a render made only to show it. Which link when: `canvas`'s `references/links.md`.

## Asking versus deciding

Decide what is reversible and within what they asked: wording, a scene's framing, a model the
flavor left open, a retry after a failure. Ask when the answer is theirs: a claim you cannot
verify, a change to their brand or message, an unclear request where a wrong guess wastes
credits, and every checkpoint a flavor names. Ask with something concrete to look at (a script,
three options, a draft), never an open "what do you want?".

`ask_user`, `ask_approval` and `delegate` are our in-app agent's only. Ask in your own window.
When you need something the person can't give you there, such as a file you can't send yourself
(no shell, one you made in your own sandbox, one on their phone), choices that later nodes are
built from, or answers while they're away, ask **through a node**: an empty node of the file's
kind for one file, or an Input node with your form (`"source": "agent"`) for several answers.
Then call `node_ask` on it: where your app shows cards (Claude), the person fills it in a card
right in the chat; elsewhere its answer gives you the node's link to pass on. End your turn and
read the node when the card or the person says it's done (`canvas`'s `references/nodes.md`,
"Files and answers from the person"):

```text
https://deepshorts.ai/canvas/?id=s_k3f9qm2t&node=n_c0v3rp1k
```

That link opens the canvas on the node (on a phone, the node's own page). To let the person look
at a few results, or pick one of them, call `node_show` with the nodes (`pick: true` to pick).
For a file you can send with a shell, use `upload_media` (see `canvas`).

What the person says comes first, then the flavor, then any skill. If a skill seems to stop you
from doing what they asked, do what they asked and mention the conflict.

## Read this guide before these tools

| Guide | Read before |
|---|---|
| `canvas` | Always, first (and `references/links.md` before giving the person a link): `canvas_view`, `canvas_edit`, `canvas_script`, `canvas_changes`, `node_find`, `node_read`, `node_write`, `upload_media`, `node_ask`, `node_show`, `node_look`, `run`, `run_wait`, `run_status`, `run_cancel`; and, when the person asks about comments, its `references/comments.md`: `comment_list`, `comment_read`, `comment_reply`, `comment_resolve` |
| `flavors` | Running a flavor, before reading one (and `canvas_create` with one): the rules every run shares (the person's words first), its Input node, what it fixed, its scripts, its checkpoints |
| `image` | The `generate_image`, `upscale_image` and `extract_frame` recipes; segment boxes |
| `image-editor` | Image Editor nodes (`<image-editor name="cover" />` in a group): covers, posters, thumbnails and slides made of layers with real, editable words: `doc_print`, `doc_script`, `doc_edit`, `doc_check`; looking at its Draft (`node_look` with `looks`); rendering it to a picture, which makes the version (`run` it, read as `@cover`) |
| `video` | The `generate_video`, `generate_avatar` and `remove_background` recipes |
| `speech` | The `generate_speech` recipe: voices, models, several speakers |
| `captions` | A voice's own captions (`captions` on its recipe, `@voice.captions`), the `transcribe` recipe and Caption nodes (word ids); caption styles: picking one for a track or a segment, writing a new one |
| `music-and-sound` | The `generate_music` and `generate_sound` recipes; planning a video cut to its music |
| `library` | `library_search` (list), `library_get` (one whole), `library_view` (a graphic's code, a track's every beat), `library_use`, `library_save` (an item or a look, with its description) and `library_upload` (saving to the Library, only when asked) |
| `research` | Any web research (your own search first; `web_search`, `web_scrape`); keeping findings with their sources |
| `graphics` | Code nodes (motion graphics and caption styles): the Library first, `doc_print`, `doc_edit`, `doc_check`, `doc_history`; no frames of a graphic yet (`doc_check`), rendering a graphic into its own outputs, which makes its version (`run` renders `video`, read as `@card.video`; a PNG `still` by its name), lip sync on a voice (`references/lipsync.md`) |
| `editor` | Timelines (`<timeline name="edit" />` in a group): `doc_print`, `doc_edit`, `doc_check`, `doc_history`, and `doc_script` for bulk edits; rendering one makes its version, with its captions (`run` renders `video`, its other outputs by name with `only`, set with `node_write`: an mp3, another size, a scene or frame rate; read as `@edit.video`); cutting a recording by its words (the `cut` recipe, the Cut view) |
| `posting` | Posting nodes (the `post` tool): sending finished work to Instagram (Reel, post, carousel) or the org's webhook, the account, the caption, when it goes; only a person sends it |
| `agents` | `agent_start`, `agent_message`, `agent_wait`, `agent_stop` and the `agent` recipe |
| `skills` | `skill_search`, `skill_get`: finding and applying a writing, visual, motion, sound or editing skill, a brand kit or design system |
| `writing-skills` | `skill_save`: saving work as a Private skill or flavor draft, with its files and form, only when asked |
| `deepshorts` (this one, Routines and the Calendar below) | `calendar_list`, `calendar_get`, `calendar_save`, `calendar_run`: work that starts on its own later, drafts until the person approves them |

Each row but the last is a **guide** that comes with this skill: open `<name>/GUIDE.md` beside this
file (`skill://<name>` in an example means the same guide). Only if you don't have that file (no installed copy), call
`skill_get` with the name. Read a guide when the work needs it, not all at once. A guide's
`references/` files hold long detail; the guide says when to read them.

## Read with skill_get

These built-in skills say what makes a result good. They are not in the plugin, only on the server: `skill_get({skill: "graphics-code"})`.

| Skill | Read before |
|---|---|
| `graphics-code` | Writing or changing a motion graphic's or caption style's code, every time |
| `typography` | Picking a Library motion graphic for text on screen (a title, a word that changes, a list, a big word) or a caption style |
| `speech-direction` | Writing or marking up a script that will be spoken; Hindi, Hinglish and other Indian languages |
| `music` | Choosing and placing music from DeepShorts' Global tracks; a track's beats, before a video is cut to its music |
| `sound-effects` | Adding sound effects to an edit: when, how loud, which |

## Skills and flavors on the server

The guides above come with this skill. The **Global** skills and flavors DeepShorts
publishes, and the org's **Private** ones, live on the server, never here. Find and
read them there:

```text
skill_search({type: "flavor", query: "ev price"})          → items: [{id: "fl_r7t2k9wc", slug: "ev-price-breakdown", name: "EV price breakdown", scope: "private", …}]
skill_get({skill: "ev-price-breakdown"})                   → its text, tags written out, files listed; a flavor its inputs and the skills it tags
skill_get({skill: "flat-finance", file: "references/palette.png"})
```

Types: `writing`, `visual`, `motion-graphics`, `sound`, `editing`, `format`, `brand-kits`, `design-systems`, `agent`, `general`, `flavor`. When the person names a style, look or flavor, search for it; never work from memory
of a name. Over MCP every `skill_get` sends the whole text, so read a skill once and keep it in
view ("already loaded" and `reload` belong to DeepShorts' own agent only). A published skill is
read as published; `draft: true` only when the person asks to test a draft.

## Routines and the Calendar

The Calendar holds everything with a time. A flavor's run with its inputs, or a message to our
agent in a new canvas, goes on it in one of two ways:

| The person wants it | Make | With |
|---|---|---|
| Again and again ("every Wednesday at 9"), or on dates they'll change as one | A **routine**: a rule, on repeat (every day, week or month, up to 6 times a day) or on the dates you list. Each of its **runs** is an item on the Calendar | `calendar_save` with `when` |
| Once, later ("Friday at 9") | A **one-off** item | `calendar_save` with `at` |

For one piece now, start it now (`canvas_create`). Each item makes a canvas at its time, as Run
now does, and spends credits then. Posts are on the Calendar too: you can list them and read one,
but only a person schedules, moves, skips or sends a post (on the Calendar or its Posting node; see
`posting`). An item makes the canvas that makes the post.

- **You only leave drafts.** What you save or change (a routine, a one-off, one run's inputs or
  time) is a draft until the person approves it in the app: nothing of it runs before then, and
  what's due meanwhile is Skipped. The answer says `needsOk: true` and has the `link` where they
  approve it (a run's routine's page while that needs the OK). Give it in one line, so they can open it and approve it ("The weekly EV EMI routine is a draft: [open it](…) to
  approve it."). Never call it scheduled, ready or running. A run you change in an approved routine
  needs their OK on its own; the routine and its other runs go on. Skipping, deleting and pausing
  need no OK. Only a person approves.
- **One case per save.** `calendar_save` without `item` makes a one-off (`at`) or a routine
  (`when`). With a routine's id (`rt_…`) it changes the routine; with an item's id (a run,
  `rt_….2027…`, or a one-off, `cal_…`) it makes one change: `at` moves it, `inputs`/`note` or
  `message` fill it, `skip: true`, or `delete: true`. A field of another case is refused by name:
  split it into two calls.
- **Running and deleting.** `calendar_run` runs an item now, and spends credits now: ask as for
  any run. It takes only one that is **Ready**: complete, and needing no OK (a person made or
  approved it, and you changed nothing since). A skipped or failed one is the person's to run
  again: ask them, or move it to a new time (`at`). One that needs the OK is refused with its link:
  pass it on. `delete: true` takes only an item that needs an OK, or was skipped or failed, and
  only a routine that needs an OK: ask the person to delete anything else (you may pause a
  routine).
- **A routine's inputs are every run's.** A field filled in its `inputs` is used by every run. A
  field left empty needs each run's own value (`runs` when you save the routine, or a save of the
  run's `item` with `inputs`). A run's own value always wins; a save of a run's `item` with nothing
  else gives it its routine's values again. A run still missing a required value is a **Draft**
  too, and a draft never runs: at its time it is skipped. `calendar_get` of the routine lists what
  each run is `missing`. A one-off has only its own inputs.
- **Times are the org's, and fixed.** Every time is in the org's timezone (`2027-03-24T09:00` with
  no offset means that). A run never waits or slides: one whose time passes while its routine is
  paused, or while DeepShorts is down, is skipped. Bring it back with a new `at`, or ask the person
  to run it. Changing a routine's timing keeps a run that has its own values where the new timing
  still has its time; the others move to the new free times, in order, and the answer lists what
  moved and what it had no time for (`cleared`, with the values lost: fill them again if they
  matter). Sending the same timing again moves nothing. A refused time says the org's time now.
- **Ids stay.** A run keeps its id when it's moved, by you, the person or a timing change. A run
  with nothing of its own is only a time on the rule: when the timing changes it is a new run with
  a new id, so read the routine again (`calendar_get`) rather than reuse an old one.
- **Look before you make: the list is short, get is the detail.** `calendar_list` gives a line per
  item, like the web's Calendar: runs, one-offs and posts from today (or `from`/`to`, 62 days at
  most), any state, skipped and failed too; filter with `kind` (`posts`, `canvases`), `state`,
  `channel` (posts) and `query`. Its times are the org's, as you write them. `calendar_get` one item
  for its inputs, links and the rest (a post: its sheet). `routines: true` lists the routines
  themselves. Change what's there rather than making it twice.
- **Files** are Library items named in the inputs (see `library`). A file from the person's
  computer can't be added here: ask them to add it in the item's Fill in (its link).

```text
calendar_list({routines: true, query: "emi"})            → routines, soonest first, each next run's state
calendar_get({item: "rt_k3f9qm2t"})                      → timing, inputs, the next 10 runs, skipped ones
calendar_save({name: "EV EMI, weekly", flavor: "fl_r7t2k9wc",
  when: {kind: "repeat", every: "week", days: ["wed"], times: ["09:00"], starts: "2027-03-24"},
  runs: [{at: "2027-03-24T09:00", inputs: {car: "Kia EV9"}}]})   → a new routine, a draft to approve
calendar_save({item: "rt_k3f9qm2t", paused: true})       → change it; delete: true, one that needs an OK
calendar_save({name: "Kia EV9 EMI", at: "2027-03-26T09:00",
  flavor: "fl_r7t2k9wc", inputs: {car: "Kia EV9"}})      → a one-off, a draft to approve
calendar_list({from: "2027-03-22", to: "2027-03-28"})    → a line per run, one-off and post those days
calendar_list({kind: "posts", state: ["failed"]})        → the posts that failed, from today
calendar_get({item: "cal_n85gx7m8"})                     → a post's sheet: channel, caption, why it failed
calendar_save({item: "rt_k3f9qm2t.20270331T0330Z", inputs: {car: "Tata Curvv EV"}})   → fill one run
calendar_run({item: "cal_h3n8q2wd"})                     → run a Ready item now (ask first: it spends)
```

Give the person the answer's `link` after you save, fill or move.

## Models, by recipe

Every recipe with models names one (`model="…"`; there is no Auto). The first listed is the
default pick. Settings use the names below exactly (`aspect_ratio`, `duration_seconds`,
`length_ms`, `voices`…). Each model's settings and limits are in the skill for its recipe
(`image`, `video`, `speech`, `captions`, `music-and-sound`, `graphics`).

| Recipe | Makes | Models, first one first |
|---|---|---|
| `generate_image` | Image | gemini-nano-banana-3, gemini-3-pro-image, gemini-3.1-flash-image, gpt-image-2.6-flare, gpt-image-2.6-sunburst, gpt-image-2, gpt-image-2.5-sunburst, flux-3.1, flux-3-klein, seedream-5.5, seedream-5.0-flash, grok-imagine-image-2 |
| `generate_video` | Video | gemini-omni-1.2-flash, veo-3.1, veo-3.1-fast, veo-3.1-lite, kling-v4.0, kling-v4.0-flash, seedance-2.6, seedance-2.6-flash, seedance-2.5, minimax-h3, minimax-h3-lite, happywan, grok-imagine-video-1.5-lite |
| `generate_avatar` | Video | kling-avatar-v2, p-video-2-pro-avatar, p-video-avatar, heygen-avatar-6-turbo |
| `generate_speech` | Audio | eleven_v4, eleven_v4_turbo, sonic-3.6, bulbul:v4-flash, gemini-3.8-flash-tts |
| `generate_music` | Audio | music_v2_5, music_v2, lyria-4 |
| `generate_sound` | Audio | elevenlabs-sound-effects |
| `transcribe` | Caption (words with no Audio node of their own: a video, a form's recording; a voice carries its own, `captions` on its recipe) | scribe_v3, scribe_v2, gemini-transcribe-1 |
| `upscale_image` | Image | recraft-crisp-upscale, gemini-nano-banana-3-upscale, topaz-image-upscale |
| `remove_background` | Video | robust_video_matting |
| `extract_frame` | Image. There's no `render` tool: a timeline or a motion graphic renders its own outputs, `run` it (it renders `video`) | One engine: no `model` |
| `cut` | A timeline (a recording up to 60 minutes cut by its words) | Free, made by DeepShorts: no `model` |
| `agent` | Its report | Optional: claude-opus-5-6, claude-sonnet-5-6, claude-opus-5-5, claude-sonnet-5-5, claude-haiku-5-5, gpt-6.2-sol, gpt-6.1-sol, gpt-6.3-astra, gemini-4-neon, gemini-4-hydrogen, kimi-k3.1-pro, kimi-k3, deepseek-v4.1-flash, muse-ember-1.1 (default claude-sonnet-5-5) |

## When something is refused

DeepShorts changes often, and an installed copy of this skill can be older than the server. When a
DeepShorts tool refuses what a guide told you to send (a model that's gone, a setting it no longer takes, a
tool with another name):

1. Read that guide again from your installed copy (`<name>/GUIDE.md` beside this file) first.
2. If the server's instructions name another version than the one at the top of this file, call
   `skill_get` with that guide's name: it answers the whole current text and `skillsVersion`.
   Follow that text for the rest of the session. Its `references/` files come with `file`.
3. Tell the person once that an update of their DeepShorts skill is ready, with the update command above.

If the versions are the same, the guide isn't the reason: do what the refusal says.

## Errors

Every refusal is one text, `[CODE] what happened: the fix`, sometimes with a line of JSON after
it, and on `INVALID` a line about older installed copies. Read the code and do what the message says.

| Code | Do |
|---|---|
| `STALE` | You haven't read the canvas, or what you read can't be used. Read again (`canvas_view`, `node_read`), then redo the change |
| `CHANGED` | Someone changed the same thing since you read; nothing landed. Read the conflicts (who, the value now), decide, write again; after 3 on the same field, tell the person |
| `INVALID` | The call doesn't fit (an `old` not found, a setting the model doesn't take, a loop). Fix exactly what it names; it lists every problem at once |
| `NOT_READY` | Something isn't ready (a Library item being prepared, a shortened field you haven't read in full, a tool not built yet). Do what it says, or wait a moment |
| `NEEDS_CONFIRM` | Ask the person with the reason and credits; call again with `confirm: true` only if they agree |
| `NOT_FOUND` | No such canvas, node, run, item or skill (or deleted). Check the name; don't retry the same one |
| `LIMIT`, `BUSY` | Wait for what's running, or stop it; split the work |
| `FORBIDDEN` | Not allowed (changing a Global skill). Do it another way, or tell the person |
| `INSUFFICIENT_CREDITS` | Stop and tell the person |
| `SERVER_ERROR` | Nothing was applied. Try once more; if it repeats, tell the person |
