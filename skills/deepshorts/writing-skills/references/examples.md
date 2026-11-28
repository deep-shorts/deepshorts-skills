# What to write, by type

Part of the `writing-skills` skill. Each example is a whole `skill_save` text. The section names
are what later agents look for; keep them.

## Media style

A look for images and video. `## Prompt template` is one prompt with `{subject}` where the subject goes (other named slots only
for something that really varies), built from the wording the kept prompts share. `## Video prompt` says how a still in this look
moves when it becomes a clip (camera, motion, pace); leave it out for a look used only for
images. `## Guidance`
gives the palette, the composition, the model that worked and, from the rejected takes, what to
avoid. Reference images are files the person attaches in the editor: say which to attach.

```markdown
---
name: cut-paper-diorama
title: Cut-paper diorama
description: Layered cut-paper scenes with soft shadows and a warm limited palette. Use for explainer stills and thumbnails that should feel handmade.
type: media-style
---

# Cut-paper diorama

A miniature world built from card stock and photographed on a table.

## Prompt template

A cut-paper diorama of {subject}, built from layered matte card stock with visible scissor-cut
edges, soft shadows between the layers, warm light from the left, a palette of cream, terracotta,
teal and mustard, shallow depth of field, photographed from slightly above.

## Video prompt

The paper layers drift apart slightly as the camera pushes in slowly, small cut-paper pieces
sway as if on threads, soft shadows shift with the light, stop-motion feel.

## Guidance

- One clear subject and three to five layers of depth, with empty space at the top for a title.
- Keep to the four palette colours. Vary the framing, not the materials.
- `gemini-3-pro-image` at 2K held the paper texture best.
- Avoid gradients, glossy surfaces and text inside the image.

## Reference images

Pass the files in `references/` as `reference_images`: one for the depth and shadows, one for the palette.
```

## Motion graphics

`## Instructions` sets palette, type, surfaces and motion in numbers a later agent can follow
(hex colours, font names, spring settings, seconds). Keep one or two kept graphics as fenced code,
with the words, data and media replaced by placeholders; say the size, length and props they
were checked with. Whatever you keep must follow `graphics-code`.

````markdown
---
name: bold-stat-cards
title: Bold stat cards
description: Dark gradient cards with one huge number that counts up and one yellow accent rule. Use for reels that land one figure at a time, as full-frame beats.
type: motion-graphics
---

# Bold stat cards

One figure per graphic, large enough to read at a glance on a phone.

## Instructions

- Backdrop: gradient `#111827` to `#1f2937` at 160 degrees. Text `#FFFFFF`, muted
  `rgba(255,255,255,0.6)`, accent `#EAB308`, one accent per graphic.
- Barlow Condensed 800 for the figure, about a third of the width. DM Sans 400 for the label.
- The figure counts up over 0.8 s with `Easing.out(Easing.cubic)`; the rule grows from the left
  over 0.4 s after it lands; then the label rises in. Nothing moves after 1.5 s.
- Avoid a second accent colour, icons beside the figure, more than one figure on a card.

## Sample graphic

Reference code to adapt, not to paste. Checked at 1080×1920, 3 s, with
`props: { target: { value: 70, type: "number", description: "Number the figure counts up to" } }`.

```tsx
const { fontFamily: display } = loadFont('Barlow Condensed');
const { fontFamily: body } = loadFont('DM Sans');

// The figure is a named layer drawn by the code (it counts up); a person edits its suffix and its type.
const Figure = Interactive.create({
  componentName: 'Figure',
  schema: { ...Interactive.textSchema, ...Interactive.childrenSchema },
  Component: ({ value, children, style }) => <div style={style}>{value}{children}</div>,
});

export const StatCard = ({ target }) => {
  const frame = useCurrentFrame();
  const { fps, width } = useVideoConfig();
  const count = Math.round(interpolate(frame, [0, 0.8 * fps], [0, target], { extrapolateRight: 'clamp', easing: Easing.out(Easing.cubic) }));
  const grow = spring({ frame, fps, delay: 0.8 * fps, config: { damping: 200 } });
  const rise = spring({ frame, fps, delay: fps, config: { damping: 14 } });
  return (
    <AbsoluteFill style={{ background: 'linear-gradient(160deg, #111827, #1f2937)', justifyContent: 'center', padding: width * 0.08 }}>
      <Figure name="Figure" value={count} style={{ fontFamily: display, fontSize: width * 0.31, fontWeight: 800, color: '#FFFFFF', lineHeight: 1 }}>%</Figure>
      <div style={{ width: width * 0.3 * grow, height: 12, background: '#EAB308', marginTop: 24, marginBottom: 32 }} />
      <p name="Label" style={{ margin: 0, fontFamily: body, fontSize: width * 0.045, color: 'rgba(255,255,255,0.6)', opacity: rise, translate: `0 ${(1 - rise) * 24}px` }}>
        What the figure measures
      </p>
    </AbsoluteFill>
  );
};
```
````

## Brand guide

The brand's rules in numbers and words: colours (hex), fonts, the logo and where it goes, the
voice (how it talks, words it never uses), claims it can and can't make, caption rules. Tag the
brand's Library items (logo, end card) once the person has added them to the Library.

```markdown
---
name: example-brand
title: Example Brand brand
description: Example Brand's colours, type, logo and voice for every reel. Use for any Example Brand video.
type: brand-guide
---

# Example Brand brand

## Look
- Primary `#0B5FFF`, ink `#0E1726`, paper `#F5F7FB`; one accent per frame.
- Headlines Poppins 700; body Poppins 400; Hindi in Mukta.
- The logo on the last card only, bottom centre, on paper.

## Voice
- Calm, plain, numbers first. Hinglish for the voice-over unless the flavor says Hindi.
- Never "guaranteed", "cheapest", "best rate"; always "from" before a rate.

## Claims
- Every rate and price needs a source dated within 30 days, shown at the script checkpoint.
```

## Agent

An agent's instructions: the job it does, how it works, what it answers. Say the model it should
run on if one matters, and which grants it needs (research, library, skills, canvas).

```markdown
---
name: claim-checker
title: Claim checker
description: Checks every factual claim in a script or transcript against current sources and answers a list of right, wrong and unverified claims. Use before voicing an information reel.
type: agent
---

# Claim checker

Model: claude-sonnet-5-5. Grants: research, canvas.

Read the script or transcript you're given. For every figure, date, rate or named fact: find a
current primary source, then answer one line per claim: the claim, right / wrong / not verified,
the correct figure, the source URL and its date. Never guess a figure. End with what you couldn't check.
```

## Flavor

A flavor's page is its steps and stops, written for the agent that runs it:

- `## Approach`: the numbered steps in order, the recipes and models where they matter, the node
  names later steps rely on, and the flow in words or a Mermaid diagram (the reference script is
  written from it).
- `## Checkpoints`: each stop for approval, the node under review, and what a change there would
  waste.
- `## Message to agent`: how approvals and posting are handled.
- The inputs it needs, by name, with a default where one makes sense. The person sets the form
  (Fill in), the Setup (tools, skills, references, Allow edit) and the model in the flavor
  editor: list what you suggest so they can.
- One input per job. When the job is the same and only the file type differs, suggest one file
  input that takes several kinds ("B-roll: images or videos") rather than two inputs; keep a
  file input to file kinds (image, video, audio), never mixed with text or a choice.
- **Only what's its own.** The rules every flavor's run shares live in the built-in `flavors`
  skill, which loads by itself whenever a flavor runs: read the form and the person's message
  first, their instructions win over the page's defaults, say this run's plan in one line, the
  Input node and its files, running scripts by name. Don't repeat them: no examples of a message
  overriding a step, no Input node mechanics. Write the page's own steps, defaults and stops; for
  what a run may leave out, name the steps ("the research can be skipped"), not how to ask.

````markdown
---
name: numbered-tips-reel
title: Numbered tips reel
description: Turn a topic into a narrated 30 to 45 second reel of numbered tips, one image per tip, with captions. Use for tips and listicle reels.
type: flavor
---

# Numbered tips reel

The voice sets every timing and the script decides what each image shows, so the person checks
the script before anything is built on it.

Inputs: `topic` (required), `tips` (default 3), `voice` (a Library voice).

## Approach

1. Read the Input node. Research the topic when the tips make factual claims; keep sources.
2. Write the script node: a hook, then one sentence per tip, about 140 words a minute.
3. Voice it (`generate_speech` with `captions` on its recipe: its words come with it).
4. One image per tip (`generate_image`, 9:16), sharing one look; a number card graphic per tip.
5. The edit: each tip's image under its words, the number card as the tip starts, captions on top. Render.

```mermaid
flowchart LR
  input --> research --> script --> voice["voice and its words"]
  script --> images
  voice --> edit
  images --> edit
  edit --> render
```

## Checkpoints

- **The script**, before the voice: new words mean paying for speech again, and every timing moves.

## Message to agent

Ask before posting. Otherwise carry on without asking.
````
