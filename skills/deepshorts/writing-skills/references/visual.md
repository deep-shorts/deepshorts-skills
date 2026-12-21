# Writing a Visual skill

Part of the `writing-skills` skill. A Visual skill is a look an image or video model draws. These
rules are for Visual skills only; what every type shares is in the guide.

## What it holds

Only these four:

- **The look**: how it looks, in words a model follows (`## Prompt template`, `## Video prompt`,
  `## Guidance`).
- **The model choice**: a `## Tools` part.
- **The steps that belong to this look**, and only those: the style picture first, the start
  image for a clip, references to prepare (a character sheet).
- **The references it ships**, if any (below).

Leave out:

- **"Checks before it ships"**: checking is a reviewer's job.
- **A general Steps section**: the process is the format's or the built-in `image` guide's. Only a
  look whose method is the look keeps a short section, named for what it makes ("Character sheet").
- **Rules against words in the picture** ("no text, letters, signs"): good image models write
  words, and whether words go in by the model or on top is the flavor's or the format's choice. Say
  how words look in this look when they appear.
- **Generic tool facts** (speed, lengths, settings, prices): the built-in guides have them.

## Tools

The recommended tool tag first, with its model in `setup`, and why it suits this look. Then the
other options, each with what it gives on this look. Short options, not orders.

```markdown
## Tools

**Recommended:** [@Picture · Nano Banana 3](ds://tool/image-generation#picture): held the paper edges and the four colours across a set.

**Other options:**

- [@Picture · FLUX 3.1 fast](ds://tool/image-generation#flux-fast): quicker drafts; the shadows come out flatter.
- [@Clip · Omni Flash](ds://tool/video-generation#clip): keeps the stop-motion feel in a clip.
```

```text
setup: [{key: "picture", target: "tool/image-generation", name: "Picture · Nano Banana 3", fields: {model: "gemini-nano-banana-3"}}, …]
```

## Reference pictures

Ship none by default. A whole scene biases every run toward its subject and layout; the run's own
approved style picture is the reference. Ship one only where words alone keep missing the look,
and then as a close-up swatch of the technique (dots, paper grain), never a scene with a subject.

## Example

```markdown
---
name: cut-paper-diorama
title: Cut-paper diorama
description: Layered cut-paper scenes with soft shadows and a warm limited palette. Use for explainer stills and thumbnails that should feel handmade.
type: visual
---

# Cut-paper diorama

A miniature world built from card stock and photographed on a table.

## Prompt template

A cut-paper diorama of {subject}, built from layered matte card stock with visible scissor-cut
edges, soft shadows between the layers, warm light from the left, a palette of cream, terracotta,
teal and mustard, shallow depth of field, photographed from slightly above.

## Video prompt

Slow push-in, the layers drift apart a little to show the depth, small paper elements
sway as if on threads, soft shadows shift with the light, stop-motion feel.

## Guidance

- One clear subject and three to five layers of depth, with empty space at the top for a title.
- Keep to the four palette colours. Vary the framing, not the materials.
- Words, when they appear, are cut from card in the same colours, never printed type.
- Avoid gradients and glossy surfaces.

## Tools

**Recommended:** [@Picture · Nano Banana 3](ds://tool/image-generation#picture): held the paper edges and the four colours across a set.

**Other options:**

- [@Picture · Gemini 3 Pro](ds://tool/image-generation#pro): finer paper texture at 2K.
- [@Clip · Omni Flash](ds://tool/video-generation#clip): keeps the stop-motion feel in a clip.
```
