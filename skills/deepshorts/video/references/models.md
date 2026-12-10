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
| `seedance-2.5` | ~180 s | `start_image`, `end_image`, `reference_images` ≤30, `reference_videos` ≤10, `reference_audios` ≤10 | 16:9, 4:3, 1:1, 3:4, 9:16, 21:9 | 480p, 720p (default), 1080p, 4k | 4 to 30 | `generate_audio` (default on), `seed` |
| `minimax-h3` | ~120 s | `start_image`, `end_image`, `reference_images` ≤9, `reference_videos` ≤3 (15 s in all), `reference_audios` ≤3 | 21:9, 16:9, 4:3, 1:1, 3:4, 9:16 | 768p, 2K (default) | 4 to 15 | `generate_audio` (default on) |
| `happywan` | ~90 s | `start_image`, `end_image`, `reference_images` ≤50, `reference_videos` ≤10, `reference_audios` ≤10 | 21:9, 16:9, 4:3, 1:1, 3:4, 9:16 | 480p, 720p (default), 1080p | 2 to 45 | `task`: generate (default), edit, extend (both need one `reference_videos`); `generate_audio` (default on), `seed` |

`prompt` is required on every generate_video model.

Some settings are served by one provider only, so they narrow where a clip can run; a mix no
provider makes is refused before anything is charged ("Seedance 2.5 can't make 1080p with … on
any provider"): pick another value or another model.

- `seedance-2.5`: 1080p and 4k come from different providers, both fine on their own. A start or
  end frame doesn't mix with references on one of them; keep frames and references apart.
- `minimax-h3`: 768p, 4 s, and audio off are each served by one provider, so 768p with audio
  off is refused.
- `happywan`: a `seed` narrows it to one provider. A start or end frame doesn't mix with
  references; `edit` and `extend` need exactly the clip in `reference_videos`.

Rough price order, cheapest first, per second at 720p: veo-3.1-lite, gemini-omni-1.2-flash,
seedance-2.0-mini, happywan, veo-3.1-fast, minimax-h3 (at 2K), seedance-2.0-fast, seedance-2.0,
seedance-2.5, kling-v3, veo-3.1. HappyWan and MiniMax H3 also bill each second of a
reference video. Native
audio raises the price on Veo and Kling; a 4K clip costs the most and asks for consent. The
`estimate({canvas, target})` gives the real figure.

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
