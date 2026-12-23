# Code or editor

Part of the `editor` skill ("Code or editor"): what to build in the editor and what in a graphic's
code, so a person can change the video without code.

People never edit code: they change a video in the editor or ask you. You build it so that
works, in the editor first:

- **Build in the editor by default.** Footage and pictures on the main track, each text beat its own
  graphic on an overlay track, decoration as shape clips, whole moves as keyframes. A drawn picture is
  a few components, each a clip of its own (`graphics`, "A picture is made of components"). One code
  graphic for a whole video only for a short piece whose parts nobody would retime on their own (a
  logo sting, under about 10 s).
- **A whole move is keyframes; parts moving on their own are code.** A slide in, zoom, pan, fade,
  spin or wipe of a whole clip is keyframes on it (or on its mask). Letters, words, rows or copies
  moving on their own, motion built from the text's measurements, a blur or melt on text, and
  timing to the voice's words are a graphic's code. A blur, glow or colour change on a picture or
  video is an effect on its clip ("Effects").
- **Decoration that ignores the text's shape is the editor's.** A panel, card, bar, frame, tint or
  background gradient is a shape clip (or the canvas background, or a text clip's box) on its own
  track, never drawn inside a graphic. Decoration drawn from the text's shape (a marker behind a
  phrase, a band on a row) belongs to the graphic, as a layer.
- **Colours are layers, not inputs.** Change a graphic's colour on its layer (`set={{Band: {box:
  {fill: "#D97757"}}}}`, its words' colour in `typography`); an on/off decoration is a layer you
  hide.
- **No exit, no background, no camera move inside a graphic.** A clip fade or a transition makes it
  leave; a pan or zoom over a graphic is keyframes on its clip.
