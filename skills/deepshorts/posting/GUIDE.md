---
name: posting
description: Posting and publishing a finished video from a DeepShorts canvas - a Posting node (the post tool) that sends it to Instagram (a social account's Reel, one image post or a carousel; choosing the account, the caption and its limits, the cover, Made with AI) or a Facebook Page (a Reel, or a post of 1 to 10 images; choosing the Page, the description or caption, Made with AI) or a YouTube channel (a Short or a video; choosing the channel, the title, description, tags, category, privacy, made for kids, AI disclosure, thumbnail, playlist) or to the org's webhook (send it to my CMS, a Zapier or Make hook, or your own server; finding the webhook, reading its body fields, linking the video and images inside the body), when it goes (now, a time, in N days), checking it, and who sends it (only a person), since a post can't be taken back. Read before you write a posting node or post anything.
metadata:
  version: "12"
  taggable: "true"
---

# Posting

In an installed copy: if a tool refuses something this guide says, see *When something is refused* in the DeepShorts skill.

A post is a **Posting node** on the canvas (`<posting …>`): the `post` tool, run like any recipe.
Running it sends the finished work to where it goes. Read `canvas` first: a Posting node is
written with `canvas_edit` and run with `run`, like every node.

**Instagram, Facebook, YouTube and webhooks post.** An Instagram account, a Facebook Page or a
YouTube channel is connected by the person in Settings, then Publishing. A webhook is the org's
own address for posts (its CMS, a Zapier or Make hook, its own server), added by an admin in the
same place.

**Where it can go is a file of this skill.** When this org has any, `files` lists
`destinations.json` (no file: nothing is connected yet, or the connection covers several teams and
you gave no `canvas` or `org`: a read of it then says to pass one); read it with
`skill_get({skill: "posting", file: "destinations.json"})` for this org's own:
`webhooks` (each `id`, `name` and `body`, its fields one line each), `instagram` accounts,
`facebook` Pages and `youtube` channels (each `id`, `name`, `handle` or `fullName`, `status`).
Pick from them. Don't write a node only to find out.

**Text with line breaks** is written `\n` inside the quotes, on one line:
`caption="Car loans, explained.\nWhat the bank won't say."`. A real line break inside quotes is
refused.

## Look at the video first

Before you draft a Reel or a Short, look at the finished render: `node_look` with its `render` id and
a few `atMs`, one in each scene that shows words (it reads the finished file, so nothing is rendered
again). `doc_check` can't see where a motion graphic draws its words, so this look is the only check:

- **Words under the app's buttons.** On 1080 x 1920 keep titles, numbers and captions inside x 65 to
  1015 and y 250 to 1470, and left of x 885 below y 883. A background may go to the edges.
- Words cut off, on top of each other, or gone too fast to read.

Something wrong: say what and at which second, and offer to fix it and render again. Don't draft the
post over it without telling the person.

## Instagram

`model` says the format. Pick it from the media:

| The work | `model` | `pins` |
|---|---|---|
| A vertical video | `"instagram.reel"` | the video |
| One image | `"instagram.post"` | the image |
| 2 to 20 images or videos, mixed | `"instagram.carousel"` | the items, in order |

The video or image goes in `pins`, not in an attribute. **A timeline's video is its render:** pin
`@edit.video` (the newest ready render of its `video` output; `pins={@edit.video}`), never the
timeline itself; render it first (`run` it, `editor`). Another of its outputs,
`@edit.teaser`, works when it's a video; an mp3 output can't be posted. A motion graphic's
render is pinned the same way, `pins={@card.video}`; its still (`@card.still`, a picture) goes
only as a YouTube thumbnail. A video that isn't vertical is not a
Reel: say so and ask before you post it as one. **An image post is between 4:5 (tall) and
1.91:1 (wide)**: a 9:16 image is refused. Pick an image that fits, or post the video as a Reel.

```text
<posting name="post_reel" tool="post" model="instagram.reel" account="ch_k3f9qm2t" caption="Car loans, explained in 40 seconds. What the bank won't say. #finance #carloans" thumb_offset={1500} pins={@reel} when="now" />
```

- **The account** is `account="ch_…"`, from `destinations.json` › `instagram` (`name` is the @handle).
  With one account it is picked for you. With several, use the one the person names; ask only when none is named. No
  accounts: tell the person to connect one in Settings, then Publishing. "Needs reconnecting":
  the person's owner or an admin reconnects it there.
- **The caption** is at most 2,200 characters, 30 hashtags and 20 @mentions. Write it in the
  creator's voice and the content's language, not as a press release. Put the hook first.
- **The cover.** A Reel takes `cover={@cover}` (an image node) or `thumb_offset` (a frame, in
  milliseconds into the video, never past its end). Use one, not both.
- **Made with AI** is on (`is_ai_generated`) unless the person says otherwise. Leave it on.
- **Also show in Feed** (`share_to_feed`) is on for a Reel. Turn it off only when asked.
- **`collaborators`, `user_tags`, `audio_name`, `alt_text`, `trial_reel`**: only when the person
  names them. Never invent a username. A post takes no more than 3 collaborators and 20 tags.
- `node_read` on the node shows the account and what the format takes, one line each.

## Facebook

`model` says the format. Facebook has two:

| The work | `model` | `pins` |
|---|---|---|
| A vertical video | `"facebook.reel"` | the video |
| 1 to 10 images | `"facebook.post"` | the images, in order |

```text
<posting name="post_fb_reel" tool="post" model="facebook.reel" account="ch_p4w8nz6c" description="Car loans, explained in 40 seconds. What the bank won't say." title="Car loans in 40 seconds" pins={@reel} when="now" />
```

- **The Page** is `account="ch_…"`, from `destinations.json` › `facebook` (by the Page's name). With
  one Page it is picked for you. With several, use the one the person names; ask only when none is named. No Pages: tell
  the person to connect one in Settings, then Publishing.
- **A Reel** takes a `description` (its caption, at most 2,200 characters), an optional `title`,
  and **Made with AI** (`is_ai_generated`), on unless the person says otherwise. Leave it on.
  The video is 3 to 90 seconds, vertical, at least 540 x 960.
- **A post** takes a `caption` (at most 2,200 characters). `alt_text` goes on a single photo only;
  a post of several images with alt text is refused. A post has no Made with AI.
- **No text-only posts.** A post needs at least one image. Ask for one or make one.
- **When is ours.** Use `when` as for Instagram. Facebook's own scheduling isn't used: we send
  the post at that time.
- Approval is the same as Instagram: see Who runs it.

## YouTube

`model` says the format. Pick it from the video's shape and length:

| The work | `model` | `pins` |
|---|---|---|
| Vertical or square, 3:00 or shorter | `"youtube.short"` | the video |
| Anything else (wide, or longer than 3:00) | `"youtube.video"` | the video |

A wide or too-long video can't be a Short: it is refused, so use `youtube.video`.

```text
<posting name="post_short" tool="post" model="youtube.short" account="ch_t7h2xk9d" title="Car loans in 40 seconds" description="What the bank won't say about your car loan.\nMore in the next one." tags={["car loans", "finance"]} pins={@reel} when="now" />
```

- **The channel** is `account="ch_…"`, from `destinations.json` › `youtube` (its title, and its
  @handle). With one channel it is picked for you. With several, use the one the person names; ask only when none is named. No
  channels: tell the person to connect one in Settings, then Publishing.
- **The title is required.** At most 100 characters, no `<` or `>`. Write it like a creator
  would: plain, specific, a reason to watch. Not a label.
- **The description** is plain text, no `<` or `>`. A line break is `\n` in the text on the
  canvas. Put the point first.
- **Tags** are a list of words people search for, `tags={["car loans", "finance"]}`. All
  together at most 500 characters. A few good ones beat many.
- **The category** is Education unless the content is clearly another (`category="28"` for
  Science & Technology). The refusal lists the choices.
- **Privacy is Private** unless the person says public (`privacy="public"`) or unlisted. Never
  make it public on your own: say it is private and can be changed in YouTube Studio.
- **Made for kids** is no (`made_for_kids`). If the video is clearly for children, or you can't
  tell, ask. It is a legal setting and can't be guessed.
- **AI disclosure** (`is_ai_generated`) is on unless the person says otherwise. Leave it on.
- **The thumbnail** is an Image node, `thumbnail={@cover}`, or a motion graphic's still,
  `thumbnail={@card.still}` (its PNG output, rendered first: `graphics`). It is set after YouTube has
  processed the video, and needs a verified channel. If the channel isn't verified the video
  still goes out with YouTube's own thumbnail, and the post says so.
- **A playlist** is `playlist="…"`, its name or id, and the channel must allow playlists. If it
  can't be added, the video still goes out and the post says so.
- `default_language`, `license`, `embeddable`, `public_stats_viewable`, `notify_subscribers`:
  only when the person asks.
- **When is ours.** Use `when` as for Instagram.
- `node_read` on the node shows the channel and what the format takes, one line each. A post
  takes a few minutes after it is sent while YouTube processes the video; it is Posted when
  the video is ready.
- Approval is the same as Instagram: see Who runs it.

## The webhook line

```text
<posting name="post_reel" tool="post" model="webhook" webhook="wh_k3f9qm2t" body={{title: "EV price breakdown", video: @reel}} when="now" />
```

A webhook post takes these and nothing else:

| Attribute | What it is |
|---|---|
| `model` | Where it goes: `"webhook"` |
| `webhook` | One of the org's webhooks, by id (`wh_…`) |
| `body` | What it sends: an object of **that webhook's** fields, `body={{…}}` |
| `when` | `when="now"`, a time still to come (`when="2026-11-20T18:00"`, the org's time unless it has an offset), or `when={{days: 1, time: "18:00"}}` (tomorrow at 18:00) |
| `pins` | Optional links to other nodes it stands on; a node linked inside the body is pinned by itself |

A webhook post has no `account`, `caption`, `media`, `file`, `cover` or `inputs` attribute: a
caption, a cover or a video is a **field inside `body`**, named as the webhook names it. Anything else on
the line is refused with what a post takes and the webhook's body, so read the refusal and
write the line again.

## Steps

1. **Pick the webhook** from `destinations.json` › `webhooks` ("Local Test", `wh_55awt8rg`): the one the
   person or the flavor names; ask only when two could fit. None: tell the person an admin adds
   one in Settings, then Publishing.
2. **Read its body** in that webhook's `body`: its fields, one line each (path, type, required,
   default, choices): `title: text, required`, `video_url: video (a node, @name), required`,
   `meta.lang: text, default 'hi'`. `node_read` on the node shows them too. A list says what it
   holds: `languages: list of groups, required`, then the fields of each entry
   (`languages[].video: video (a node, @name), required`).
3. **Fill the text fields from the work** (title, summary, caption, tags): short, accurate, in
   the content's language. Use only the fields listed, with their types and their exact names,
   a group's inside it (`meta: {tags: ["finance"]}`); never invent one. A field you leave out
   takes its default. A list of groups is a list of objects, one for each entry, each with its own
   fields and its own media: `languages: [{key: "en", video: @reel_en}, {key: "hi", video: @reel_hi}]`,
   up to 20. A `list of anything` is sent as you write it and nothing in it is checked: write only
   what the person or the flavor gives you for it.
4. **Link media inside the body.** An image or video field names a node, written bare:
   `video_url: @edit.video, cover: @cover` (a timeline's render, `@edit.video`). Not a link you made up, and not the whole body:
   `body={@edit.video}` is refused. The post sends the version that node has when the person
   sends or schedules it. A node inside a `list of anything` is refused: media goes in an image or
   video field.
5. **Run it to check it** (`run` on the node, or `canvas_edit` with `run: true`). Every required
   field missing is named at once: "The body is missing `cover` (an image): put it inside body,
   e.g. body={{…, cover: @cover}}." Fix the body and run again. In a list the entry is
   named, counted from 1: "`video` in entry 2 of `languages`". A run that passes sends nothing
   (below).

A whole line for that webhook:

```text
<posting name="post_local_test" tool="post" model="webhook" webhook="wh_55awt8rg" body={{title: "3 AI video models worth knowing", summary: "Which model fits which job, in 60 seconds.", video_url: @edit.video, cover: @cover, meta: {tags: ["ai", "video"]}}} when="now" />
```

One for a webhook that takes every language in one post:

```text
<posting name="post_languages" tool="post" model="webhook" webhook="wh_7m2kd9xa" body={{title: "Health cover before 30", languages: [{key: "en", video: @edit_en.video, thumbnail: @cover_en}, {key: "hi", video: @edit_hi.video, thumbnail: @cover_hi}]}} when="now" />
```

## Who sends it

Only a person sends a post. You draft it, whoever you are (our in-app agent, or an agent over MCP
like Claude Code or Codex) and whatever its time (now, or next week): `run` checks the draft and
sends nothing, schedules nothing and waits for nothing. Its answer says the node is a draft ("A
post is sent by a person: it's ready as a draft."): don't run it again and don't wait for it (no
`run_wait`). The person sends it in the app, from the Posting node: **Post now**, or
**Schedule** for a time. From then on the post is theirs, on the Calendar.

- **Give the link.** The node's answer has `links.canvas` (the Posting node on its canvas,
  built by the server). Say in one line that it's ready as a draft: "@cms_post is ready as a
  draft: [open it](…) to Post now or Schedule."
- **Never say "sent", "posted" or "scheduled"** for a draft.
- **Suggest a time** with `when` (`when="2026-11-20T18:00"`, or `when={{days: 1, time:
  "18:00"}}`): it's only the time you propose. The person's Schedule starts from it; Run goes at
  it while it is still to come, else now.
- **Schedule, Post now, Skip and Retry are a person's.** Each is refused for you ("A post is sent
  by a person: it's ready as a draft."), and so is moving a scheduled post.
- **Change a draft by writing its line** (`canvas_edit`), never with a change in `run`: a run of
  a Posting node with a change is refused ("Edit the draft with canvas_edit, then a person sends
  it."), as the run sends nothing.
- **Writing the node costs nothing and sends nothing**, so draft it first. A post can't be taken
  back once it's sent: show what goes out and where.

## After it goes

Once a person sends or schedules a post, it is theirs on the Calendar: what goes out is what they
handed over. You can find it there and read it (`calendar_list` with `kind: "posts"`, then
`calendar_get` of its item: channel, caption, state, why it failed), never change it.

- **Its node is left as it is.** A run of it answers "This post was handed over: a person changes
  it in the Calendar." and sends nothing. A write of its line (its settings or its links) is
  refused the same way while it is scheduled, skipped, going out or failed; its move, its name and
  its delete pass (a deleted node's scheduled post still goes out, and so does a deleted
  canvas's).
- **`run_cancel` leaves its send alone**: the answer names it in `kept` ("a post is a person's to
  skip, in the Calendar; it still goes out"). Tell the person; don't try to stop it another way.

A post can't be taken back. Once it has gone out it can't change; to post again, add another
Posting node. A scheduled post can be moved or skipped on the board or the Calendar until it
goes. YouTube's notes on a posted upload (it made the video private, or didn't take a thumbnail
or playlist) are on the post's card for the person. A failed post keeps why (Instagram's,
Facebook's, YouTube's or the webhook's answer, or the field at fault, or "The file for this post
is gone: it can't be sent." when its file was deleted): tell the person why; they fix it in the
app (its title, caption or the field at fault) and Retry it. A failed post isn't duplicated.
