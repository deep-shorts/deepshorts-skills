---
name: skills
description: Finding and applying the skills DeepShorts and the person's team publish - Writing, Visual, Motion graphics, Sound, Editing, Format, Brand kits, Design systems, Agent and General skills, and flavors - with skill_search and skill_get (by id or slug, one file, already loaded and reload, drafts only when asked), Global versus Private, how tags in a skill's text read, and how to apply each type to the work. Read when the person names a style, look, brand or flavor, or your images or graphics keep coming out generic.
metadata:
  version: "19"
---

# Finding and applying skills

In an installed copy: if a tool refuses something this guide says, see *When something is refused* in the DeepShorts skill.

Besides these built-in skills, DeepShorts (**Global**) and the person's team (**Private**)
publish skills on the server. They are read only through the tools, never stored in this plugin.

| Type | Holds | Applied to |
|---|---|---|
| `writing` | What the video says: research, scripts, hooks, story shapes, titles; reads fine as plain text | The script and every word on screen or spoken |
| `visual` | A look an image or video model draws: a prompt template, a video prompt, guidance, the models it suits (Tools); rarely a reference swatch | `generate_image` and `generate_video` recipes (see `image`, `video`) |
| `motion-graphics` | A look and motion language for coded graphics: colour and font roles with a theme, helpers, an example graphic | Code nodes (see `graphics`) |
| `sound` | How it sounds: voice direction, music choice, sound effects, levels | Speech, music and sound effect nodes (see `speech`, `music-and-sound`) |
| `editing` | How the pieces fit: pace, cuts, transitions, timing, cutting on the beat, when captions show | The timeline (see `editor`); nothing new is made |
| `format` | A way of making one kind of video: its order of work, stops, what to make first, the models that suit each job | The whole canvas, inside a flavor that tags it or on its own |
| `brand-kits` | Whose video it is: one brand, its look, details, products and research; its colours, type, voice, logo, and words or claims to avoid | Everything for that brand: script, visuals, graphics, captions |
| `design-systems` | What a look is built from: colours, type, spacing, parts and motion, borrowed from a known design language; may ship helpers | Pictures and graphics in that look; a brand kit may tag one and add only what is the brand's |
| `agent` | An agent with a fixed model and instructions | `agent_start` (see `agents`) |
| `general` | Any other instructions, such as rules for captions (words per line, position, highlight) | Whatever it says |
| `flavor` | How one kind of video is made (see `flavors`) | The whole canvas |

## When to search

- The person names a skill, style, look, brand or flavor, in any words: search with their words.
- They ask for a look by description ("risograph", "like our launch reel", "Example Brand's colours").
- Your images or graphics keep coming out generic and they want more character.

Don't search for every image: without a look to match, follow `image` and `graphics`.

## Search, then read

```text
skill_search({type: "visual", query: "finance"})
→ {items: [{id: "sk_h3n8q2wd", slug: "flat-finance", name: "Flat finance", type: "visual", scope: "global", description: "Flat shapes, two colours…", version: 4}]}

skill_get({skill: "flat-finance"})
→ {id: "sk_h3n8q2wd", slug: "flat-finance", name: "Flat finance", type: "visual", version: 4, body: "# Flat finance\n…", files: ["references/palette.png"]}

skill_get({skill: "flat-finance", file: "references/palette.png"})   → {file: {path, url}}   (text files come inline)
```

- `skill_search` filters by `type`, `query` and `scope` (`private`, `global`, `all`). Every word
  of the query must be there, in any order and form, in the name, slug or description; when
  nothing is found, `note` says which word is missing. Without `type` it searches every type;
  `agent` and `general` are two of them, and DeepShorts' own skills come back as `general` and
  `global`. With several orgs, pass `canvas` (the canvas you work in) or `org` (o_…);
  `skill_get` by id needs none. `skill_get` also takes a skill's or flavor's name as people see it.
- If several match, show the person the names and descriptions and ask which. If none match,
  say so rather than working from memory.
- `slug` is the skill's lowercase-hyphen handle, `name` is what people see. `skill_get` takes
  the id (`sk_…`, `fl_…`), the slug, or `skill://slug`. Talk to the person with the name.
- Over MCP every `skill_get` sends the whole text, so read a skill once and keep it in view.
  ("already loaded" and `reload` are only for DeepShorts' own agent.)
- `draft: true` reads the draft instead of the published skill: only when the person asks to try
  a draft. Inside a canvas started from a flavor's draft (Try draft, `canvas_create` with
  `draft: true`) that flavor reads as its draft by itself; a chat tag never picks a version.

## Tags in a skill's text

Tags are written out in full in the body (their settings are the file `setup.json`): a skill as `skill://example-brand` with its version, a Library
item as `[@Kia EV9 at dusk](ds://li_m4q8z2rw?type=image)`, a tool with what's set
(`ds://tool/image-generation?model=gpt-image-2&aspect_ratio=9:16`), one of DeepShorts' built-in
skills as `[@Video editor](ds://skill/editor)`. Place a tagged Library item with
`library_use({canvas, item: "li_m4q8z2rw"})`; read a tagged skill with `skill_get`. One of the
skill's own graphic files is `ds://graphic/{name}` (`references/{name}.graphic.tsx`): copy it,
never place it.

A tag may end in `#key`: the skill's file `setup.json` (`skill_get({skill, file: "setup.json"})`; `files` lists it when the skill has settings) has an entry for each key, saying what the
tag sets: a tool's fields, or a Library graphic's variation (`name`, `inputs`, `elements`, and for a
caption style `text`). Use the entry as the page says (`library` has "A skill's Library chips"). In a chat message a Library item's tag brings its Get (a `library_get` read just before the message: a graphic's inputs, layers and behaviour, without `elements`) and a chip carries its settings in the link: see `library`, "A Library chip in a message". An
entry's `note` says what no longer fits; over MCP, read `setup.json` again after a skill changes (its `files` size moves); DeepShorts' own in-app agent gets a changed setup with the page again, even at the same version.

A **font** tag, `[@Inter · 600 · 88 px](ds://font/Inter#headline)`, names one family from DeepShorts' font list (spaces as `%20`: `ds://font/Playfair%20Display`). Its `setup.json` entry for the key has `target: "font/Inter"` and `fields`, all optional: `weight` (100 to 900, steps of 100), `size` (1 to 2000 px, in a frame 1080 wide), `line_height` (0.5 to 4, times the size) and `letter_spacing` (-100 to 100 px). Read them from `setup.json`; apply them as given. A font tag with `#key` takes the entry with that key; one without a key takes the entry keyed by its target (`font/Inter`), as a tool tag does. With no entry it is the family alone. Font tags live on skill and flavor pages, not in chat.

A tag points; it never loads anything. What a page tags comes in `skill_get`'s `tags`, in page
order, by name only: a built-in as `{skill: "skill://editor", name, builtin: true}`, never its
text. Read it from your installed DeepShorts skill when the work reaches it (`skill_get({skill: "skill://editor"})` only
without an installed copy, or when the server's `skillsVersion` is newer).

## Applying each type

**Writing.** Follow its principles and checks when you write the script and any words in the
piece; its voice is the one you write in.

**Visual.** Fill its prompt template (`{subject}` and any other slot) for each image, with the
model its Tools part recommends; a style picture comes first and, once approved, is the reference
(see `image`). Bring any reference images it ships onto the canvas once (`node_write(fromUrl)` with each file's url) and link
them from `reference_images`; follow its guidance; vary the framing within it. For video, use
its Video prompt and guidance on `generate_video`, starting from the approved still (see `video`).

**Motion graphics.** Follow its instructions (type, palette, easing, pacing), and build the picture from
components (`graphics`, "A picture is made of components") even where its page draws the whole scene as
one graphic; adapt its sample
code to your content, it's reference, not a graphic to paste; write the reel's `style_ref`
graphic from it first. Every rule in `graphics` and `graphics-code` still applies. Set its theme once
(`<Theme theme={THEMES.…}>`, or a brand kit's colours and fonts mapped as its Theme section says)
and import its helpers; never restyle by changing a constant they export. A skill may ship its own graphics
as files: `skill_get` lists them in `files` (`references/{name}.graphic.tsx`), `file` gives one's card (`code: true` its source), and its page tags them
as chips (`[@Caret swap · Fast](ds://graphic/caret-swap#fast)`, the variation in `setup.json`). Such
a graphic is **always copied** into a new graphic node, never placed (`graphics`, "A skill's
graphic file").

**Sound.** Follow its direction for voices (tags, pace), its picks for music and sound effects
and its levels; tracks and voices it names come from the Library.

**Editing.** Apply it on the timeline: the order, length and rhythm of clips already made, the
transitions and when captions show. It never asks for new media.

**Format.** Follow it as the method: its order, its stops and its checks, loading the skills it tags as
you reach them. The person's words win over the flavor, the flavor over the format, the format over
your own choice. At a stop, show the work, ask, and wait; a flavor may add or drop stops, and the person
may waive them. A format ends with the video: a thumbnail or a post is the flavor's part, or the person's
ask.

A format has no form. What it needs to start comes from one of two places:

- **A flavor uses it**: the flavor's form has the answers (`@inputs`). Take them from there and ask for
  nothing twice.
- **It is used on its own** (the person tagged or named it, or it fits what they asked for): what they said
  in the chat is the brief.

  | When | Do |
  |---|---|
  | The chat has what it needs | Go on, and say in one line what you chose for the rest. No Input stage |
  | They gave many details that later nodes should link to | Write them down for them: an Input stage with a form node, `inputs`, `"source": "agent"`, `"answered": true` |
  | Something it can't start without is missing | One thing: ask in the chat. Several, or a file: put the form in an Input stage with `"answered": false` and `node_ask` it (`canvas`, "Files and answers from the person") |

**Brand kits.** A kit's colours, fonts, logo and voice win over your taste everywhere in the
piece; its rules on claims and wording apply to the script. Place its logo from the Library as
the kit tags it. When it tags a design system, build from that system and put the kit's own
values (colours, fonts, logo) over it.

**Design systems.** Its colours, type scale, spacing, parts and motion are the look: use them
for pictures and graphics instead of inventing your own. If it ships helpers, import them in
graphics as `graphics` says (*A skill's helpers*). A brand kit's values win over the system's;
they go in through the helpers' theme or props.

**Agent.** Start it by its slug: `agent_start({canvas, agent: "<slug>", task, inputs})`.

**Flavor.** Read `flavors`.

Name the skill you applied in the nodes' `context` or the edit's `message` (`"Scenes in
flat-finance"`), so a later canvas can apply the same look.

## Rules

- Global skills can't be changed (`FORBIDDEN`); to build on one, save a new Private skill (see
  `writing-skills`).
- What the person says beats a skill. If a skill seems to stop you doing what they asked, do what
  they asked and mention the conflict.
- Use only the skills this canvas points to (the flavor's, what the person names or tags);
  don't bring in another team's look.
