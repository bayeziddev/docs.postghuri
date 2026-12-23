# Errors

## Problems an agent can correct

These come back as a normal answer with `isError: true` and a sentence that says what to do.

| Message starts with | What to do |
|---|---|
| Not saved. This asks for likes, comments, shares or tags | Reword the text |
| Not saved. The post changed or is no longer a draft | Read it again with `get_post` |
| Not saved. 50 of your drafts are still waiting | Ask the owner to go through them |
| You can only change drafts that you wrote | Write a new draft |
| There is no post with this ID | Use `list_posts` |
| Too many calls | Wait a minute |

## HTTP status

| Status | Meaning |
|---|---|
| `400` | Not valid JSON, not JSON-RPC 2.0, or an unknown protocol version |
| `401` | No token, or it is wrong, expired or taken back |
| `403` | The request came from another website |
| `405` | Only `POST` is used |
| `413` | Larger than 64 KB |
| `415` | Send `application/json` |

## JSON-RPC codes

| Code | Meaning |
|---|---|
| `-32700` | The body is not JSON |
| `-32600` | The request has the wrong form |
| `-32601` | The method is not supported |
| `-32602` | The tool does not exist, or the owner did not allow it for this agent |

## Token errors

`/token` answers with the standard OAuth names. `invalid_grant` means the code or token is wrong, expired, used or taken back: sign in again. `invalid_target` means the `resource` is not PostGhuri's MCP address.
