# Image models and their settings

Part of the `image` skill. From `config/models.json`; the first is the default pick. Times are
typical seconds per image.

| Model | Time | Settings |
|---|---|---|
| `gemini-3-pro-image` | ~25 s | `prompt` (required); `aspect_ratio`: 1:1, 2:3, 3:2, 3:4, 4:3, 4:5, 5:4, 9:16, 16:9, 21:9; `resolution`: 1K, 2K, 4K (default 2K); `reference_images`: up to 14 |
| `gemini-3.1-flash-image` | ~15 s | `prompt` (required); `aspect_ratio`: the Pro list plus 1:4, 4:1, 1:8, 8:1; `resolution`: 512, 1K, 2K, 4K (default 1K); `reference_images`: up to 14 |
| `gemini-nano-banana-3` | ~15 s | `prompt` (required); `aspect_ratio`: the Pro list; `resolution`: 1K, 2K, 4K, 8K (default 2K); `reference_images`: up to 14; `background`: auto, opaque, transparent (a PNG with a see-through background) |
| `gpt-image-2.6-flare` | ~40 s | `prompt` (required); `aspect_ratio`: 1:1, 2:3, 3:2, 3:4, 4:3, 4:5, 5:4, 9:16, 16:9, 1:2, 2:1, 1:3, 3:1; `resolution`: 1K, 2K, 4K (default 1K); `quality`: low, medium, high (default medium); `reference_images` |
| `gpt-image-2.6-sunburst` | ~40 s | As Flare |
| `gpt-image-2` | ~45 s | `prompt` (required); `aspect_ratio`: 1:1, 2:3, 3:2, 3:4, 4:3, 4:5, 5:4, 9:16, 16:9; `resolution`: 1K, 2K, 4K (default 1K); `quality`: low, medium, high (default medium); `background`: auto, opaque (no transparent: OpenAI refuses it for this model); `reference_images` |
| `seedream-4` | ~20 s | `prompt` (required); `aspect_ratio`: 1:1, 4:3, 3:4, 16:9, 9:16, 3:2, 2:3, 21:9, match_input_image; `resolution`: 1K, 2K, 4K (default 2K); `reference_images`: up to 10; extras: `enhance_prompt` (boolean), `width` and `height` (1024 to 4096); one image a node: a set is one node per image |

Notes:

- `match_input_image` (Seedream) takes the ratio from the first reference image.
- Leave `aspect_ratio` out only when any shape will do; for a reel always set `9:16`.
- `gpt-image-2` at `quality="high"` is slower and costs more; use it for a hero image, not a
  whole set.
- A 4K image costs more than 2K on every model; 2K is plenty for a 1080×1920 reel. `8K`
  (`gemini-nano-banana-3` only) costs about seven times its 2K: for print or deep crops only.
- `background="transparent"` (`gemini-nano-banana-3`) gives a cut-out PNG: a sticker, a
  product or a logo to lay over video.

## Upscale

| Model | Time | Settings |
|---|---|---|
| `recraft-crisp-upscale` | ~15 s | `image`: a link to an image (required) |
| `gemini-nano-banana-3-upscale` | ~15 s | `image`: a link to an image (required); `resolution`: 2K, 4K, 8K (default 4K). No prompt. 8K needs an image of about 1,500 × 1,500 or more; a small image asked at 4K may come back at 2K (and costs 2K) |
