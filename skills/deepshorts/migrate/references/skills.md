# Old skills and flavors

Part of the `migrate` guide. Read `writing-skills` too: it says what a good one of each type holds.
Change the form and the tool names; keep the person's method, numbers and words.

## Read it

```text
get_skill(id: "51820377")        → {type: "FLAVOR", version, frontmatter, markdown, files: [{path, size, url}]}
get_skill(id: "51820377", file: "references/look.json")
```

Keep each file's `url`: it's what you send in `files`. For a `FLAVOR`, also
read the format and the style its `metadata.format` and `metadata.style` name (names, not ids: the
org's first, then the global one).

## The frontmatter

| Old | New |
|---|---|
| `name` | `name` (the slug); refused when it's taken: pick another, or leave it out and the title makes one |
| `metadata.title` | `title` |
| `description` | `description`: one paragraph, at most 1,024 characters, what it is and when to use it |
| `metadata.type` | `type`: `media-style`, `motion-graphics`, `flavor` (from `FORMAT`, `FLAVOR`, or a skill the person says is one), `general` for what's neither |
| `metadata.tags` | Left out: put the words people search by in the description |
| `metadata.model` | On a flavor, one line for the person: the model to set in the editor |
| `metadata.agents` | A step that uses an agent node, in words (`agents`) |
| `metadata.format`, `metadata.style` | The format's steps written into the page; the style tagged by its new id |

## The text

| Old type | Keep | Change |
|---|---|---|
| `IMAGE_STYLE` | `## Prompt template` with `{subject}`, `## Guidance` | Reference links out: their pictures go in `files`. A model not offered here (`image`): the nearest, said |
| `MOTION_GRAPHICS_STYLE` | `## Instructions` in full | Sample code in the new form (`references/canvases.md`, "Graphics"), else leave the code out and keep the numbers |
| `FORMAT` | `## Approach`, `## Checkpoints` | Old tools to recipes and tools (below). Its inputs become the form (`writing-skills`, `references/forms.md`), tagged in the page. "Read the canvas", and how to ask, come from the `flavors` skill: leave them out |
| `FLAVOR` | Its `## Instructions` and look | One page: the format's steps, then this flavor's own. A format of ours that has a flavor here (`skill_search`): tell the person a remix of it in the app may be quicker |
| Workflow flavor | The values it saved | A flavor whose page gives them as defaults; what the workflow did is in `get_workflow` and its context, if those tools answer |

| Old in the text | New |
|---|---|
| `generate_image`, `generate_video`, `generate_speech`, `generate_music` | The recipe of the same name; an avatar video is `generate_avatar`, a sound effect `generate_sound` |
| `generate_captions` | `captions` on the voice's recipe; `transcribe` for a recording |
| `generate_lipsync` | `lipsync` on the voice's Audio recipe |
| `extract_frame`, `remove_background` | Recipes of the same name |
| `aspectRatio`, `durationSeconds`, `startImage`, `referenceImages`, `voiceId` | `aspect_ratio`, `duration_seconds`, `start_image`, `reference_images`, `voice_id` |
| `ask_approval`, `ask_user`, `start_agent` | A checkpoint in words (`flavors`); an agent node |
| `write_node`, `edit_node`, `wait_for_nodes`, `run_nodes`, `arrange_canvas` | Say what to make, not the call |
| `script` node, `validate_node`, `save_timeline` | The edit: a timeline, assembled (by a `.timeline.js` when it ships one) |
| `search_library`, `use_library_item`, a library number, `lib://…` | The Library item here, tagged `[@Name](ds://li_…)`, found with `library_search` |
| A `caption_style` preset | The nearest Library caption style (`captions`), with its font and colours in words |
| `skill://graphics`, `skill://editor` and others | `[@Motion graphics](ds://skill/graphics)`, `[@Video editor](ds://skill/editor)`, or nothing |
| `skill://registry/<id>`, a style by name | `[@Title](ds://sk_…)`, the id `skill_save` gave |

## Its files

Send them with the save, in `files` (`writing-skills`, "Files it ships"):

| Old file | Here |
|---|---|
| `assets/*.png`, reference images | `{path: "references/look.png", fromUrl: "<its url>"}` (2 MB; a sound or video 10 MB) |
| `references/look.json`, `*.md` | The same path, `fromUrl`, or `content` when you change it |
| `references/render.js` | `scripts/<name>.timeline.js`, only once rewritten and tried on a canvas (`references/canvases.md`, "Edits"); else the rules it follows, in words |
| `references/*.tsx` | `references/<name>.graphic.tsx` once converted, or a code block in the page |
| `previewUrl`, samples | Samples: the person adds them |

Paths in lower case, 20 at most. A picture over the limit: the person makes it smaller, or leave it
out and say so. A link that no longer answers is an expired file: say which.

## Save and hand over

1. Styles first, then the flavors that use them: a page can be published only after what it tags is.
2. `skill_save` with the text, the `files` and a flavor's `form`. Send a `rejected` file again alone, and fix
   what `problems` lists. The text
   is at most 60,000 characters (the old limit was higher): move long parts into a reference file.
3. Refused for several teams: make a call on a canvas of the right team first, as it says.
4. Give the person each draft's link. They read it, change what they like and **publish it
   themselves**: you can't. Offer to try a flavor's draft with them first (`canvas_create` with
   `draft: true`).
