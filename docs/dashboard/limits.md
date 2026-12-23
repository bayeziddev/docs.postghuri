# Limits and pauses

## Limits per Page

Each Page has a limit per hour and per day. The overview in the dashboard shows both and how much is used. A post that is over the limit waits. A post that is more than 6 hours late is not sent any more and becomes `failed`.

## The pause button

**Pause** stops all publishing for the Page at once. Scheduled posts stay where they are and go out after you resume.

## Automatic pause

PostGhuri pauses a Page by itself when the platform reports a problem that would hit every later post:

| Problem | What to do |
|---|---|
| Token | The access has ended or was taken back. Connect again |
| Permission | The app lost a permission or its access to the Page |
| Policy | Facebook blocked an action. Read the message in Facebook before you resume |

## Facebook's own limits

PostGhuri reads how much of Facebook's limit is used and stops early, at 75 percent.
