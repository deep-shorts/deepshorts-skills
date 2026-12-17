# A Library graphic on a timeline: what is refused, and its length

Names are as written, capitals included. A name the graphic has no layer for, an input it
doesn't declare, and a Style written by its label are refused, naming the right ones:

- `set={{ text: … }}`: "@Text in: this graphic has no element "text". Its elements: "Text"…"
- `inputs={{ text: … }}`: "@Text in: this graphic has no input "text". Its inputs: look (Style)… Its words are its elements: set={{ Text: { text: "…" } }}."
- `inputs={{ look: "Soft blur" }}`: "@Text in: "Soft blur" isn't an option for look (Style). Use one of: "rise" (Rise), "soft_blur" (Soft blur)…". A choice takes its value, never its label.

An element with no `x y w h` lands at its natural size, centred (scaled down to fit when it is
bigger than the video); any `x y w h` you write goes over that box. A graphic with a shortest
length prints a read-only `min={seconds}` on its clip (Word swap's is 2 s).

An `end` that would make the clip shorter than `min` lands at the minimum. Splitting it into a
piece under the minimum is refused ("Each piece would be shorter than this graphic's shortest
length (2 s)."), and so is placing it into a scene shorter than its minimum ("This graphic needs
at least 2 s, and this scene is 1 s long. Lengthen the scene, or place it outside the scenes.").
When it plays for less than its minimum, `doc_check` warns `GRAPHIC_TOO_SHORT`, naming the cause:
"…its scene ends first" (lengthen the scene or move the clip), "…the video ends first" (move it
earlier or lengthen the video), or "@{name} is {length} s long but needs at least {min} s" (after
a swap: lengthen the clip).
