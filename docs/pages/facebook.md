# Connect a Facebook Page

PostGhuri never asks for a Facebook password. Access is given on Facebook's own site and can be taken back there.

> Connecting with Facebook Login is built but not switched on. It has not been tried with a real Facebook account yet. The steps below show how it will work.

## How it will work

1. The owner chooses **Connect a Page with Facebook** on the **Platforms** page.
2. The browser goes to `facebook.com`. The person signs in there if needed.
3. Facebook shows what PostGhuri asks for, and the person chooses the business and the Pages.
4. Facebook sends the browser back with a code that works once.
5. PostGhuri's server swaps the code for an access token and stores it encrypted.
6. The owner chooses which of the shared Pages to add.

A new Page is **locked**. Nothing is posted there. The owner's own Pages do not use this way: they are assigned in Meta Business settings, and each post is written for one of them.

## Official method

This is [Facebook Login for Business](https://developers.facebook.com/docs/facebook-login/facebook-login-for-business), the method that Meta names for apps that work with other businesses' Pages. PostGhuri uses:

- a login configuration, in which the permissions are fixed
- the authorization code, swapped on the server
- a `state` value that ties the answer to the browser that asked
- `appsecret_proof` on every call to Facebook's API

## Who can connect

Until Meta has finished Business Verification and App Review for PostGhuri, only people with a role on the app can connect. See [Who can use it](../start/access.md).

## Taking access back

In PostGhuri, choose **Disconnect** on the **Platforms** page. The token is deleted and the Pages are locked. The business can also remove the app in its Meta business settings, under connected apps.
