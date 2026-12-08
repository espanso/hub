# AI Code Review & Engineering Prompts

13 pure-YAML Espanso prompt templates for software engineers working in browser AI chats, Claude Desktop, ChatGPT, and IDEs. Copy a code block, stack trace, or git diff first, then expand the trigger to wrap your clipboard in a structured prompt. Contains zero shell commands or external scripts.

## Install

```bash
espanso install ai-code-review-prompts
```

## Triggers

| Trigger | Description |
| --- | --- |
| `:ai-review` | Strict code review for bugs, race conditions, security flaws, and regressions (`{{clipb}}`) |
| `:ai-bugfix` | Root-cause failure diagnosis without try/catch band-aids (`{{clipb}}` + `$|$`) |
| `:ai-refactor` | Behavior-preserving refactor preserving types and public signatures (`{{clipb}}`) |
| `:ai-tests` | Focused unit test suite covering happy path, boundaries, and errors (`{{clipb}}`) |
| `:ai-sqlopt` | SQL / Postgres query & composite index analysis (`{{clipb}}`) |
| `:ai-threat` | Endpoint / design security & IDOR threat review (`{{clipb}}`) |
| `:ai-commit` | Imperative Git commit message from copied diff (`{{clipb}}`) |
| `:ai-explain` | Module state, side-effect, and invariant walkthrough (`{{clipb}}`) |
| `:ai-prd` | Concise 1-page engineering spec / PRD outline (`$|$`) |
| `:ai-regex` | Non-catastrophic regular expression builder & token breakdown (`$|$`) |
| `:ai-schema` | Strict JSON Schema output contract (`$|$`) |
| `:ai-sum` | Zero-fluff executive summary & open decisions (`{{clipb}}`) |
| `:ai-rewrite` | Tighten prose to plain, direct English (`{{clipb}}`) |

Also available in Raycast, Alfred, CSV, and one-click Mac cloud-sync format at [slashtype.co/snippet-packs/ai-prompts-claude-chatgpt](https://slashtype.co/snippet-packs/ai-prompts-claude-chatgpt) and [github.com/founden-bot/mac-snippet-packs](https://github.com/founden-bot/mac-snippet-packs).

## License

CC0 1.0 (Public Domain)
