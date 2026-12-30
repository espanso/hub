# Automatio web agent

[Automatio](https://automatio.ai) is an AI agent for automation, coding and research. This package brings its web search, page reader and agent into every text field on your computer: a mail, a document, a form, a chat.

| Type | What happens |
|---|---|
| `:websearch` | A form asks for words. Five pages are typed, each with its title and address. |
| `:webread` | A form asks for an address. The text of the page is typed, as Markdown. |
| `:webask` | A form asks for a question. An AI agent looks it up on the web, and its answer is typed. |
| `:webanswer` | Types the answer to your last question, when it took the agent longer than 45 seconds. |
| `:webkey` | Saves your API key. You do this one time. |

## Set up

1. `espanso install automatio`
2. Make an API key at https://automatio.ai/integrations?tab=api-keys
3. Type `:webkey` in an empty text field and paste the key. It is checked before it is saved.

You need Python 3. On Linux and macOS the command `python3` must work; on Windows install it from python.org. No Python packages are needed.

While `:webask` waits for its answer, Espanso does no other expansion, 45 seconds at most.

## Cost and data

Free to start: 1,000 credits, no card. A search or a page costs 1 credit; a question costs what the agent uses. Prices: https://automatio.ai/pricing

What you type in a form goes to automatio.ai with your key, and nothing else does. The key is kept in a file that only you can read: `~/.config/automatio-espanso/api-key`, on Windows `%APPDATA%\automatio-espanso\api-key`. Delete that folder when you remove the package. Privacy: https://automatio.ai/privacy

An AI agent can be wrong. Read an answer before you send it.

Source, tests and questions: https://github.com/automatio-co/automatio-espanso
