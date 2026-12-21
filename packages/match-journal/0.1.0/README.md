# Match Journal for Espanso

Type a short trigger in your editor to insert a blank study card. The cursor starts in the title so you can name the position before writing the analysis. The cards use ordinary text and Markdown headings. They run no scripts, read no clipboard history and make no network requests.

## Install from source

Download the v0.1.0 archive from the [project](https://github.com/poyeshsoftware/espanso-match-journal). Run `espanso path` to locate the configuration directory. Copy just `package.yml` to `match/match-journal.yml` there and restart Espanso. Type `:mjturn` in a blank plain-text document. To uninstall, remove that copy and restart. Keep only one installation to avoid duplicate matches.

## Choose a card

| Trigger | Use it when |
| --- | --- |
| `:mjturn` | You want a short record of one choice before consulting analysis. |
| `:mjcube` | An offer or a take depends on the match score. Record the score from before the game. |
| `:mjline` | Two chess moves look equivalent. Write the strongest reply to each. |
| `:mjclock` | A sound decision left too little time for the rest of the game. |
| `:mjtrial` | You can replay a position with roles reversed. |
| `:mjclub` | A club meeting needs pairings, unresolved results and a follow-up. |
| `:mjretry` | You want to solve a previous position again without seeing the answer. |
| `:mjrow` | You keep an index in a four-column Markdown table. |

## A worked review

For a [backgammon](https://boardgammon.com/) study session, a useful question is whether a strong roll would lose the opportunity to offer the cube. Try a fictional seven-point match at 3–2 with a centered cube. Fill in the board reference and your prediction first. Then write down a roll that could change the opponent’s response. The score alone cannot settle the decision.

For a [chess](https://boardgammon.com/chess/) exercise, start with the position after 1.e4 e5 2.Nf3 Nc6. Use `:mjline` to compare 3.Bb5 and 3.Bc4. Record one reply to each, then test whether the move you preferred actually creates the threat you expected. Schedule a separate recall card for Friday.

## Keep a searchable index

Paste this once and use `:mjrow` for later entries.

```markdown
| ID | Theme | First choice | Retry |
| --- | --- | --- | --- |
| C04 | Development | Bb5 | Friday |
```

Cursor placement can vary in rich-text editors. If it lands at the end, use plain-text mode or remove the cursor marker in your local copy. To adapt the triggers, change the common prefix in the YAML and keep the indentation intact. Avoid putting private player names into notes you intend to share.
