# Who can use it

Today only the owner of PostGhuri can sign in. There is no sign-up page, no price list and no payment.

## What is ready for customers

The database has room for them, so that opening PostGhuri later does not mean rebuilding it:

| Part | What it will hold |
|---|---|
| Workspace | One customer's posts, Pages and agents, kept apart from every other customer's |
| Members | People in a workspace, as owner, editor or viewer |
| Sign-in keys | A personal key for each member. Only a hash is stored |
| Plans and subscriptions | How many Pages, members, agents and posts a workspace may have, and until when |
| Payments | The amount and the provider's reference, counted once |

These tables are not used yet. Signing in with a customer key does not work.

## What must happen before it opens

PostGhuri uses Meta's official API, and Meta has its own conditions for an app that manages other businesses' Pages:

1. **Business Verification** of the business behind the app.
2. **App Review**, which gives Advanced Access for each permission the app uses.
3. A yearly **Data Use Checkup** after that.

Until these are done, Facebook lets only people with a role on the app connect a Page. The rules are on Meta's pages about [access levels](https://developers.facebook.com/docs/graph-api/overview/access-levels) and [Business Verification](https://developers.facebook.com/docs/development/release/business-verification).

Inside PostGhuri, separate sign-in for each customer and stronger sign-in for the owner still have to be built.
