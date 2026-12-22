# Text dividers and matching headings

Type `:tdstar:` to insert `─── ⋆ ✦ ⋆ ───`. Add `short` or `long` before the final colon to change its width.

I’m Ariel from CopySprig. I made this set for notes where a heading, a divider and a list belong together. Here’s a reading list you can try in a plain text editor.

```text
✧ Reading list ✧
─── ⋆ ✦ ⋆ ───
✦ The Secret Garden
✦ Little Women
```

1. Type `:tdstarhead:`. The cursor hint puts the insertion point between the marks in editors that support it. Type `Reading list`.
2. On the next line, type `:tdstar:`.
3. Start each book on a new line with `:tdstaritem:`. The marker includes one trailing space.

You control the line breaks. The shortcuts use plain text and four cursor hints. They run no scripts and make no network requests.

## Installation

Use one copy of the shortcuts. If you already added the standalone `text-dividers.yml` to your match folder, move that file outside the folder before installing the Hub version. Keep a backup of any edits.

Once the package is published on the Hub, run `espanso install text-dividers`. To remove that version, run `espanso uninstall text-dividers`.

## All 42 shortcuts

Each shortcut starts with `:td`. Add a theme, optionally add a variation, then type the closing colon. The words “Your title” below mark where you type. If the cursor lands at the end, move it between the two marks.

### Star

| Type | Result |
| --- | --- |
| `:tdstarshort:` | `─ ⋆ ✦ ⋆ ─` |
| `:tdstar:` | `─── ⋆ ✦ ⋆ ───` |
| `:tdstarhead:` | `✧ Your title ✧` |
| `:tdstaritem:` | `✦` |
| `:tdstarend:` | `⋆ ˚ ✧ ˚ ⋆` |
| `:tdstarlong:` | `───── ⋆ ✦ ⋆ ─────` |
| `:tdstartrailshort:` | `★ ── · ☆ · ˚` |
| `:tdstartrail:` | `★ ────── · ☆ · ˚` |
| `:tdstartraillong:` | `★ ────────── · ☆ · ˚` |

### Heart

| Type | Result |
| --- | --- |
| `:tdheartshort:` | `─ · ♥ · ─` |
| `:tdheart:` | `─── · ♥ · ───` |
| `:tdhearthead:` | `♡ Your title ♡` |
| `:tdheartitem:` | `♡` |
| `:tdheartend:` | `♡ ˚ ♥ ˚ ♡` |
| `:tdheartlong:` | `───── · ♥ · ─────` |
| `:tdhearttrailshort:` | `♥ ── · ♡ · ˚` |
| `:tdhearttrail:` | `♥ ────── · ♡ · ˚` |
| `:tdhearttraillong:` | `♥ ────────── · ♡ · ˚` |

### Flower

| Type | Result |
| --- | --- |
| `:tdflowershort:` | `─ • ✿ • ─` |
| `:tdflower:` | `─── • ✿ • ───` |
| `:tdflowerhead:` | `❀ Your title ❀` |
| `:tdfloweritem:` | `✿` |
| `:tdflowerend:` | `✿ · ❀ · ✿` |
| `:tdflowerlong:` | `───── • ✿ • ─────` |
| `:tdflowertrailshort:` | `✿ ── · ❀ · ˚` |
| `:tdflowertrail:` | `✿ ────── · ❀ · ˚` |
| `:tdflowertraillong:` | `✿ ────────── · ❀ · ˚` |

### Music

| Type | Result |
| --- | --- |
| `:tdmusicshort:` | `─ ♪ ♬ ♪ ─` |
| `:tdmusic:` | `─── ♪ ♬ ♪ ───` |
| `:tdmusichead:` | `♫ Your title ♫` |
| `:tdmusicitem:` | `♪` |
| `:tdmusicend:` | `♩ ılı ♫ ılı ♩` |
| `:tdmusiclong:` | `───── ♪ ♬ ♪ ─────` |
| `:tdmusictrailshort:` | `♬ ── · ♩ · ˚` |
| `:tdmusictrail:` | `♬ ────── · ♩ · ˚` |
| `:tdmusictraillong:` | `♬ ────────── · ♩ · ˚` |

### Plain

| Type | Result |
| --- | --- |
| `:tdplainshort:` | `-------` |
| `:tdplain:` | `-----------` |
| `:tdplainlong:` | `---------------` |
| `:tdplaintrailshort:` | `.......` |
| `:tdplaintrail:` | `...........` |
| `:tdplaintraillong:` | `...............` |

Some Markdown editors turn a row of hyphens into a horizontal rule. Try `:tdplaintrail:` for dots. For navigable headings, apply your editor’s heading style. Symbol spacing depends on the font.
