# Approval and scheduling

## Approval

Only the owner approves, in the dashboard. Agents have no tool for it. A post must be approved before it can be scheduled or published.

## Scheduling

- Times are entered and shown in Bangladesh time.
- A clock runs every minute and sends at most one post each time.
- PostGhuri uses its own clock and not Facebook's scheduler, so that later platforms can work the same way.

## Never twice

Before a post is sent, PostGhuri claims it in one database step. Only one claim can succeed.

If the platform does not answer clearly, for example after a timeout, the post becomes `needs_check`. PostGhuri then looks for it on the Page. If it finds the post, it marks it as published. If not, the owner decides. It is never sent again automatically.

## Videos

Facebook processes a video before it is visible. During that time the post is `needs_check`. It becomes `published` when it is visible on the Page.

## Tries

When a problem may pass by itself, PostGhuri tries up to 3 times, with a pause of 5 to 10 minutes between tries. When Facebook asks for fewer calls, it waits an hour.
