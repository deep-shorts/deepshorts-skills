---
name: agents
description: Handing work to other agents on a DeepShorts canvas - agent nodes started with agent_start (or the agent recipe) that write their own report and, with write access, change the canvas and ask the person, follow-ups with agent_message, waiting with agent_wait, stopping with agent_stop, finding Agent skills, choosing grants and a model that can see what the job needs, and writing a clear brief; plus delegate for our in-app agent's native sub-agents. Read before any agent tool, or when a job is long, self-contained or can run in parallel.
metadata:
  version: "7"
---

# Agents

In an installed copy: if a tool refuses something this guide says, see *When something is refused* in the DeepShorts skill.

Two kinds of helper (read `canvas` first):

| | Agent node | Native sub-agent |
|---|---|---|
| Started by | `agent_start`, or an `agent` recipe placed with `canvas_edit` | `delegate` (our in-app agent only) |
| Lives | On the canvas, as a Text node; its **report** is the node's content, for everyone | In the chat, under the parent's step; answers only the parent |
| Writes | Its own report; with write access (the default over MCP) the canvas too: nodes, documents, runs | Nothing on the canvas |
| Asks the person | Yes, on its card (a question, an approval, a costly run's consent) | No |
| Follow-up | `agent_message`, even days later; each finished report is a new version | A new `delegate` |

**Access** decides writing: `write` lets an agent node change the canvas as you would (what it
makes starts as a draft; its runs go through `run`, which asks the person first when costly);
`read` keeps it to reading and its report. Its Agent skill's access when you give none, else
write. The person can switch it on the node; the next run uses the new one.

**Grants** are the extra tool groups: `research` (web_search, web_scrape), `library`
(library_search, library_get, library_view), `skills` (skill_search, skill_get), `canvas`
(reading). All four by default, never more than you have. They never give writing.

The report is the node's content: the agent writes it, and the server lists beside it what the
run made, changed or deleted (each of those versions shows "Made by" the agent node).

## When to hand off

- **Long and self-contained**: research across many pages, a fact-check of a transcript, an
  analysis of a long video.
- **In parallel**: several independent jobs (one per scene, research while you place visuals).

Do quick steps yourself (one image, one fix, a rename): each handoff costs a model run and a
round trip, and an agent works only from what you tell it.

## Start an agent node

```text
agent_start({canvas: "s_k3f9qm2t", agent: "research", name: "analysis", group: "Script",
             task: "What does the speaker get right and wrong about EV loan costs? Check each figure against a current source. Answer as a list: the claim, right or wrong, the correct figure, the source and its date.",
             inputs: ["@n_d7q4h2yn"], grants: ["research", "canvas"]})
→ {node: "@analysis", id: "n_f6v2s8gm", state: "pending", run: "rn_m3x7q2ka"}
```

`inputs` are links to the nodes it works from, written with their ids (`@n_d7q4h2yn`). As a recipe in an edit
(the text view) they go by name, run with the rest:

```text
  <text name="analysis" tool="agent" agent="research" task="What does the speaker get right and wrong?" inputs={[@transcript]} />
```

| Argument | Notes |
|---|---|
| `task` | Required: the brief (below). It may tag other nodes' text in braces (`"Check {@script} against {@transcript.lines}"`), filled when it starts |
| `agent` | An Agent skill's slug or id (`skill_search({type: "agent"})`); General when left out |
| `inputs` | Up to 20 links by id: the nodes it works from. It can read the rest of the canvas too |
| `access` | `write` or `read` (above); the Agent skill's, else `write`, when left out |
| `grants` | The extra tool groups, from `research`, `library`, `skills`, `canvas` |
| `model` | An agent model (below); the Agent skill's, else `claude-sonnet-5-5`, when left out |
| `name`, `group`, `stage` | The node's name and group (by default from the agent's name and the first input's group; with no input, or with `stage`, the stage's Unsorted: no group, at the top of the stage) |

## Wait, follow up, stop

```text
agent_wait({canvas: "s_k3f9qm2t", agents: ["n_f6v2s8gm"]})
→ {settled: true, agents: [{agent: "@analysis", id: "n_f6v2s8gm", state: "answered", answer: "Right: the EMI maths. Wrong: the 2024 repo rate…", chars: 3810}]}
```

- Over MCP it waits up to 40 s a call (`timeoutSeconds`); call again while `settled` is false.
  `mode: "any"` wakes on the first of several. `answer` is shortened: `node_read` the node for all of it.
- `state: "waiting"`: it asks the person (`ask`: the question, options, a consent's credits) and
  its run waits. Share `link` with the person, or ask your user and answer for them with
  `agent_message` (a costly run's consent takes only `confirm: true` on their yes, or
  `confirm: false`). Never answer it yourself.
- `agent_message({canvas, node: "n_f6v2s8gm", message: "Check the 2026 rate too."})` asks it again;
  its next finished report is the node's next version (it revises the current one, the person's
  edits included). It must not be working (`BUSY`): wait first. A question about the report
  ("what changed since your last run?") gets `reply` in agent_wait's answer, its words in its
  chat; the report changes only when it writes one, so such a run makes no version. To edit the
  report yourself, `node_write` the node.
- `agent_stop({canvas, agent: "n_f6v2s8gm"})` stops it; what it hasn't sent to a provider is cancelled.
- Find agent nodes with `node_find({canvas, tool: "agent"})`.

## Writing the brief

The brief is all the agent knows besides the canvas. Say:

1. **The job**, in one or two sentences, and what done looks like.
2. **What to work from**: the nodes, as `inputs`, never pasted content (the canvas stays current).
3. **What to answer**, and its shape: a list of claims with sources, one JSON object per scene,
   "a plan only".
4. **The limits**: language and style to keep, what not to do, when to stop and say what's missing.

A vague task gives a vague report.

## Choosing a model

| Model | Reads | Use |
|---|---|---|
| `claude-sonnet-5-5` | text, images, documents | The default for most jobs |
| `claude-opus-5-6`, `claude-opus-5-5` | text, images, documents | The hardest reasoning and writing |
| `claude-sonnet-5-6` | text, images, documents | The newest Sonnet |
| `claude-haiku-5-5` | text, images, documents | Short, simple jobs, quickly |
| `gpt-6.2-sol`, `gpt-6.1-sol` | text, images | Clean, quick work for less |
| `gemini-4-neon` | text, images, video, audio, documents | Not for watching or listening yet (below) |
| `gemini-helium`, `gemini-4-hydrogen` | text, images, video, audio, documents | The same, faster and cheaper |
| `deepseek-v4.1-flash`, `muse-ember-1.1` | text, images | The cheapest: plain text work |

No agent is sent a sound or a video yet, whatever its model reads: what reaches it is text and
pictures. For speech, give it the captions; for music, the track's beats (`music`, "A track's
beats").

## Native sub-agents: delegate (our in-app agent only)

```text
delegate({agents: [{agent: "research", task: "Today's SBI EV loan rate, with the source"},
                   {task: "Check @script against @analysis; list what's wrong", inputs: ["@n_8t3kq7w2", "@n_f6v2s8gm"]}],
          background: true})
→ {started: [{id: "th_…", agent: "research"}, {id: "th_…", agent: "general"}]}
```

- Up to 5 running per chat, background ones included (`[LIMIT] 5 are running in this chat: wait
  for one, or stop one.`). One level deep.
- By default you wait for all; with `background: true` you carry on, and each answer reaches you
  when it's ready (or `agent_wait` on the ids).
- A sub-agent's answer is for you; put what matters on the canvas yourself.
