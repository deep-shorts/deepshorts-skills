# Image models and their settings

Part of the `image` skill. From `config/models.json`; the first is the default pick. Times are
typical seconds per image.

| Model | Time | Settings |
|---|---|---|
| `gemini-3-pro-image` | ~25 s | `prompt` (required); `aspect_ratio`: 1:1, 2:3, 3:2, 3:4, 4:3, 4:5, 5:4, 9:16, 16:9, 21:9; `resolution`: 1K, 2K, 4K (default 2K); `reference_images`: up to 14 |
| `gemini-3.1-flash-image` | ~15 s | `prompt` (required); `aspect_ratio`: the Pro list plus 1:4, 4:1, 1:8, 8:1; `resolution`: 512, 1K, 2K, 4K (default 1K); `reference_images`: up to 14 |
| `gemini-nano-banana-3` | ~15 s | `prompt` (required); `aspect_ratio`: the Pro list; `resolution`: 1K, 2K, 4K (default 2K); `reference_images`: up to 14; `background`: auto, opaque, transparent (a PNG with a see-through background) |
| `gpt-image-2.6-flare` | ~40 s | `prompt` (required); `aspect_ratio`: 1:1, 2:3, 3:2, 3:4, 4:3, 4:5, 5:4, 9:16, 16:9, 1:2, 2:1, 1:3, 3:1; `resolution`: 1K, 2K, 4K (default 1K); `quality`: low, medium, high (default medium); `reference_images` |
| `gpt-image-2.6-sunburst` | ~40 s | As Flare |
| `gpt-image-2` | ~45 s | `prompt` (required); `aspect_ratio`: 1:1, 2:3, 3:2, 3:4, 4:3, 4:5, 5:4, 9:16, 16:9; `resolution`: 1K, 2K, 4K (default 1K); `quality`: low, medium, high (default medium); `background`: auto, opaque (no transparent: OpenAI refuses it for this model); `reference_images` |
| `seedream-4` | ~20 s | `prompt` (required); `aspect_ratio`: 1:1, 4:3, 3:4, 16:9, 9:16, 3:2, 2:3, 21:9, match_input_image; `resolution`: 1K, 2K, 4K (default 2K); `reference_images`: up to 10; extras: `enhance_prompt` (boolean), `width` and `height` (1024 to 4096); one image a node: a set is one node per image |
| `gpt-image-2.5-sunburst` | ~20 s | `prompt` (required); `aspect_ratio`: as 2.6 Sunburst; `resolution`: 1K, 2K, 4K (default 1K); `quality`: low, medium, high, xhigh, max (default medium); `reference_images` |
| `flux-2-pro` | ~12 s | `prompt` (required); `aspect_ratio`: 1:1, 2:3, 3:2, 3:4, 4:3, 4:5, 5:4, 9:16, 16:9, 21:9; `resolution`: 1K, 1.5K, 2K (default 1K; about 1, 2 and 4 megapixels); `reference_images`: up to 8 |
| `flux-3.1` | ~15 s | `prompt` (required); `aspect_ratio`: 1:1, 2:3, 3:2, 3:4, 4:3, 4:5, 5:4, 9:16, 16:9, 21:9, 9:21, 1:2, 2:1, 5:7, 7:5; `resolution`: 1K, 1.5K, 2K, 2.5K, 3.5K, 4K (default 1.5K, about 2 megapixels: 1080×1920 at 9:16); `mode`: quality, fast (default quality; fast costs about half); `reference_images`: up to 10 |
| `flux-3-klein` | ~6 s | `prompt` (required); `aspect_ratio`: as FLUX 3.1; `resolution`: 1K, 1.5K, 2K, 4K (default 1.5K); `reference_images`: up to 10 |

Notes:

- `match_input_image` (Seedream) takes the ratio from the first reference image.
- Leave `aspect_ratio` out only when any shape will do; for a reel always set `9:16`.
- `gpt-image-2` at `quality="high"` is slower and costs more; use it for a hero image, not a
  whole set.
- A 4K image costs more than 2K on every model; 2K is plenty for a 1080×1920 reel.
- GPT Image at `4K` in `1:1`, `2:3`, `3:4` or `4:5` (and their turns) comes out a little under 4K,
  the largest OpenAI makes at that shape (2880×2880 at `1:1`).
- `background="transparent"` (`gemini-nano-banana-3`) gives a cut-out PNG: a sticker, a
  product or a logo to lay over video.
- `gpt-image-2.5-sunburst` at `xhigh` or `max` is the most detailed GPT image and the slowest:
  `max` costs about four times `high`. Keep it for a hero image or a dense layout.
- FLUX sizes go in steps between 1K and 4K: `1.5K` is about 2 megapixels, enough for a reel.
  `flux-2-pro` above 1K and at `5:4`, and `21:9` only at 1K, are each served by one provider.
- `flux-2-pro` charges each reference image too (about half a 1K image's price each); FLUX 3.1
  and Klein don't.
- `flux-3-klein` is the cheapest image (about a cent at 1.5K): drafts and many quick
  variations.

## Upscale

| Model | Time | Settings |
|---|---|---|
| `recraft-crisp-upscale` | ~15 s | `image`: a link to an image (required) |
| `gemini-nano-banana-3-upscale` | ~15 s | `image`: a link to an image (required); `resolution`: 2K, 4K (default 4K). No prompt. A small image asked at 4K may come back at 2K (and costs 2K) |
