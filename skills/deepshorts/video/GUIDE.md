---
name: video
description: Making video on a DeepShorts canvas - the generate_video recipe (gemini-omni-1.2-flash, veo-3.1, veo-3.1-fast, veo-3.1-lite, kling-v4.0, kling-v4.0-flash, seedance-2.6, seedance-2.6-flash, seedance-2.5, minimax-h3, minimax-h3-lite, happywan, grok-imagine-video-1.5-lite) and its modes from text, start and end images, references, a video to edit; applying a Visual skill; durations, aspect ratios, resolutions and native audio; talking avatars with generate_avatar (kling-avatar-v2, p-video-avatar, p-video-2-pro-avatar, heygen-avatar-6-turbo); and the remove_background recipe. Read before placing your first video or avatar recipe.
metadata:
  version: "11"
---

# Video

In an installed copy: if a tool refuses something this guide says, see *When something is refused* in the DeepShorts skill.

A clip is a node with a `generate_video` recipe, placed as a Draft with `canvas_edit` and run
(read `canvas` first). Video takes one to three minutes a clip, so place every clip of a scene
set, run them together, and do other work while they render.

```text
  <video name="scene_1_clip" tool="generate_video" model="veo-3.1-fast" prompt="Slow push-in on the SUV under showroom spotlights, reflections sliding across the floor" start_image={@scene_1} aspect_ratio="9:16" duration_seconds={6} generate_audio={false} />
```

That line is for `canvas_edit`. In a `canvas_script` the same clip is a recipe, its attributes under
`settings` and nodes by id:

```js
canvas.add("video", { group: "Clips", name: "scene_1_clip", recipe: {
  tool: "generate_video", model: "veo-3.1-fast", prompt: "Slow push-in on the SUV under showroom spotlights, …",
  settings: { start_image: "@n_k3f9qm2t", aspect_ratio: "9:16", duration_seconds: 6, generate_audio: false } } });
```

## The mode comes from what you set

| You set | Mode |
|---|---|
| `prompt` only | Text to video |
| `start_image` | Image to video: the image is the first frame (the usual way: make the scene image first, check it, then animate it) |
| `start_image` + `end_image` | From one frame to another (a before and after, a transition) |
| `reference_images`, `reference_videos` | A character, product or style held across the clip |
| `video` | Edit or extend a video (Omni): "make the background a Mumbai street at night" |
| `reference_audios` | Motion and timing guided by audio (Seedance, MiniMax H3) |

**Omni's `task` (Mode).** Left out, it is `auto`: Omni reads the mode from the prompt and the
inputs, so say what each one is for ("start from this picture", "keep this product's look").
Name a mode only when Omni reads it wrong; a named mode takes only its own inputs, and anything
else is refused before a credit is spent:

| `task` | Takes |
|---|---|
| `auto` (the default) | any of them |
| `text_to_video` | the prompt only |
| `image_to_video` | `start_image` (needed), `end_image` |
| `reference_to_video` | `reference_images` (needed, up to 6) |
| `edit` | `video` (needed, up to 15 s), `reference_images`; no `duration_seconds`: it keeps its clip's length |
| `extend` | `video` (needed), `reference_images`; `duration_seconds` is what it adds, 3 to 10 s (30 s in all) |

With `start_image` set, most models follow the image's shape; still set `aspect_ratio` to match.
Media settings take node links first (see `canvas` "Inputs"). A timeline's render is a video too:
link `@edit.video` (`video={@edit.video}`), never the timeline itself.

## Choosing a model

Unsure? `gemini-omni-1.2-flash`. Take another only for a reason in this table, for that shot
alone; a look's own page wins when it names a model it was tested with.

| The shot | Model |
|---|---|
| Anything not below: one person doing one thing, an object that builds itself, a clip to edit or extend, up to 6 references, 3 to 15 s | `gemini-omni-1.2-flash` |
| One picture turning into another (`start_image` and `end_image`) | `kling-v4.0`; `happywan` for less. Omni only cross-faded in our test |
| Movement or a camera move taken from a video (`reference_videos`); a face Omni got wrong twice | `kling-v4.0`, or `kling-v4.0-flash` for less (it takes no end picture) |
| Hands making something, step by step | `happywan` |
| A fight, sport, dance, a chase | `seedance-2.6-flash`; `seedance-2.6` for the hero shot. Neither takes a real person as a reference |
| One take longer than 15 s, or many references of the same person | `happywan` (up to 45 s, also extends a clip) |
| Something must stay still or stay out of the picture | `veo-3.1-fast` with a `negative_prompt`; look at the middle frames |
| Many simple shots, or drafts, for little | `grok-imagine-video-1.5-lite` (one start picture, no references); `minimax-h3-lite` with references |
| Sharp 2K | `minimax-h3` |

`veo-3.1` costs the most and newer models now rank above it: only when the person asks for it.

Limits per model (durations, resolutions, references): `references/models.md`.

## Settings that matter

- **`duration_seconds`**: Veo takes 4, 6 or 8 (only 8 with `reference_images`); Omni 3
  to 15 (with both `start_image` and `end_image` 3 to 10; an Omni edit keeps its clip's
  length, so leave it out; to choose what an extension adds, set `task="extend"`); Kling 4.0
  3 to 30 (Flash to 20), Seedance 4 to 30, MiniMax H3 4 to 15. B-roll
  under a voice is usually 4 to 6 s a shot; plan the clip to the line it covers. With nothing
  else to go by, 4 s.
- **`generate_audio`**: on by default for Veo, Seedance and MiniMax H3. Set `generate_audio={false}`
  whenever a voice-over or music goes under it: the clip's own sound would fight it, and on Veo
  it doubles the price. `gemini-omni-1.2-flash` always has sound: it has no such setting (it's
  refused), so for a silent clip mute it in the editor.
- **How long it takes:** a clip usually takes 1 to 3 minutes and sometimes up to 10 (Omni most of all);
  start the clips together and keep working, and never promise the person a time.
- **A cut-out start or end picture.** A see-through background (a mascot made with
  `background="transparent"`) can start the clip on black, then jump to a background the model
  invents. Omni puts a cut-out on white itself. Veo does too on Google's own route, but when
  Google is busy it can go to one that reads the picture as it is; so for Veo and every other
  model, put it on a background first: the pose on its scene, or on a flat colour (`estimate` and
  `run` warn when one isn't).
- **`resolution`**: 720p is the default and enough for most reels; 1080p for a hero shot. A 4K
  video asks for consent (`NEEDS_CONFIRM`): ask the person with the cost first.
- **`negative_prompt`** (Veo): what to keep out ("text, logos, extra people").
- Write motion into the prompt: the camera (push-in, pan, orbit, handheld), the subject's action,
  the pace. One clear action per clip works better than a story.

## Applying a Visual skill

When the person names a look, or the stills follow a Visual skill, find it with
`skill_search({type: "visual", query: "…"})` and read it with `skill_get` (see `skills`).
Use its Video prompt and its guidance for the clip's `prompt`, and start from the approved still
(`start_image`), so the clip keeps the look the image already has.

## A scene set

```text
canvas_edit({canvas: "s_k3f9qm2t", run: true, message: "Clips for scenes 1 and 3", edits: [{
  old: '    <image name="scene_3" id="n_r6v3m8tz" tool="generate_image"',
  new: '    <video name="scene_1_clip" tool="generate_video" model="gemini-omni-1.2-flash" prompt="Slow push-in on the SUV, spotlights flicker on one by one" start_image={@scene_1} aspect_ratio="9:16" duration_seconds={5} />\n    <video name="scene_3_clip" tool="generate_video" model="gemini-omni-1.2-flash" prompt="The family closes the boot and walks off frame, camera holds" start_image={@scene_3} aspect_ratio="9:16" duration_seconds={5} />\n    <image name="scene_3" id="n_r6v3m8tz" tool="generate_image"'}]})
→ {run: {state: "running", etaSeconds: 110, checkAfterSeconds: 110, …}}
```

If a scene image is still a Draft, it joins the run and goes first. Wait `checkAfterSeconds`,
then `run_status` (the `canvas` skill, Waiting); a clip that fails says why (a setting, a
refusal by the provider's safety filter): run that clip again with the prompt or the model
changed in that run (`canvas_edit` with `run: true`, or `run` with `changes`).
Run as it is, it sends the same request again.

Clips for one reel should share a look: link the same reference image or product shot from each,
and keep the same model across a scene set.

## Talking avatars: generate_avatar

A face image plus speech makes a talking video; its length follows the audio. Make the speech
first (see `speech`) and link it.

```text
  <video name="presenter" tool="generate_avatar" model="kling-avatar-v2" start_image={@presenter_face} audio={@voiceover} mode="std" prompt="Calm, friendly, small hand gestures, looking into the camera" />
```

| Model | Takes | Use |
|---|---|---|
| `kling-avatar-v2` | `start_image`, `audio` (both required), `prompt`, `mode` std or pro | The default; pro for a hero piece |
| `p-video-avatar` | `start_image` required; `audio`, or `voice_script` to speak a script itself; `resolution` 720p or 1080p | When there's no voice-over yet; cheap |
| `p-video-2-pro-avatar` | As P-Video; `resolution` 480p to 4k | A sharper P-Video, up to 4K |
| `heygen-avatar-6-turbo` | `start_image`, `audio` (both required), `prompt`, `resolution` 1080p or 2K | A natural talking head at 1080p |

- `prompt` on an avatar describes how the person looks and behaves; it is not spoken.
- Use a clear, front-facing face image at the reel's shape; the person's own photo only with
  their consent.
- Split a long narration into one avatar clip per scene: shorter clips render faster, fail less
  and are easier to recut.
- A drawn (cartoon) avatar uses mouth cues instead: lip sync on the voice (see `graphics`).

## Other video recipes

| Recipe | Line | Use |
|---|---|---|
| `remove_background` | `<video name="speaker_cut" tool="remove_background" model="robust_video_matting" url={@inputs.video} output_type="alpha-mask" />` | The speaker without their background (a talking head over b-roll or a graphic). `output_type` green-screen (default) or alpha-mask; `trim_before`, `trim_after` in seconds. A flavor tags it as `ds://tool/background-removal`, its `output_type` set or yours |
| `extract_frame` | see `image` | A still of a clip |

Look at a finished clip with `node_look` where the question needs pixels: 4 frames evenly
across it by default as one contact sheet, or `count`, or the moments in `atMs`.
