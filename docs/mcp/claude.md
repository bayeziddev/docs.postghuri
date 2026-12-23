# Connect Claude

1. In Claude, open **Settings**, then **Connectors**, and add a custom connector.
2. Paste the address. Leave the client ID and the secret empty.

```
https://postghuri.connectwithbayezid.it.com/mcp
```

3. Choose **Connect**. PostGhuri opens and shows the agent's name.
4. Choose **Review the request** and sign in if you are asked.
5. Check that access goes to `claude.ai`, choose the permissions, and choose **Allow**.

> Allow a request only if you started it yourself. Anyone can give an agent any name, so check the address too.

## Try it

Ask Claude:

- "What is planned on my Page this week?"
- "Write a draft about our new opening hours."

Claude answers with the draft's address in the dashboard. Open it, read it, and approve it there.

## Claude Code

```bash
claude mcp add --transport http postghuri https://postghuri.connectwithbayezid.it.com/mcp
```

Then run `/mcp` in Claude Code and sign in.
