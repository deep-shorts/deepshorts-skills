---
name: image
description: Making images on a DeepShorts canvas with the generate_image recipe - choosing among gemini-nano-banana-3 (the default), flux-3.1, gemini-3-pro-image, gemini-3.1-flash-image, gpt-image-2.6-flare, gpt-image-2.6-sunburst, gpt-image-2, gpt-image-2.5-sunburst, seedream-5.5, seedream-5.0-flash, flux-3-klein and grok-imagine-image-2, aspect ratios and resolutions, reference images from nodes, the Library or links, applying a Visual skill, getting variety across a set of scenes, and the upscale_image and extract_frame recipes; segment boxes over an image in references. Read before placing your first image recipe.
metadata:
  version: "8"
---

# Images

In an installed copy: if a tool refuses something this guide says, see *When something is refused* in the DeepShorts skill.

An image is a node with a `generate_image` recipe, placed as a Draft with `canvas_edit` and run
with `run` (read `canvas` first). It lands as an `image` node with a link, its size and a 540-wide
still.

```text
  <image name="scene_1" tool="generate_image" model="gemini-nano-banana-3" prompt="A young professional at a Mumbai café table, laptop open to a loan calculator, warm morning window light, 35mm, shallow depth of field" aspect_ratio="9:16" resolution="2K" reference_images={[@hero]} />
```

That line is for `canvas_edit`. In a `canvas_script` the same image is a recipe, its attributes under
`settings` and nodes by id:

```js
canvas.add("image", { group: "Visuals", name: "scene_1", recipe: {
  tool: "generate_image", model: "gemini-nano-banana-3", prompt: "A young professional at a Mumbai café table, …",
  settings: { aspect_ratio: "9:16", resolution: "2K", reference_images: ["@n_h7c2x9ed"] } } });
```

| Setting | Notes |
|---|---|
| `prompt` | Required. Words with tags to other nodes' text in braces, filled when the run starts: `prompt="Watercolor, soft light. {@prompts.scene_1}, wide shot."`. A whole link still reads: `prompt={@prompts.scene_1}` |
| `aspect_ratio` | `9:16` for reels and Shorts, `16:9` for YouTube and slides, `1:1` or `4:5` for feed posts. Each model has its own list |
| `resolution` | `1K`, `2K`, `4K` (Flash also `512`; FLUX models also steps between, such as `1.5K`, about 2 megapixels). Left out: the model's default |
| `reference_images` | Image nodes and Library images, nodes first: `{[@hero, "ds://library/li_m4q8z2rw"]}` (a Library item by its id, no node placed). Both count: Gemini up to 14, FLUX 3.1 and FLUX.3 Klein up to 10; the others: `references/models.md`. Any other file: `upload_media`, then link its node; a web link is refused |
| `quality` | GPT Image models: `low`, `medium` (default), `high`; 2.5 and 2.6 also `xhigh` and `max`. `grok-imagine-image-2`: `low` or `medium` |
| `mode` | `flux-3.1`: `quality` (default) or `fast` (quicker, about half the price) |
| `background` | `gemini-nano-banana-3`, GPT Image 2.6, `seedream-5.5` and `seedream-5.0-flash`: `auto`, `opaque` or `transparent` (a cut-out PNG). `gpt-image-2`: `auto` or `opaque` only |

A setting the model doesn't take is refused before the Draft exists, naming the allowed values.
Every model's list: `references/models.md`.

## Choosing a model

| Need | Model |
|---|---|
| The default: any image, up to `4K`, up to 14 references; keeps a character, a face or a product the same across poses and edits; a transparent background (stickers, cut-outs, logos) | `gemini-nano-banana-3` |
| A look made from words alone (a drawn, painted or paper style), many takes: `mode="fast"` to try, `quality` for the kept set | `flux-3.1` |
| The highest quality from Google: legible text, product shots, a style that must come from reference pictures and keeps missing on the default | `gemini-3-pro-image` |
| Many quick drafts, `512` previews, very wide or tall banners (`4:1`, `1:8`) | `gemini-3.1-flash-image` |
| Fast everyday images from OpenAI | `gpt-image-2.6-flare` |
| Precise edits to an image across several rounds | `gpt-image-2.6-sunburst` |
| Text in the image | `gpt-image-2` |
| The cheapest good image; editing one image while keeping it recognisable | `seedream-5.5` |
| The most detail OpenAI gives: dense layouts, a hero image (`quality="xhigh"` or `"max"`) | `gpt-image-2.5-sunburst` |
| A quick, cheap image with a transparent background | `seedream-5.0-flash` |
| A second look from another maker: photoreal people and scenes | `grok-imagine-image-2` |
| The newest FLUX: fine detail and typography up to `4K`, up to 10 references, a `fast` mode | `flux-3.1` |
| The cheapest image of all: drafts and many variations | `flux-3-klein` |

Images take 5 to 45 seconds each and always come back running: place the set, run it, wait
`checkAfterSeconds`, then `run_status`.

## A set of scene images

Place every scene in one edit and run them together; scenes with no links between them run at once.

```text
canvas_edit({canvas: "s_k3f9qm2t", run: true, message: "Scene images 1 to 3", edits: [{
  old: '  <group name="Visuals" id="g_c8w3t5ma">',
  new: '  <group name="Visuals" id="g_c8w3t5ma">\n    <image name="scene_1" tool="generate_image" model="gemini-nano-banana-3" prompt="Wide shot of a Delhi showroom at dusk, one electric SUV under soft spotlights, reflections on a polished floor" aspect_ratio="9:16" reference_images={[@ev_ref]} />\n    <image name="scene_2" tool="generate_image" model="gemini-nano-banana-3" prompt="Close-up over the shoulder: a hand holding a phone showing an EMI table, the total circled in red, café table, morning light" aspect_ratio="9:16" />\n    <image name="scene_3" tool="generate_image" model="gemini-nano-banana-3" prompt="Top-down view of a family loading groceries into the same SUV in a housing society parking lot, late afternoon" aspect_ratio="9:16" reference_images={[@ev_ref]} />'}]})
→ {applied: [...], run: {run: "rn_…", state: "running", etaSeconds: 30, checkAfterSeconds: 30, …}}
```

## Getting variety

A set of images that all look alike reads as generic.

- **Vary the shot** from one image to the next: framing (close-up, medium, wide, top-down, over
  the shoulder), lens (24mm wide, 50mm, 85mm and up, macro) and light (golden hour, overcast,
  hard noon sun, neon at night, window light). Write them into each prompt.
- **Hold what must stay the same** with `reference_images`: the product, the presenter, the
  palette. Link the same reference node from every scene.
- **Never ask for a variation with only `fresh: true`** or the same prompt: the take comes out
  nearly the same. Change the prompt, and give a take you'll keep beside the original its own
  name (`hero_b`).
- Indian settings read as real when they're specific: the city, the street, the vehicle, the
  clothes, the light. Generic "Indian street" prompts give clichés.

## Text in images

Short words render well on `gemini-3-pro-image` and `gpt-image-2`; long sentences, prices and
non-Latin scripts (Devanagari, Tamil) often come out wrong. Put any figure or sentence the viewer
must read into a graphic or caption instead, and check what's in the image with `node_look`.

## Applying a Visual skill

When the person names a look ("flat finance", "our brand illustrations"), or images keep coming
out generic, find a style (see `skills`):

```text
skill_search({type: "visual", query: "finance"}) → flat-finance
skill_get({skill: "flat-finance"})                     → its Prompt template, Guidance, files
```

1. **A style picture first:** fill the prompt template for the main subject (its look block word for
   word, `{subject}` and any other slot filled) with the model its Tools part recommends. Show it to
   the person and wait for their OK before making more.
2. **Shots from it:** pass the approved style picture as `reference_images` and say what to take from
   it ("the look: line, paint, palette, texture; not the subject, the layout or the place"). Give
   every shot its own place and camera, so the reference's layout isn't copied. A linked picture
   still carries its layout: write where things sit into each shot's prompt, and when the style
   picture already holds the shot's subject or place, link the character sheet alone.
3. **A recurring character:** one fixed sentence (shape, clothes and their colours) pasted word for
   word into every prompt; a character sheet, if the style has a template for one, linked too.
4. If the style ships reference images, bring them onto the canvas once (`node_write(fromUrl)` with
   each file's url, in a References group) and link them as its text says.
5. Follow its guidance (palette, composition, what to avoid); a clip comes last, from an approved
   shot, with the style's Video prompt (see `video`).
6. Name the style in the nodes' `context` or the edit's `message`, so later work can match it.

## Editing an image

There is no separate edit recipe: an edit is a `generate_image` with the picture to change as the
only `reference_images` and a prompt saying what changes and what stays ("Keep the drawing
exactly; change the background to cobalt"). A skill's or flavor's image-edit tag
(`ds://tool/image-edit`) means this line, on the model it names.

## Other image recipes

| Recipe | Line | Use |
|---|---|---|
| `upscale_image` | `<image name="hero_large" tool="upscale_image" model="recraft-crisp-upscale" image={@hero} />` | A sharper, larger copy of a finished image (a thumbnail, a 4K frame). `gemini-nano-banana-3-upscale` with `resolution="2K"` or `"4K"` picks the size; `topaz-image-upscale` makes it 2, 4 or 6 times larger |
| `extract_frame` | `<image name="scene_3_frame" tool="extract_frame" video={@scene_3_clip} at_ms={1200} />` | One frame of a video as an image: a start image for the next clip, a thumbnail, a picture to draw boxes on. Never to look at a moment yourself: `node_look` shows it to you and leaves nothing on the canvas. `at_ms` is from the clip's start, before its `durationMs` |

## Looking at results

`node_look({canvas, node: "n_p4w8d2nh", count: 1})` shows the image to you. Look when it
matters: text in the image, a product's shape, a crop for 9:16. Don't look at every image.

Segment boxes (crop boxes over a scene's image for a zooming or animated scene):
`references/segments.md`.
