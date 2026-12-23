# Links to give the person

The person follows your work in DeepShorts while you work. A link takes them to the exact place:
give one every time there is something to see, instead of pasting content or describing it.
Only members of the canvas's team can open these links.

## Build them from the canvas's link

Take the canvas's link from an answer (`canvas_create`'s or `canvas_list`'s `link`), never
write the address yourself: dev and production have different ones. Every canvas link below is
that link with more added:

```text
https://deepshorts.ai/canvas/?id=s_k3f9qm2t                      the canvas
https://deepshorts.ai/canvas/?id=s_k3f9qm2t&node=n_p4w8d2nh      one node on it
```

A node goes by its id (`n_…`, from the view or the answer that made it), never its name: names
change.

## Which link, when

| When | Give | It opens |
|---|---|---|
| You start or find a canvas | The canvas link, at once, before any other work | The board, live: they watch nodes appear and run |
| Something is ready to look at or approve (a script, an image, a voice) | `&node=n_…` | The board fitted to the node, the node picked, its panel open. On a phone, the node's own page |
| An edit (a timeline) is ready to watch | `&node=` with the timeline's id | Its panel with **Live**: the edit playing as it is now. **Nothing is rendered**: don't render just to show an edit |
| One output of an edit (a teaser, a square cut) | `&node=n_…&output=teaser` | The same panel with that output picked |
| A part of the canvas (a group's work) | `&group=Visuals` (its name or id) | The board fitted to the group |
| You need a file you can't send yourself, or answers, from the person | The link of the node you placed for it: an empty node, or an Input node with a form (`references/nodes.md`, "Files and answers from the person") | An empty node's sheet, where **Edit** › **Pick** takes a dropped or uploaded file (on a computer); an Input node's form, on a phone its own page |
| A flavor's form still waits for them | `canvas_create`'s `form` | The Input node's form, Needs your input |
| A post is ready as a draft | The run's `links.canvas` | The Posting node, where they send it (see `posting`) |
| Something saved to the Library | `library_save`'s `link` | The item in the Library |
| A run on the Calendar, or a routine | A save's `link`; a get's `links.item`, `links.routine` | The item, or the routine |
| A flavor or skill draft you saved | `skill_save`'s `url` | The draft, where they review and publish it |

## Rendering

A render takes minutes and spends credits. Render an edit when the person asks for the video
file, when it's going to be posted, or when a run ends with one (a flavor that says so). To show
work before that, give the timeline's node link: Live plays it at once and changes with every
edit. After a render, give the same node link (its panel lists **Renders** beside Live); give
the file's address (`node_read`'s `outputs.video.render.url`) only when they ask for the file itself.

## Not possible yet

- A link to a **stage**, or one that picks **several nodes**: give the canvas link and name
  them, or a group's link.
- A **public link** for someone outside the team (a client, a friend): only the person can make it.
  Give them the node's link and say "right-click it, then **Share link**". It works on an image, a
  video, audio, and an edit's or a graphic's render; anyone with it can watch and download the
  file, without signing in, and it doesn't expire.

## How to say it

One link per thing, on its own line, with what it opens: "The script is ready to approve:
https://deepshorts.ai/canvas/?id=s_k3f9qm2t&node=n_scr1pt0a". Several things ready at once: a
short list, one link each.
