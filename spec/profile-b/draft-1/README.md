# Retoob Feed Profile B, draft 1

**Project:** [Retoob repository on GitHub](https://github.com/josephgardner/retoob-feeds)

**Status:** Public draft. This version describes the `b-draft-1` format.

**Supersedes** [Profile 1](../../profile-1/).

**Schemas:** [Feed](https://algoplay.com/retoob-feeds/schemas/retoob-feed-b-draft-1.schema.json)
([reference](https://algoplay.com/retoob-feeds/schemas/retoob-feed-b-draft-1.schema.html)) ·
[Collection](https://algoplay.com/retoob-feeds/schemas/retoob-directory-v1.schema.json)
([reference](https://algoplay.com/retoob-feeds/schemas/retoob-directory-v1.schema.html))

## Introduction

A Retoob feed is a list of playable videos that people can follow by URL.
A film club, for example, can publish a list of short films it recommends.
Members add the feed URL to a reader such as Retoob TV, browse the list, and
play the films from their existing hosts. The reader checks the same feed
URL for updates.

A publisher serves the feed as a JSON document at a public HTTPS URL and
shares that URL. They can write the document by hand or use a connector to
generate it from a source such as a playlist or a community's video posts.
Publishers and readers can use the format without a Retoob account or backend.

Profile B uses [JSON Feed 1.1](https://www.jsonfeed.org/version/1.1/) with Retoob
fields in `_retoob`. The feed schema checks document structure. This draft also
defines identity, refresh, safety, and migration rules. Publishers and readers
may ignore unknown descriptive fields.

## Feed and card identity

The `items` array contains every video card currently in the feed, in the
publisher's chosen order. An empty feed uses `"items": []`.

### Document requirements

- Serve the full list in a single response. Omit
  <a id="feed-next-url" href="#feed-next-url">`next_url`</a>, the JSON Feed pagination field.
- Encode the response as one UTF-8 JSON object. Keys must be unique within each
  object.
- Include at most 1,000 cards. The response must fit within 10 MiB
  (10,485,760 bytes) after decoding HTTP content encodings.

### Feed, card, and media identities

Card IDs and media IDs are each unique in one feed. A reader uses the pair
of feed identity and card ID for selection. A new effective URL creates a new
list identity. A media ID can appear in multiple feeds and link cards about
the same video. Use `youtube:<video-id>` and `reddit:<media-id>` for those
providers. For other media, use a stable HTTPS identifier or retain an existing
stable identity when migrating. Treat IDs as opaque nonblank strings. Use at
most 1,024 characters (1,024 UTF-16 code units for the TV reader) and omit
U+0000 through U+001F. Never reuse a card ID for a different video.

### Required feed fields

- <a id="feed-version" href="#feed-version">`version`</a> — `https://jsonfeed.org/version/1.1`
- <a id="feed-title" href="#feed-title">`title`</a> — Nonblank plain-text list name
- <a id="feed-url" href="#feed-url">`feed_url`</a>
  — Stable list identity and the effective URL of the successful response
  after redirects, using the reader's normal HTTPS URL canonicalization
- <a id="feed-items" href="#feed-items">`items`</a> — Complete ordered array of cards
- <a id="feed-profile" href="#feed-profile">`_retoob.profile`</a> — `"b-draft-1"`

### Optional feed fields

- <a id="feed-home-page-url" href="#feed-home-page-url">`home_page_url`</a> — HTTPS page for the feed
- <a id="feed-description" href="#feed-description">`description`</a> — Plain-text summary

### Required card fields

- <a id="card-id" href="#card-id">`id`</a>
  — Stable card identity within the feed, preserved through edits and reordering
- <a id="card-title" href="#card-title">`title`</a> — Nonblank plain-text card title
- <a id="card-url" href="#card-url">`url`</a> — Human-facing HTTPS page for the card
- <a id="card-content-text" href="#card-content-text">`content_text`</a>
  — Plain-text body of the card, such as a short description or context.
  Use `""` for an empty body.
- <a id="card-media-id" href="#card-media-id">`_retoob.media_id`</a>
  — Stable identity of the underlying video across feeds
- <a id="card-playback" href="#card-playback">`_retoob.playback`</a> — Playback descriptor defined below

### Optional card fields

- <a id="card-image" href="#card-image">`image`</a> — HTTPS thumbnail URL
- <a id="card-date-published" href="#card-date-published">`date_published`</a>
  — The card's publication time
- <a id="card-date-modified" href="#card-date-modified">`date_modified`</a> — The card's modification time
- <a id="card-recommendations" href="#card-recommendations">`_retoob.recommendations`</a>
  — Source occurrences, possibly empty

## Playback

Set item <a id="playback-mode" href="#playback-mode">`_retoob.playback.mode`</a> to one of these values.

- <a id="playback-direct" href="#playback-direct">`direct`</a> plays a media file or stream. Supply one JSON Feed
  <a id="card-attachments" href="#card-attachments">`attachments`</a> entry with
  <a id="attachment-url" href="#attachment-url">`url`</a> and
  <a id="attachment-mime-type" href="#attachment-mime-type">`mime_type`</a>.
- <a id="playback-external" href="#playback-external">`external`</a> opens a provider watch page. Supply a nonblank
  <a id="playback-provider" href="#playback-provider">`playback.provider`</a> and the item’s
  <a id="card-external-url" href="#card-external-url">`external_url`</a>.
- <a id="playback-web" href="#playback-web">`web`</a> opens a browser page using the item’s [`external_url`](#card-external-url).
- <a id="playback-unavailable" href="#playback-unavailable">`unavailable`</a> displays the card without playback. The optional plain-text
  <a id="playback-reason" href="#playback-reason">`playback.reason`</a> overrides the reader’s default reason.

Publish MP4 as `video/mp4`, DASH as `application/dash+xml`, and HLS as
`application/vnd.apple.mpegurl` or `application/x-mpegurl`. A YouTube
descriptor uses provider `youtube` and the canonical watch URL
`https://www.youtube.com/watch?v=<video-id>`. The 11-character ID must match
`media_id`. Choose playback handlers in the reader. When a valid descriptor
has no supported handler, a reader may offer the human-facing item `url`.

The optional <a id="playback-start-seconds" href="#playback-start-seconds">`playback.start_seconds`</a>
defaults to zero. Offsets and durations are integers from 0 through 2,147,483,647.
Write them as JSON integers without a decimal point or exponent.

## Creator, dates, and provenance

### Optional item `_retoob` fields

- <a id="card-creator" href="#card-creator">`creator`</a>
  — Object with a nonblank `name` and optional HTTPS `url` for the media
  creator
- <a id="card-duration-seconds" href="#card-duration-seconds">`duration_seconds`</a> — Video duration
- <a id="card-media-published-at" href="#card-media-published-at">`media_published_at`</a>
  — Publication time of the underlying video
- <a id="card-sort-at" href="#card-sort-at">`sort_at`</a>
  — Listed date for reader views that sort by date. If absent, use
  `date_published`. An explicit `null` means the listed date is unknown.
- <a id="card-date-basis" href="#card-date-basis">`date_basis`</a>
  — `publication`, `recommendation`, `import`, or `unknown`. Use `unknown`
  exactly when the listed date is unavailable. If omitted, use `publication` for a known
  listed date and `unknown` otherwise.

### Recommendation fields

Each recommendation has an <a id="recommendation-id" href="#recommendation-id">`id`</a> unique within the card
and a <a id="recommendation-basis" href="#recommendation-basis">`basis`</a>.
Use `mention` for a source post that links to the video and `explicit` for
a deliberate recommendation. Use `inferred` or `unknown` where applicable.
Keep separate occurrences when multiple posts link to one video.

The following recommendation fields are optional.

- <a id="recommendation-kind" href="#recommendation-kind">`kind`</a>
  — `manual`, `feed`, `playlist`, `community`, or `catalogue`. Defaults to
  `manual` for explicit recommendations and `feed` otherwise.
- <a id="recommendation-attributed-to" href="#recommendation-attributed-to">`attributed_to`</a>
  — Display name
- <a id="recommendation-attribution-url" href="#recommendation-attribution-url">`attribution_url`</a>
  — Attribution link. Include `attributed_to` when supplying this link.
- <a id="recommendation-source-url" href="#recommendation-source-url">`source_url`</a> — Source link
- <a id="recommendation-discussion-url" href="#recommendation-discussion-url">`discussion_url`</a>
  — Discussion link
- <a id="recommendation-upstream-id" href="#recommendation-upstream-id">`upstream_id`</a>
  — Source's own occurrence ID
- <a id="recommendation-note" href="#recommendation-note">`note`</a>
  — Plain-text note associated with this occurrence
- <a id="recommendation-published-at" href="#recommendation-published-at">`published_at`</a>
  — Time of the recommendation, if recorded as such
- <a id="recommendation-created-at" href="#recommendation-created-at">`created_at`</a>
  — Time the occurrence record was created
- <a id="recommendation-source-date" href="#recommendation-source-date">`source_date`</a>
  — Upstream publication date object with `value` and `precision`
- <a id="recommendation-date-untrusted" href="#recommendation-date-untrusted">`date_untrusted`</a>
  — Boolean marking uncertain date evidence. Defaults to false.
- <a id="recommendation-start-seconds" href="#recommendation-start-seconds">`start_seconds`</a>
  — Playback offset associated with this occurrence. Defaults to zero.

### Date and URL formats

Use RFC 3339 timestamps with time zone, seconds, and up to nine fractional
digits. A `source_date` has precision `exact` (UTC timestamp ending in `Z`),
`day` (`YYYY-MM-DD`), `month` (`YYYY-MM`), or `year` (`YYYY`). Omit unknown
optional values except when using the explicit `sort_at: null` override.
Preserve partial precision. A date inferred for sorting does not establish
a source post's exact date. Keep source, recommendation, card, and video
dates distinct.

Use public HTTPS URLs without credentials. Attribution and source reference
links may include fragments. Feed, card, image, creator, and playback URLs omit
fragments. Treat text as plain text and keep claims of attribution separate
from verified identities.

## Refresh and withdrawal

- Serve `application/feed+json` where possible. Readers accept
  `application/json` for static hosting. Use normal HTTP caching and expose
  an ETag where feasible.
- A complete valid HTTP 200 response replaces the previous snapshot. Omitted
  cards are removed, including when the replacement is empty. An unchecked,
  oversized, incomplete, or invalid response cannot replace an accepted list.
- An HTTP 304 tied to a validator for the same effective URL retains the
  snapshot and refreshes its validation time. Readers may retain the last
  validated snapshot after a failure, including HTTP 404, subject to bounded
  stale retention. Retoob TV caps stale use at 24 hours after validation.
- HTTP 410 at the established effective feed URL withdraws the list. Clear
  stored contents and keep the subscription unavailable. A redirected HTTP
  410 at a different effective URL does not withdraw an established list.
  Serialize refreshes or fence superseded responses so a slow response cannot
  restore withdrawn contents.
- Fetch feeds, images, and media anonymously over public HTTPS. Validate
  every fetch destination and redirect, including resolved addresses, block
  private networks, and enforce request and response bounds. A feed cannot
  choose a package, executable, or handler. A schema check alone cannot
  validate HTTP behavior, destination safety, or availability.

Static GitHub Pages hosting provides the JSON feed but cannot return a
publisher-controlled 410. A publisher on a static host can publish a valid
empty snapshot to remove all cards on the next successful refresh.

## Profile 1 and collection migration

Profile B uses distinct feed URLs and a separate reader cache namespace from
[Profile 1](../../profile-1/). The Algoplay rollout retains the original Profile 1
URLs for readers and independent direct subscriptions.

In a [version 1 collection](https://algoplay.com/retoob-feeds/schemas/retoob-directory-v1.schema.html), a publisher may add
<a id="collection-replaces-url" href="#collection-replaces-url">`replaces_url`</a> to an entry with the new Profile B `url`. Use distinct new and
old URLs. Use each URL at most once as a target or predecessor and omit the
predecessor as a target in the same collection. Those rules exclude chains,
cycles, and conflicting replacements.

For a collection refresh, apply a replacement only if its predecessor belonged
to the previously accepted membership of that collection. The TV transfers
direct ownership for an eligible predecessor, coalesces an existing target
subscription, and retains the target's own preferences where present. It
carries hidden status to a newly followed target and can copy a reading position
that is available in the current session if the target lacks one. Stable card
IDs let the reader restore that position. A direct subscription outside that previous membership stays
independent. A fresh import follows the target URLs without migrating old
preferences. A feed can also be subscribed to directly without a collection.

Collections have their own HTTP rules. In the TV reader a collection root
HTTP 404 or 410 clears its governed references while preserving independent
direct subscriptions.

## Examples and validation

- [Manual screening list](examples/manual.json) with an
  MP4, a YouTube video, and explicit curator notes in authored order.
- [Reddit-style list](examples/reddit-videos.json) with
  multiple mentions of one YouTube video and a native DASH clip.

Validate local feed files using the pinned schema and additional checks for
duplicates, listed dates, YouTube identity, and the file size.

```sh
python3 -m pip install -r scripts/requirements-protocol.txt
python3 scripts/profile_b.py --schema spec/profile-b/draft-1/examples/*.json
```
