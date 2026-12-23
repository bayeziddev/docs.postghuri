# What each platform needs

Only Facebook works today. The others are planned, one at a time. The facts come from each platform's official documentation, read on 2026-12-22. Nothing is guessed: a platform whose page was not read yet has no table.

## Facebook Pages

Works today. Account: a Page your business manages.

| Part | Needed | Note |
|---|---|---|
| Text | yes | PostGhuri needs it to recognise the post |
| Link | optional | Not together with a photo or video |
| Photo | optional | JPEG or PNG, up to 5 MB here |
| Photo alt text | optional |  |
| Video | optional | MP4, up to 95 MB here |
| Video title | optional |  |
| Subtitles | optional | SRT file, up to 200 KB. Not built yet |
| Thumbnail | optional | Not built yet |

Source: [official documentation](https://developers.facebook.com/docs/graph-api/reference/page/videos/)

## Instagram

Planned. Account: a professional account.

| Part | Needed | Note |
|---|---|---|
| Photo or video | yes | Photos must be JPEG, up to 8 MB. Reels run 3 seconds to 15 minutes, up to 300 MB |
| Caption | optional | Up to 2,200 characters and 30 hashtags |
| Photo alt text | optional | Up to 1,000 characters |
| Reel cover | optional | JPEG |

Source: [official documentation](https://developers.facebook.com/docs/instagram-platform/content-publishing/)

## YouTube

Planned. Account: a channel, with Google sign-in.

| Part | Needed | Note |
|---|---|---|
| Video | yes |  |
| Title | optional | Up to 100 characters. YouTube calls it “unknown” if empty, so PostGhuri will ask for it |
| Description | optional | Up to 5,000 characters |
| Visibility | optional | Public, unlisted or private. Public if not set |
| Made for kids | optional |  |
| Subtitles | optional | With a language and a name, up to 20 MB |
| Thumbnail | optional | JPEG or PNG |
| Tags | optional | Up to 500 characters in total |

Source: [official documentation](https://developers.google.com/youtube/v3/docs/videos)

## Threads

Planned. Account: a public profile of an adult.

| Part | Needed | Note |
|---|---|---|
| Text | yes | Up to 500 characters. Optional when there is a photo or video |
| Photo | optional | JPEG or PNG, up to 8 MB |
| Video | optional | MP4 or MOV, up to 5 minutes |
| Topic tag | optional | One per post |

Source: [official documentation](https://developers.facebook.com/docs/threads/posts)

## TikTok

Planned. Account: to be checked.

## LinkedIn

Planned. Account: to be checked.

## X

Planned. Account: to be checked.
