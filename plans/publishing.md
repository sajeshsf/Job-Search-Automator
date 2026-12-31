# Plan: publishing

State: approved by the maintainer as the last phase, after ChatGPT and Codex and the Gemini app. Another coding assistant builds this, on its own branch; no Claude session starts it. This draft stays as the plan for it.

## Build
1. **One page for new users:** pick your AI tool, pick a recipe, install. It replaces the long install section of the README, which then links to it.
2. **An icon:** a square PNG, 512 to 2048 px, at `plugins/job-search-automator/.claude-plugin/icon.png`. `claude plugin validate` asks for it, and it may be taken over only at the first submission, so it should be final by then.
3. **A fresh-eyes test:** someone who never saw the plugin installs it from the page alone, for each AI tool.
4. **Directories, only if the maintainer wants it:** submit to each tool's plugin directory. Read its rules at that time. LinkedIn automation may be a reason for refusal, so check that first.

## Known so far
- A pack can't be a marketplace entry of its own: the validator refuses a `skills` list beside this plugin's `plugin.json`. The release has a zip per pack instead.

## Done when
A new user gets from the page to a first tailored resume without asking anyone.

## Needed from the maintainer
1. The icon, or a yes to one that Claude draws.
2. Whether to submit to directories, and under which name.
