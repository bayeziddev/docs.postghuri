# Addresses

All addresses are on `https://postghuri.connectwithbayezid.it.com`.

## For agents

| Address | Method | Does |
|---|---|---|
| `/mcp` | POST | The MCP server |
| `/.well-known/oauth-protected-resource/mcp` | GET | Which server gives access to `/mcp` |
| `/.well-known/oauth-authorization-server` | GET | The sign-in server's metadata |
| `/register` | POST | Registers a client |
| `/authorize` | GET | Where the owner's browser starts |
| `/token` | POST | Gives and renews tokens |

## For Facebook

| Address | Method | Does |
|---|---|---|
| `/facebook/callback` | GET | Return address after Facebook Login |
| `/facebook/deletion` | POST | Receives signed deletion requests |

## For people

| Address | Shows |
|---|---|
| `/app` | The dashboard, after sign-in |
| `/data-deletion` | The state of a deletion request |
| `/privacy` | Privacy policy |
| `/terms` | Terms |
| `/roadmap` | What comes next |

There is no public REST API. MCP is the way in for programs.
