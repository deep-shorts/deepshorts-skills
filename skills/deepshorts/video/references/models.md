# Video and avatar models and their settings

Part of the `video` skill. From `config/models.json`; the first in each table is the default
pick. Times are typical per clip; "extra" settings are passed straight to the provider.

## generate_video

| Model | Time | Inputs | `aspect_ratio` | `resolution` | `duration_seconds` | Other |
|---|---|---|---|---|---|---|
| `gemini-omni-1.2-flash` | ~90 s | `start_image`, `end_image`, `reference_images` ≤6, `video` | 16:9, 9:16 | 360p, 720p (default), 1080p, 4k | 3 to 15 (3 to 10 with an end image; an edit keeps the clip's length; an extension adds 3 to 10) | `task`: auto (default), text_to_video, image_to_video, reference_to_video, edit, extend (`video` GUIDE "Omni's task"); always has sound, no `generate_audio` |
| `veo-3.1` | ~120 s | `start_image`, `end_image`, `reference_images` (only at 8 s) | 16:9, 9:16 | 720p (default), 1080p, 4k | 4, 6, 8 | `negative_prompt`; `generate_audio` (default on), `seed` |
| `veo-3.1-fast` | ~60 s | `start_image`, `end_image`, `reference_images` (only at 8 s) | 16:9, 9:16 | 720p (default), 1080p | 4, 6, 8 | `negative_prompt`; `generate_audio`, `seed` |
| `veo-3.1-lite` | ~60 s | `start_image`, `end_image` (no references) | 16:9, 9:16 | 720p (default), 1080p | 4, 6, 8 | `negative_prompt`; `generate_audio`, `seed` |
| `kling-v4.0` | ~165 s | `start_image`, `end_image`, `reference_images` ≤10, `reference_videos` ≤5, `video` (a clip to edit) | 16:9, 9:16, 1:1, 21:9 | 720p (default), 1080p | 3 to 30 (default 5) | an edit keeps its clip's length; no sound switch |
| `kling-v4.0-flash` | ~100 s | `start_image`, `reference_images` ≤10, `reference_videos` ≤5, `video` (a clip to edit) | 16:9, 9:16, 1:1, 21:9 | 720p (default) | 3 to 20 (default 5) | as Kling 4.0 |
| `seedance-2.6` | ~180 s | `start_image`, `end_image`, `reference_images` ≤30, `reference_videos` ≤10, `reference_audios` ≤10 | 16:9, 4:3, 1:1, 3:4, 9:16, 21:9 | 720p (default), 1080p, 4k | 4 to 30 | `generate_audio` (default on), `seed` |
| `seedance-2.6-flash` | ~90 s | `start_image`, `end_image`, `reference_images` ≤30, `reference_videos` ≤10, `reference_audios` ≤10 | 16:9, 4:3, 1:1, 3:4, 9:16, 21:9 | 720p (default), 1080p | 4 to 30 | as Seedance 2.6 |
| `seedance-2.5` | ~180 s | `start_image`, `end_image`, `reference_images` ≤30, `reference_videos` ≤10, `reference_audios` ≤10 | 16:9, 4:3, 1:1, 3:4, 9:16, 21:9 | 480p, 720p (default), 1080p, 4k | 4 to 30 | `generate_audio` (default on), `seed` |
| `minimax-h3` | ~120 s | `start_image`, `end_image`, `reference_images` ≤9, `reference_videos` ≤3 (15 s in all), `reference_audios` ≤3 | 21:9, 16:9, 4:3, 1:1, 3:4, 9:16 | 768p, 2K (default) | 4 to 15 | `generate_audio` (default on) |
| `minimax-h3-lite` | ~80 s | `start_image`, `end_image`, `reference_images` ≤9, `reference_videos` ≤3, `reference_audios` ≤3 | 21:9, 16:9, 4:3, 1:1, 3:4, 9:16 | 480p, 768p (default) | 4 to 15 | always has sound |
| `happywan` | ~120 s | `start_image`, `end_image`, `reference_images` ≤50, `reference_videos` ≤10, `reference_audios` ≤10 | 21:9, 16:9, 4:3, 1:1, 3:4, 9:16 | 480p, 720p (default), 1080p | 2 to 45 | `task`: generate, edit, extend; `generate_audio` |
| `grok-imagine-video-1.5-lite` | ~40 s | `start_image` | 16:9, 9:16, 1:1, 4:3, 3:4, 3:2, 2:3, 21:9 | 480p, 720p (default), 1080p | 1 to 15 (default 5) | text or a start image; no references |

`prompt` is required on every generate_video model.

Some settings are served by one provider only, so they narrow where a clip can run; a mix no
provider makes is refused before anything is charged ("Seedance 2.5 can't make 1080p with … on
any provider"): pick another value or another model.

- `seedance-2.5`: 1080p and 4k come from different providers, both fine on their own; 4k takes no
  `reference_videos` (`seedance-2.6` does). A start or
  end frame doesn't mix with references on one of them; keep frames and references apart.
- `minimax-h3`: 768p, 4 s, and audio off are each served by one provider, so 768p with audio
  off is refused.

Rough price order, cheapest first, per second at 720p: grok-imagine-video-1.5-lite,
minimax-h3-lite (at 768p), veo-3.1-lite, gemini-omni-1.2-flash, kling-v4.0-flash,
seedance-2.6-flash, veo-3.1-fast, happywan, minimax-h3 (at 2K), kling-v4.0, seedance-2.5,
seedance-2.6, veo-3.1. Kling, Seedance, MiniMax H3 and HappyWan also bill each second of a
video given (`reference_videos`, or Kling's `video`): trim it to the part that matters. Native
audio raises the price on Veo; a 4K clip costs the most and asks for consent. The
`estimate({canvas, target})` gives the real figure.

## generate_avatar

| Model | Time | Settings |
|---|---|---|
| `kling-avatar-v2` | ~180 s | `start_image` (required), `audio` (required), `prompt`; extra `mode`: std (default), pro |
| `p-video-avatar` | ~90 s | `start_image` (required), `audio`, `prompt`, `negative_prompt`, `resolution`: 720p (default), 1080p; extras: `voice_script`, `voice`, `voice_language`, `voice_prompt`, `seed`, `strength_negative_prompt` (0 to 4), `disable_prompt_upsampling` |
| `p-video-2-pro-avatar` | ~90 s | `start_image` (required), `audio` or `voice_script`, `prompt`, `resolution`: 480p, 768p (default), 1080p, 4k; extras: `voice`, `voice_language`, `voice_prompt`, `seed` |
| `heygen-avatar-6-turbo` | ~100 s | `start_image` (required), `audio` (required), `prompt`, `resolution`: 1080p (default), 2K |

`p-video-avatar` and `p-video-2-pro-avatar` need `audio` or a non-empty `voice_script`; audio wins when both are given.

## remove_background

| Model | Time | Settings |
|---|---|---|
| `robust_video_matting` | ~120 s | `url` (required, a video link), `output_type`: green-screen (default), alpha-mask; `trim_before`, `trim_after` (seconds, 0 or more) |
