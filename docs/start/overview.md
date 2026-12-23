# What PostGhuri does

One person holds the reel. Writers and AI agents prepare posts, and nothing goes out before a person approves it.

## The path of a post

1. **Draft.** Written in the dashboard or by an AI agent.
2. **Approved.** The owner has read it and agreed.
3. **Scheduled.** It has a time. Times are in Bangladesh time (UTC+6).
4. **Publishing.** It is being sent to the platform.
5. **Published.** The platform confirmed it, and PostGhuri keeps its address.

A post can also end as:

| Status | Meaning |
|---|---|
| `failed` | The post is certainly not public. The reason is shown |
| `needs_check` | The platform's answer was not clear. PostGhuri looks on the Page and never sends the post again by itself |
| `cancelled` | The owner stopped it |

## What works today

| Part | State |
|---|---|
| Text and photo posts to a Facebook Page | Built. A photo post was published on a test Page |
| Link posts, videos and scheduling | Built, still to be tried on a real Page |
| MCP for AI agents | Built, and tested with two official MCP clients |
| Connecting a Page with Facebook Login | Built, not switched on |
| Comments and replies | Not built |
| Other platforms | Not built. See [What each platform needs](../pages/platforms.md) |
| Accounts for customers | The database is ready. There is no sign-up and nothing is sold |
