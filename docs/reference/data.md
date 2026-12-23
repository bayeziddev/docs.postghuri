# Data and deletion

The [privacy policy](https://postghuri.connectwithbayezid.it.com/privacy) is the full and binding text. This page explains the technical side.

## What is stored

| Data | Why |
|---|---|
| Posts, photos, videos, times and status | To publish them |
| The Page's name and ID, and the IDs of published posts | To post to the right Page, once |
| Agents' names, permissions and calls | So that the owner sees what they did |
| With Facebook Login: the ID of the account and business, and the encrypted token | To use the access that was given |

Photos and videos are deleted from storage within a few hours after a post is published or cancelled.

## Disconnecting

**Disconnect** deletes the token, the account ID and the business ID, and locks the Pages.

## Deletion through Facebook

A person can remove an app in their Facebook settings and ask for their data to be deleted. Facebook then sends a signed request to PostGhuri, in the form that [Meta describes](https://developers.facebook.com/docs/development/create-an-app/app-dashboard/data-deletion-callback).

1. PostGhuri checks the signature.
2. If it knows the account, it deletes the access at once.
3. If it does not, the request waits for a person, and the status page says so.
4. Facebook gives the person a code and an address where they can see the state.
