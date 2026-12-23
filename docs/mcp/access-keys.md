# Connect Manus and others

Some clients cannot open a sign-in page. For them the owner makes an access key.

## Make a key

1. In the dashboard, open **AI agents**.
2. Enter a name, choose the permissions, and choose **Make access key**.
3. Copy the key. It is shown once, and PostGhuri keeps only a hash.

A key starts with `pgk_` and works for 90 days.

## Use it

Send it with every request:

```
Authorization: Bearer pgk_YOUR_KEY
```

In Manus: **Settings**, **Integrations**, **Custom MCP Servers**, **Add Server**. Enter the MCP address and this header.

## Test it from a terminal

```bash
curl https://postghuri.connectwithbayezid.it.com/mcp \
  -H "Authorization: Bearer $POSTGHURI_KEY" \
  -H "Content-Type: application/json" \
  -H "Accept: application/json, text/event-stream" \
  -d '{"jsonrpc":"2.0","id":1,"method":"tools/list"}'
```

## Keep it safe

- Treat a key like a password. Do not put it in a chat, a repository or a web page.
- Make one key for each client, so that you can take back one without the others.
- If a key may have leaked, choose **Disconnect** for it and make a new one.
