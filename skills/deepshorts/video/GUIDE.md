---
name: video
description: Making video on a DeepShorts canvas - the generate_video recipe (gemini-omni-1.2-flash, veo-3.1, veo-3.1-fast, veo-3.1-lite, kling-v3, seedance-2.0, seedance-2.0-fast, seedance-2.0-mini, seedance-2.5, minimax-h3, happywan) and its modes from text, start and end images, references, a video to edit; applying a Media style skill; durations, aspect ratios, resolutions and native audio; talking avatars with generate_avatar (kling-avatar-v2, p-video-avatar, fabric-1.0, wan-2.2-s2v); and the remove_background recipe. Read before placing your first video or avatar recipe.
metadata:
  version: "10"
---

# Video

In an installed copy: if a tool refuses something this guide says, see *When something is refused* in the DeepShorts skill.

A clip is a node with a `generate_video` recipe, placed as a Draft with `canvas_edit` and run
(read `canvas` first). Video takes one to three minutes a clip, so place every clip of a scene
set, run them together, and do other work while they render.

```text
  <video name="scene_1_clip" tool="generate_video" model="veo-3.1-fast" prompt="Slow push-in on the SUV under showroom spotlights, reflections sliding across the floor" start_image={@scene_1} aspect_ratio="9:16" duration_seconds={6} generate_audio={false} />
```

## The mode comes from what you set

| You set | Mode |
|---|---|
| `prompt` only | Text to video |
| `start_image` | Image to video: the image is the first frame (the usual way: make the scene image first, check it, then animate it) |
| `start_image` + `end_image` | From one frame to another (a before and after, a transition) |
| `reference_images`, `reference_videos` | A character, product or style held across the clip |
| `video` | Edit a video (Omni): "make the background a Mumbai street at night" |
| `task="edit"` or `"extend"` + one `reference_videos` | Edit or continue a video (HappyWan) |
| `reference_audios` | Motion and timing guided by audio (Seedance, MiniMax H3, HappyWan) |

With `start_image` set, most models follow the image's shape; still set `aspect_ratio` to match.
Media settings take node links first (see `canvas` "Inputs"). A timeline's render is a video too:
link `@edit.video` (`video={@edit.video}`), never the timeline itself.

## Choosing a model

| Need | Model |
|---|---|
| The default: good quality, edits a video, up to 6 references, any length 3 to 15 s | `gemini-omni-1.2-flash` |
| The best quality (a hero shot, a product reveal) | `veo-3.1` (also 4K) |
| Veo for about a quarter of the price | `veo-3.1-fast` |
| The cheapest Veo; no references | `veo-3.1-lite` |
| Start and end frames, 3 to 15 s, `mode` standard, pro or 4k | `kling-v3` |
| Reference videos and audio (up to 9 images, 3 videos) | `seedance-2.0` |
| Seedance up to 720p, cheaper | `seedance-2.0-fast`, then `seedance-2.0-mini` (the cheapest) |
| Top quality from references (up to 30 images, 10 videos, 10 audio), one take up to 30 s, 4K | `seedance-2.5` |
| Sharp 2K for little: about a third of Veo's 720p price a second | `minimax-h3` |
| The cheapest a second; one long take up to 45 s; edit or extend a video (`task`) | `happywan` |

Limits per model (durations, resolutions, references): `references/models.md`.

## Settings that matter

- **`duration_seconds`**: Veo takes 4, 6 or 8 (only 8 with `reference_images`); Kling and Omni 3
  to 15 (an Omni edit keeps its clip's length, so leave it out); Seedance 2.0 4 to 15, Seedance
  2.5 4 to 30, MiniMax H3 4 to 15, HappyWan 2 to 45. B-roll
  under a voice is usually 4 to 6 s a shot; plan the clip to the line it covers.
- **`generate_audio`**: on by default for Veo, Kling, Seedance, MiniMax H3 and HappyWan. Set `generate_audio={false}`
  whenever a voice-over or music goes under it: the clip's own sound would fight it, and on Veo
  it doubles the price.
- **`resolution`**: 720p is the default and enough for most reels; 1080p for a hero shot. A 4K
  video asks for consent (`NEEDS_CONFIRM`): ask the person with the cost first.
- **`negative_prompt`** (Veo, Kling): what to keep out ("text, logos, extra people").
- Write motion into the prompt: the camera (push-in, pan, orbit, handheld), the subject's action,
  the pace. One clear action per clip works better than a story.

## Applying a Media style

When the person names a look, or the stills follow a Media style, find it with
`skill_search({type: "media-style", query: "…"})` and read it with `skill_get` (see `skills`).
Use its Video prompt and its guidance for the clip's `prompt`, and start from the approved still
(`start_image`), so the clip keeps the look the image already has.

## A scene set

```text
canvas_edit({canvas: "s_k3f9qm2t", run: true, message: "Clips for scenes 1 and 3", edits: [{
  old: '    <image name="scene_3" id="n_r6v3m8tz" tool="generate_image"',
  new: '    <video name="scene_1_clip" tool="generate_video" model="gemini-omni-1.2-flash" prompt="Slow push-in on the SUV, spotlights flicker on one by one" start_image={@scene_1} aspect_ratio="9:16" duration_seconds={5} />\n    <video name="scene_3_clip" tool="generate_video" model="gemini-omni-1.2-flash" prompt="The family closes the boot and walks off frame, camera holds" start_image={@scene_3} aspect_ratio="9:16" duration_seconds={5} />\n    <image name="scene_3" id="n_r6v3m8tz" tool="generate_image"'}]})
→ {rev: 62, run: {state: "running", etaSeconds: 110, checkAfterSeconds: 110, …}}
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
| `fabric-1.0` | `start_image`, `audio` (required), `resolution` 480p or 720p | Plain lip sync |
| `wan-2.2-s2v` | `start_image`, `audio` (required), `prompt` | The cheapest |

- `prompt` on an avatar describes how the person looks and behaves; it is not spoken.
- Use a clear, front-facing face image at the reel's shape; the person's own photo only with
  their consent.
- Split a long narration into one avatar clip per scene: shorter clips render faster, fail less
  and are easier to recut.
- A drawn (cartoon) avatar uses mouth cues instead: the `lipsync` recipe (see `graphics`).

## Other video recipes

| Recipe | Line | Use |
|---|---|---|
| `remove_background` | `<video name="speaker_cut" tool="remove_background" model="robust_video_matting" url={@inputs.video} output_type="alpha-mask" />` | The speaker without their background (a talking head over b-roll or a graphic). `output_type` green-screen (default) or alpha-mask; `trim_before`, `trim_after` in seconds. A flavor tags it as `ds://tool/background-removal`, its `output_type` set or yours |
| `extract_frame` | see `image` | A still of a clip |

Look at a finished clip with `node_frames` where the question needs pixels: 4 frames evenly
across it by default as one contact sheet, or `count`, or the moments in `atMs`.
