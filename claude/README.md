# Replore for Claude

Tell Claude what you are building. Replore finds open source GitHub repos you can start from, explains each licence in plain
words, and checks if a repo is safe to build on. Free, no sign-in.

Install it in Claude Code:

```
/plugin install replore --marketplace chittychat-studio/replore-plugin
```

It adds one skill, `find-open-source`, and one connector, `https://replore.cardzo.co.in/mcp`, with two read-only tools:

- `find_repos`: up to four short searches, ranked by fit, popularity and how freely the code may be used
- `check_repos`: for one to three repos, the OpenSSF security score, known vulnerabilities, install command, licence and latest release

## Try

- Find open source code for an invoicing app with Stripe payments and login
- Is expressjs/express safe to build on?
- I want to sell a booking app without sharing my code. Which open source starters can I use?

## If something goes wrong

- **"GitHub's search limit is used up":** wait a minute and ask again.
- **Nothing matched:** describe the parts of your idea in one or two plain words each, such as "invoicing" or "login".
- **"Could not be checked":** one of the public sources did not answer. Replore says so instead of guessing.
- **Claude answers without Replore:** start with "Use Replore to", or check that the plugin is on in `/plugin`.

## Data

Claude sends the search words, or the repo names, to Replore's server, which asks GitHub, OpenSSF Scorecard and deps.dev. We keep
no log of searches. GitHub's answer to a search is cached for up to one hour and is not linked to anyone. Details:
[privacy](https://github.com/chittychat-studio/replore/blob/main/PRIVACY.md),
[terms](https://github.com/chittychat-studio/replore/blob/main/TERMS.md). Licence notes are a plain summary, not legal advice.

Questions or bugs: [open an issue](https://github.com/chittychat-studio/replore/issues).
