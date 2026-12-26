# Writing a Motion graphics skill

Part of the `writing-skills` skill. A Motion graphics skill is a look made in code. These rules are
for Motion graphics skills; what every type shares is in the guide. Every graphic it carries
follows `graphics-code` (read it with `skill_get`), and its helpers file follows that skill's
*A skill's helpers file*.

## Page order

1. `# Title`, then **The look**
2. **Good for**
3. **Theme**
4. **Helpers**
5. **Components**: what a picture in this look is usually made of, and the ready-made ones it ships
6. **Checks before it ships** (a Motion graphics skill keeps it)
7. **Avoid**

## A style, not one palette

Colours and fonts are choices with defaults, not fixed.

- **The look** names each colour's role (a ground, one ink for lines and words, one accent for
  what matters, one for what moves) and the rules between them (flat only, one accent a video,
  the accent nowhere else). No hex codes there: they go in the Theme.
- **`## Theme`** has three parts:
  - A table of the theme's keys: key, role, default.
  - 2 or 3 named themes: name, when it suits, values.
  - The brand kit mapping: which kit colour fills which role, which roles never take a kit value,
    and a contrast rule. Words on a kit colour must read; a kit accent too close to an existing
    role takes the kit's next colour; a kit accent the same hue as the look's ground goes elsewhere.
- **Fonts by role and kind** (a pixel face, a handwriting face, a condensed technical face): the
  default plus 1 to 3 alternatives from DeepShorts' font list, saying which cover Devanagari
  (Hindi). A brand kit's font replaces one only when it is the same kind.
- **A look tied to its material** keeps its identity and varies only its tone. Say what stays
  fixed and why: a blueprint stays white on blue; graphite on paper; chalk on a dark board; one
  light in the dark.

```markdown
## Theme

| Key | Role | Default |
|---|---|---|
| `ground` | The background | `#111827` |
| `ink` | Every word and line | `#FFFFFF` |
| `accent` | The one figure that matters | `#EAB308` |
| `font` | The figure: a condensed display face. Alternatives: `Barlow Semi Condensed`, `Saira Condensed` (Latin only; Hindi uses `Hind`) | `Barlow Condensed` |

**Named themes** (`THEMES`):

| Name | Suits | ground / ink / accent |
|---|---|---|
| `default` | Most figures | `#111827` / `#FFFFFF` / `#EAB308` |
| `paper` | Calm, personal topics | `#F5F1E8` / `#1F2937` / `#DC2626` |

**Brand kit.** Its darkest colour goes to `ground`, its signal colour to `accent`; `ink` stays white or
black, whichever reads on the ground. A kit accent too close to `ground` takes the kit's next colour.
```

## The helpers file

`references/{slug}.helpers.tsx`, one at most. It holds only what keeps the look the same across
graphics: the palette and fonts, the background or frame, the stroke or reveal pieces, recurring
pieces (a banner, a label box), a layout from the frame, the clock. Never the subject or one
topic's content. A graphic imports by name (`import { … } from "skill:{slug}"`) and writes only
its subject.

**The theme, set once.** The helpers export:

- `THEME`: the colours and fonts, named by role.
- `THEMES`: the named themes.
- `Theme`: a React context provider. `<Theme theme={THEMES.warm}>`, or a brand kit's values
  (`{ accent: '#…', font: '…' }`), merged over `THEME`.
- `useTheme()`: reads it.

Every helper reads its colours and fonts with `useTheme()`; no colour code sits in a helper outside
`THEME` and `THEMES`. A colour prop on one helper may stay, for a one-off change. Never change an
exported constant to restyle: helpers load once and every graphic in a render shares them.

`useTheme()` reads only under `<Theme>`. Show the pattern in `## Helpers` (a `Scene` component
inside, exported as `<Theme theme={…}><Scene /></Theme>`), or export a small wrapper that does it.

**Layout from the frame.** Use `useVideoConfig()`'s width and height (tall, wide and square), never
fixed 1080 × 1920 numbers. Every graphic has `width` and `height` inputs, so one version renders in
every shape.

**A clock in seconds**, so each component arrives at its clip's start and does what it does later on a cue
(`useWords`), never by a `step` input.

**Words a person can edit.** A named layer is a plain tag with its type style (font, size, weight,
colour, spacing) written inline on that tag, so the editor can read and change it.

- Never put a style object from a helper on a named tag (`style={labelStyle(…)}`). Spreading a
  placement-only or reveal-only object is fine (`...labelAt(x, y)`, `...writeOn(p)`).
- Helpers give numbers (sizes, places, a fitted font size from `useFit(…)`); the graphic writes the tag.
- A named `Interactive.create()` component imported from helpers does not become a layer: helpers
  never ship a component meant to be named.

```tsx
const Scene = ({ value }) => {
  const t = useTheme();
  return (
    <Card>
      <p name="Figure" style={{ margin: 0, fontFamily: t.font, fontWeight: 800, fontSize: 300, color: t.ink }}>{value}</p>
    </Card>
  );
};
export const StatCard = (props) => <Theme theme={THEMES.paper}><Scene {...props} /></Theme>;
```

**`## Helpers`** on the page holds:

- The import line.
- One bullet per main export, with its props and defaults.
- The theme wrapper example (above).
- The `lib.copy` line: copy the helpers into the graphic only when props can't do it; that graphic
  then gets no newer helpers.

## The components it ships

A person picks a thing in the picture and moves it, so the skill ships things, not scenes (`graphics`,
"A picture is made of components"):

- **One to four small graphics**, the ones nearly every video in this look needs: its title, its card, its
  mark. Each has its own size, no background, and about five things to edit.
- **Each fits its words to its box**, takes the theme as an input, and has a `ready` input that shows it
  finished from the first frame, for what opens a video.
- **Its moments sit on boxes**: a named box or drawn part the code reads with `useWords`, never a text
  layer, whose link moves the whole clip.
- **The ground**: when the look's ground is a colour or a gradient, the page gives the scene's `background`
  value for each theme and ships no graphic for it. A grid, a pattern or a ground that moves is a
  graphic of its own, full frame.
- **Never one full scene with a `step` input.** An agent uses what the skill ships as it is, and the video
  comes out as one block nobody can edit.
- The page names the other components a picture in this look is made of, a line each, for the agent to
  write with the helpers.

`references/{name}.graphic.tsx` can't import its own skill's helpers: the save refuses it, as the
helpers aren't pinned yet. Keep it standalone, with the helpers' code and names inside it, and say
on the page not to copy its code: a new graphic imports the helpers.

## Test before it ships

1. Three pictures, each a different subject in a different theme (the default, a named theme, a brand kit),
   built on a timeline from the skill's components and new ones made with its helpers.
2. Each one scene of about 6 s, ending on a strong frame, rendered tall.
3. One rendered wide too, from the same components.
4. One redraw: change a named layer's words and render; nothing else moves.
5. Grade them against the skill's Checks and Avoid.

The best frame becomes the cover still; the three clips are the samples.
