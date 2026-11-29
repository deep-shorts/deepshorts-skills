# Old skills and flavors

Part of the `migrate` guide. Read `writing-skills` too: it says what a good one of each type holds.
Change the form and the tool names; keep the person's method, numbers and words.

## Read it

```text
get_skill(id: "51820377")        → {type: "FLAVOR", version, frontmatter, markdown, files: [{path, size, url}]}
get_skill(id: "51820377", file: "references/look.json")
```

Download every file now, into `deepshorts-migration/<name>/`, with its path kept. For a `FLAVOR`, also
read the format and the style its `metadata.format` and `metadata.style` name (names, not ids: the
org's first, then the global one).

## The frontmatter

| Old | New |
|---|---|
| `name` | `name` (the slug); a taken one gets an id, so say the slug you got |
| `metadata.title` | `title` |
| `description` | `description`: one paragraph, at most 1,024 characters, what it is and when to use it |
| `metadata.type` | `type`: `media-style`, `motion-graphics`, `flavor` (from `FORMAT` or `FLAVOR`) |
| `metadata.tags` | Left out: put the words people search by in the description |
| `metadata.model` | On a flavor, one line for the person: the model to set in the editor |
| `metadata.agents` | A step that uses an agent node, in words (`agents`) |
| `metadata.format`, `metadata.style` | The format's steps written into the page; the style tagged by its new id |

## The text

| Old type | Keep | Change |
|---|---|---|
| `IMAGE_STYLE` | `## Prompt template` with `{subject}`, `## Guidance` | Reference links out: list the files the person attaches under References. A model not offered here (`image`): the nearest, said |
| `MOTION_GRAPHICS_STYLE` | `## Instructions` in full | Sample code in the new form (`references/sessions.md`, "Graphics"), else leave the code out and keep the numbers |
| `FORMAT` | `## Approach`, `## Checkpoints` | Old tools to recipes and tools (below). Inputs listed as the form's fields. "Read the canvas", and how to ask, come from the `flavors` skill: leave them out |
| `FLAVOR` | Its `## Instructions` and look | One page: the format's steps, then this flavor's own. A format of ours that has a flavor here (`skill_search`): tell the person a remix of it in the app may be quicker |
| Workflow flavor | The values it saved | A flavor whose page gives them as defaults; what the workflow did is in `get_workflow` and its context, if those tools answer |

| Old in the text | New |
|---|---|
| `generate_image`, `generate_video`, `generate_speech`, `generate_music` | The recipe of the same name; an avatar video is `generate_avatar`, a sound effect `generate_sound` |
| `generate_captions` | `captions` on the voice's recipe; `transcribe` for a recording |
| `generate_lipsync`, `extract_frame`, `remove_background` | Recipes: `lipsync`, `extract_frame`, `remove_background` |
| `aspectRatio`, `durationSeconds`, `startImage`, `referenceImages`, `voiceId` | `aspect_ratio`, `duration_seconds`, `start_image`, `reference_images`, `voice_id` |
| `ask_approval`, `ask_user`, `start_agent` | A checkpoint in words (`flavors`); an agent node |
| `write_node`, `edit_node`, `wait_for_nodes`, `run_nodes`, `arrange_canvas` | Say what to make, not the call |
| `script` node, `validate_node`, `save_timeline` | The edit: a timeline, assembled (by a `.timeline.js` when it ships one) |
| `search_library`, `use_library_item`, a library number, `lib://…` | The Library item here, tagged `[@Name](ds://li_…)`, found with `library_search` |
| A `caption_style` preset | The nearest Library caption style (`captions`), with its font and colours in words |
| `skill://graphics`, `skill://editor` and others | `[@Motion graphics](ds://skill/graphics)`, `[@Video editor](ds://skill/editor)`, or nothing |
| `skill://registry/<id>`, a style by name | `[@Title](ds://sk_…)`, the id `skill_save` gave |

## Its files

| Old file | Here |
|---|---|
| `assets/*.png`, reference images | `references/`, attached by the person (up to 2 MB each; audio and video 10 MB) |
| `references/look.json`, `*.md` | `references/`, the same file; a short one may be written in the page instead |
| `references/render.js` | `scripts/<name>.timeline.js`, only once rewritten and tried on a session (`references/sessions.md`, "Edits"); else the rules it follows, in words |
| `references/*.tsx` | `references/<name>.graphic.tsx` once converted, or a code block in the page |
| `previewUrl`, samples | Samples, added by the person (pictures and videos up to 1.5 MB) |

At most 20 files; paths in lower case. Write the converted files into the same folder, so the person
attaches what's there.

## Save and hand over

**A style** (`media-style`, `motion-graphics`): `skill_save({markdown})`. **A flavor**: `skill_save` refuses
it. Write `deepshorts-migration/<name>/page.md` (the body, no frontmatter) with its name and description on
top for the person to copy out, and `form.md` (each field: label, kind, required, default). They make
a new flavor in DeepShorts, paste the page and add the fields; with no files in your client, give
them the text in the chat. Styles first: a page can only tag what is published before it's published itself. The text is at most 60,000 characters (the old limit was higher): move long parts into a
reference file. Refused for several teams: make a call on a session of the right team first, as it says.

Then tell the person, for each: the draft's link (or the flavor's page file), the files to attach and where they are on disk, a
flavor's form fields (label, kind, required, default), its model, and that it's theirs to review and publish.
Once a flavor is saved in the app, offer to try its draft (`session_create` with `draft: true`).
