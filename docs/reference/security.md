# Security

## What protects a Page

- A person approves every post.
- A new Page starts locked.
- There is a limit per hour and per day, and a pause button.
- Only official APIs are used. There is no browser automation and no password login.

## What protects the access

| Secret | How it is kept |
|---|---|
| The app's own Facebook access | In Cloudflare's secret store. Never shown, logged or given to an agent |
| Access from Facebook Login | Encrypted in the database with AES-GCM. The key is not in the database |
| Agents' tokens and keys | Only a SHA-256 hash is stored |

## What protects the dashboard

- The session cookie is not readable by scripts, is not sent from other sites, and ends after 8 hours.
- A form from another website is refused.
- A strict content security policy blocks foreign scripts.
- Every action is written to a log that cannot be changed or deleted.

## What an agent can see

The MCP address is public, but it opens nothing by itself. An agent gets in only after the owner signs in and allows it, or with a key the owner made. It sees only the Pages the owner chose for it.

## Text is not an instruction

Posts can contain text from other people. PostGhuri tells agents to treat it as content. Whatever a text says, an agent still has no tool to publish.

## Report a problem

Do not open a public issue with details of a weakness, a key or a token. Use the contact details on [sayadbayezid.com](https://sayadbayezid.com).
