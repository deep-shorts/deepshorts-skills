# DeepShorts skill

Make information and learning videos (reels, explainers, product demos, tutorials) with DeepShorts Studio from your own agent: Claude, Codex, Cursor or any agent that reads [Agent Skills](https://agentskills.io/specification). Your agent places recipes on a DeepShorts canvas, runs them and edits the result; you approve what ships.

This plugin holds one skill, `deepshorts`, and the connection to DeepShorts' MCP server. The skill teaches the tools: the canvas, images, video, voice, captions, music, motion graphics, the timeline editor, flavors, routines and posting. How to make the result good (motion graphics code, typography, speech direction, music and sound choices) stays on DeepShorts, as do your team's flavors, skills and looks: your agent reads them once you sign in.

You need a DeepShorts account with a plan. The connection signs in with Google in your browser the first time a tool is used.

## Install

**Claude Code**

```
/plugin marketplace add deep-shorts/deepshorts-skills
/plugin install deepshorts@deepshorts-skills
```

Then `/mcp` to sign in.

To get updates on their own, turn on auto-update once: type `/plugin`, open **Marketplaces**, pick **deepshorts-skills** and turn on auto-update. (It's off by default for marketplaces outside Anthropic's own.)

**Claude chat and Cowork:** Customize › Plugins › Add › Add marketplace, with this repository's URL. Connect DeepShorts on the plugin's Connectors tab.

**Codex**

```
codex plugin marketplace add deep-shorts/deepshorts-skills
```

Then open `/plugins`, install DeepShorts and start a new session.

**Any other agent**

```
npx skills add deep-shorts/deepshorts-skills
```

This installs the skill only. Add the MCP server in your agent's settings: streamable HTTP at `https://mcp.deepshorts.ai/mcp`.

## Update

Claude Code: `claude plugin update deepshorts@deepshorts-skills`, or turn on auto-update for the marketplace under `/plugin`. Claude chat: Customize › Plugins › Check for updates. Codex: `codex plugin marketplace upgrade`. Others: `npx skills update`.

## What it connects to

Only `https://mcp.deepshorts.ai/mcp`. The plugin runs no scripts and no hooks. Some tools spend DeepShorts credits when your agent runs them. [Privacy](https://deepshorts.ai/privacy) · [Terms](https://deepshorts.ai/terms)

## Try

- "Start a DeepShorts canvas and make a 30 second explainer on how EMIs work."
- "Which image models does DeepShorts offer?"
- "Run my weekly market flavor every Wednesday at 9."

## For maintainers

`python3 tools/stamp.py <version>` writes the version everywhere; `python3 tools/check.py` must print `ok` before a commit.

## Licence

MIT. The DeepShorts name and logo are not part of the licence.
