# Video and avatar models and their settings

Part of the `video` skill. From `config/models.json`; the first in each table is the default
pick. Times are typical per clip; "extra" settings are passed straight to the provider.

## generate_video

| Model | Time | Inputs | `aspect_ratio` | `resolution` | `duration_seconds` | Other |
|---|---|---|---|---|---|---|
| `gemini-omni-1.2-flash` | ~90 s | `start_image`, `end_image`, `reference_images` ≤6, `video` | 16:9, 9:16 | 360p, 720p (default), 1080p, 4k | 3 to 15 (an edit keeps the clip's length) | extras: `previous_interaction_id`, `task`, `delivery` |
| `veo-3.1` | ~120 s | `start_image`, `end_image`, `reference_images` (only at 8 s) | 16:9, 9:16 | 720p (default), 1080p, 4k | 4, 6, 8 | `negative_prompt`; `generate_audio` (default on), `seed` |
| `veo-3.1-fast` | ~60 s | `start_image`, `end_image`, `reference_images` (only at 8 s) | 16:9, 9:16 | 720p (default), 1080p | 4, 6, 8 | `negative_prompt`; `generate_audio`, `seed` |
| `veo-3.1-lite` | ~60 s | `start_image`, `end_image` (no references) | 16:9, 9:16 | 720p (default), 1080p | 4, 6, 8 | `negative_prompt`; `generate_audio`, `seed` |
| `kling-v3` | ~150 s | `start_image`, `end_image` | 16:9, 9:16, 1:1 | (by `mode`) | 3 to 15 | `negative_prompt`; `generate_audio`, `mode` standard (default), pro, 4k; `multi_prompt` |
| `seedance-2.0` | ~150 s | `start_image`, `end_image`, `reference_images` ≤9, `reference_videos` ≤3, `reference_audios` | 16:9, 4:3, 1:1, 3:4, 9:16, 21:9, 9:21 | 480p, 720p (default), 1080p, 4k | 4 to 15 | `generate_audio`, `seed` |
| `seedance-2.0-fast` | ~90 s | as Seedance 2.0 | as Seedance 2.0 | 480p, 720p (default) | 4 to 15 | as Seedance 2.0 |
| `seedance-2.0-mini` | ~60 s | as Seedance 2.0 | as Seedance 2.0 | 480p, 720p (default) | 4 to 15 | as Seedance 2.0 |

`prompt` is required on every generate_video model.

Rough price order, cheapest first, per second at 720p: veo-3.1-lite, gemini-omni-1.2-flash,
seedance-2.0-mini, veo-3.1-fast, seedance-2.0-fast, kling-v3, seedance-2.0, veo-3.1. Native
audio raises the price on Veo and Kling; a 4K clip costs the most and asks for consent. The
run's `credits.estimate` is the real figure: check it with `run(estimate: true)`.

## generate_avatar

| Model | Time | Settings |
|---|---|---|
| `kling-avatar-v2` | ~180 s | `start_image` (required), `audio` (required), `prompt`; extra `mode`: std (default), pro |
| `p-video-avatar` | ~90 s | `start_image` (required), `audio`, `prompt`, `negative_prompt`, `resolution`: 720p (default), 1080p; extras: `voice_script`, `voice`, `voice_language`, `voice_prompt`, `seed`, `strength_negative_prompt` (0 to 4), `disable_prompt_upsampling` |
| `fabric-1.0` | ~120 s | `start_image` (required), `audio` (required), `resolution`: 480p (default), 720p |
| `wan-2.2-s2v` | ~180 s | `start_image` (required), `audio` (required), `prompt`; extras: `seed`, `num_frames_per_chunk` |

`p-video-avatar` needs `audio` or a non-empty `voice_script`; audio wins when both are given.

## remove_background

| Model | Time | Settings |
|---|---|---|
| `robust_video_matting` | ~120 s | `url` (required, a video link), `output_type`: green-screen (default), alpha-mask; `trim_before`, `trim_after` (seconds, 0 or more) |
