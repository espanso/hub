# Yap Offline Dictation Templates

Structured dictation templates and voice-to-text workflow snippets for [Espanso](https://espanso.org/) on macOS, Windows, and Linux. Designed for hands-free and offline voice typing with [Yap](https://yapapp.cc/download?utm_source=espanso-hub&utm_medium=store&utm_campaign=espanso-dictation) or any dictation tool.

## Triggers

| Trigger | Expands To |
| --- | --- |
| `:yap-note` | Dated note header with Summary and Action Items (cursor placed ready to dictate) |
| `:yap-meeting` | Meeting notes template with date, topic, attendees, Decisions, and Next Steps |
| `:yap-soap` | Dated clinical SOAP note template (Subjective, Objective, Assessment, Plan) |
| `:yap-legal` | Dated legal matter note template (Facts, Issues, Analysis & Next Steps) |
| `:yap-prompt` | Structured voice-to-prompt coding brief for AI coding assistants |
| `:yap-interview` | Dated interview transcript and highlights template |
| `:yap-transcribe` | Local offline audio transcription CLI command (`npx -y @yapapp-cc/yap-mcp`) |
| `:yap-words` | Local Yap `custom-words.json` starter block |

## Installation

```bash
espanso install yap-dictation
```

## Privacy

This package contains pure Espanso YAML match templates only. Zero shell scripts, zero external dependencies, and zero network calls.
