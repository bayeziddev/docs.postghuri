# Tools

An agent sees only the tools that its permissions allow. Answers are JSON inside a text block.

| Tool | Permission | Does |
|---|---|---|
| [get_overview](#get_overview) | `posts:read` | The Pages, the time, the limits |
| [list_posts](#list_posts) | `posts:read` | Posts, last changed first |
| [get_post](#get_post) | `posts:read` | One post |
| [get_platform_requirements](#get_platform_requirements) | `posts:read` | What each platform needs |
| [create_draft](#create_draft) | `drafts:write` | Saves a new draft |
| [update_draft](#update_draft) | `drafts:write` | Changes the agent's own draft |

## get_overview

No input. Returns the time in Bangladesh and the Pages the owner gave this agent. For each Page: its `page_id` and name, whether it is for testing, whether publishing is paused, the posts of the last hour and day, and both limits.

## list_posts

| Input | Type | Needed | Meaning |
|---|---|---|---|
| `page_id` | text | no | Only this Page. All Pages if left out |
| `status` | text | no | `draft`, `approved`, `scheduled`, `publishing`, `published`, `failed`, `needs_check` or `cancelled` |
| `limit` | whole number | no | 1 to 50. 20 if left out |

## get_post

| Input | Type | Needed | Meaning |
|---|---|---|---|
| `id` | text | yes | The post's ID |

A post looks like this:

```json
{
  "id": "0b1f7c1e-3f0a-4c56-9a53-2f1d6a1f9b10",
  "page": "Example Page",
  "status": "draft",
  "version": 1,
  "text": "We are open until 9 pm this week.",
  "link": null,
  "media": null,
  "alt_text": null,
  "video_title": null,
  "goes_out_or_went_out": null,
  "last_changed": "24 Dec 2026, 12:05 (Bangladesh time)",
  "problem": null,
  "written_by_you": true,
  "facebook_url": null,
  "dashboard_url": "https://postghuri.connectwithbayezid.it.com/app/posts/0b1f7c1e-3f0a-4c56-9a53-2f1d6a1f9b10"
}
```

## get_platform_requirements

No input. Returns the list on [What each platform needs](../pages/platforms.md). Only platforms with the state `live` can be used.

## create_draft

| Input | Type | Needed | Meaning |
|---|---|---|---|
| `page_id` | text | if there are several Pages | The Page's ID from `get_overview` |
| `text` | text | yes | The full text, up to 5,000 characters, without Markdown |
| `link` | text | no | One `https://` address |

```json
{
  "jsonrpc": "2.0",
  "id": 2,
  "method": "tools/call",
  "params": {
    "name": "create_draft",
    "arguments": { "page_id": "1234567890", "text": "We are open until 9 pm this week." }
  }
}
```

Returns the saved post. A draft is for one Page. The owner cannot approve the same text for two Pages within 30 days. Photos and videos are added by the owner in the dashboard.

## update_draft

| Input | Type | Needed | Meaning |
|---|---|---|---|
| `id` | text | yes | The post's ID |
| `version` | whole number | yes | The version you last read |
| `text` | text | yes | The new full text |
| `link` | text | no | Leave out to keep the link. Send an empty text to remove it |

It works only for drafts that this agent wrote and that are not approved yet. If someone changed the draft in the meantime, the call fails. Read the post again and use its new version.
