# How MCP works here

The [Model Context Protocol](https://modelcontextprotocol.io) is a common way for AI agents to use tools. PostGhuri is a remote MCP server. The agent runs where it is, for example in Claude, and calls PostGhuri over HTTPS.

```
https://postghuri.connectwithbayezid.it.com/mcp
```

## What an agent can do

| Permission | Lets the agent |
|---|---|
| `posts:read` | Read posts, times, limits and platform requirements |
| `drafts:write` | Write drafts, and change its own drafts before they are approved |

An agent can **never** approve, schedule, publish or delete, and it never sees a Facebook token. No tool exists for these things.

## How it goes

1. The owner adds the address in the agent and signs in, or gives the agent an access key.
2. The owner chooses the permissions.
3. The agent reads what is planned and writes a draft.
4. The agent gives the owner the draft's address.
5. The owner reads it and approves it in the dashboard.

## Technical facts

| Fact | Value |
|---|---|
| Transport | Streamable HTTP, `POST` only |
| Protocol versions | `2025-11-25`, `2025-06-18`, `2025-03-26` |
| Sessions | None. Every request stands alone |
| Answers | One JSON answer per request. No event stream |
| Sign-in | OAuth 2.1 with PKCE, or an access key |
| Capabilities | Tools. No resources and no prompts |
| Request size | Up to 64 KB |
| Speed limit | 60 tool calls per minute for each agent |
| Open drafts | 50 for each agent |

## Taking access back

The owner chooses which Pages each agent may see. Posts of other Pages are not shown to it. On the **AI agents** page the owner can change this, and sees every agent and what it did. **Disconnect** ends its access at once.
