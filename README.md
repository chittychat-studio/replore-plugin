# Replore plugin

Tell your AI what you are building. Replore finds open source GitHub repos you can start from, explains each licence in
plain words, and checks if a repo is safe to build on. Free, no sign-in.

This one small package works in Claude, ChatGPT, Codex, Antigravity and Gemini CLI. They all use the same hosted server:

```
https://replore.cardzo.co.in/mcp
```

## Add it

| Where | How |
| --- | --- |
| Claude Code | `/plugin marketplace add chittychat-studio/replore-plugin`, then `/plugin install replore@replore-plugin` |
| Claude (web, desktop, phone) | Settings, Connectors, Add custom connector, paste the address above |
| ChatGPT | Turn on developer mode, create an app and paste the address above. No sign-in |
| Antigravity | `agy plugin install https://github.com/chittychat-studio/replore-plugin` |
| Gemini CLI | `gemini extensions install https://github.com/chittychat-studio/replore-plugin` |
| Any other MCP client | Add a remote (Streamable HTTP) server with the address above |

## Try

- Find open source code for an invoicing app with Stripe payments and login
- I want to sell a booking app. Which starters can I use without sharing my code?
- Is expressjs/express safe to build on?

## The two tools

| Tool | What it does |
| --- | --- |
| `find_repos` | Up to four short searches, ranked by fit, popularity and how freely the code may be used |
| `check_repos` | For one to three repos: OpenSSF security score, known vulnerabilities, install command, licence, latest release |

Both only read public information. Nothing is changed and no account is needed.

## Privacy and terms

Your AI sends the search words, or the repo names, to Replore's server, which asks GitHub, OpenSSF Scorecard and deps.dev.
We keep no log of searches. Details: [privacy](https://github.com/chittychat-studio/replore/blob/main/PRIVACY.md),
[terms](https://github.com/chittychat-studio/replore/blob/main/TERMS.md). Licence notes are a plain summary, not legal advice.

The server's code is in [chittychat-studio/replore](https://github.com/chittychat-studio/replore) (`functions/mcp.js`).
Questions or bugs: [open an issue](https://github.com/chittychat-studio/replore/issues).
