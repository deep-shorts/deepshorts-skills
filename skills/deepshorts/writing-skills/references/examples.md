# What to write, by type

Part of the `writing-skills` skill. Each example is a whole `skill_save` text. The section names
are what later agents look for; keep them.

## Visual

Its rules and a whole example: `references/visual.md`.

## Motion graphics

Its rules, the page order and the theme: `references/motion-graphics.md`.

## Brand kits

The brand's rules in numbers and words: colours (hex), fonts, the logo and where it goes, the
voice (how it talks, words it never uses), claims it can and can't make, caption rules. Tag the
brand's Library items (logo, end card) once the person has added them to the Library.

```markdown
---
name: example-brand
title: Example Brand brand
description: Example Brand's colours, type, logo and voice for every reel. Use for any Example Brand video.
type: brand-kits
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
- The inputs it needs, by name, with a default where one makes sense; the form itself goes in
  `form` (`forms.md`). The person sets the Setup's Allow edit and the model in the flavor editor: say
  what you suggest.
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
