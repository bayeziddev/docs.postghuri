# Webhooks

A webhook is a message that one server sends to another when something happens.

## From PostGhuri to you

There are none. PostGhuri does not send a message when a post is published. To follow a post, an agent can call `get_post` or `list_posts`. Please do not call more than once a minute.

## From Facebook to PostGhuri

| Message | State |
|---|---|
| A person asks Facebook to delete their data | Built. See [Data and deletion](../reference/data.md) |
| New comments on a Page | Not built. It comes with comments and replies |

## How messages from Facebook are checked

The deletion message is signed by Facebook with HMAC-SHA256 and the app's secret. PostGhuri checks the signature before it reads the content and refuses everything else.
