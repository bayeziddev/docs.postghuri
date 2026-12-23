# Sign-in with OAuth

Most MCP clients do all of this by themselves. This page is for people who build one.

PostGhuri follows the MCP authorization specification: OAuth 2.1, authorization code with PKCE, public clients without a secret.

## 1. Discovery

A call without a token gets `401` with the address of the metadata:

```
WWW-Authenticate: Bearer resource_metadata="https://postghuri.connectwithbayezid.it.com/.well-known/oauth-protected-resource/mcp", scope="posts:read drafts:write"
```

The authorization server's metadata is at `/.well-known/oauth-authorization-server`.

## 2. Registration

```bash
curl https://postghuri.connectwithbayezid.it.com/register \
  -H "Content-Type: application/json" \
  -d '{"client_name":"My agent","redirect_uris":["https://agent.example/callback"]}'
```

- One to five return addresses.
- They must be `https://`, or `http://` on `localhost`, `127.0.0.1` or `[::1]`.
- The answer has a long `client_id`. There is no client secret.

## 3. Authorization

Send the owner's browser to `/authorize` with:

| Parameter | Value |
|---|---|
| `response_type` | `code` |
| `client_id` | From the registration |
| `redirect_uri` | Exactly as registered. On your own computer the port may differ |
| `code_challenge` | SHA-256 of the verifier, as base64url |
| `code_challenge_method` | `S256` |
| `scope` | `posts:read drafts:write`, or one of them |
| `state` | Your own random value |
| `resource` | `https://postghuri.connectwithbayezid.it.com/mcp` |

The owner may allow less than you asked for. The browser comes back with `code`, `state` and `iss`, or with `error=access_denied`. Check `state` and `iss`.

## 4. Tokens

```bash
curl https://postghuri.connectwithbayezid.it.com/token \
  -d grant_type=authorization_code \
  -d client_id="$CLIENT_ID" \
  -d code="$CODE" \
  -d redirect_uri=https://agent.example/callback \
  -d code_verifier="$VERIFIER"
```

| What | Works for |
|---|---|
| Code | 5 minutes, once |
| Access token | 1 hour |
| Refresh token | 30 days, once. Each refresh gives a new one |

## 5. Refresh

Send `grant_type=refresh_token`, `client_id` and `refresh_token`. Save the new refresh token before you use it.

If the answer got lost, the same refresh token can be sent again within one minute. If it is used later than that, PostGhuri treats it as stolen and disconnects the agent.
