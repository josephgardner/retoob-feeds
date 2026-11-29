# Retoob Feed Profile B, draft 1

**Status:** Public draft. This version describes the `b-draft-1` format. A connector can publish a
playable video list at any public HTTPS URL. Readers subscribe directly by URL,
with no Retoob account, backend, or source-specific integration.

Feeds use [JSON Feed 1.1](https://www.jsonfeed.org/version/1.1/) with Retoob fields
in `_retoob`. The [feed schema](https://algoplay.com/retoob-feeds/schemas/retoob-feed-b-draft-1.schema.json) checks
document structure. This document also defines identity, refresh, safety, and
migration rules. Publishers and readers may ignore unknown descriptive fields.

## Feed and card identity

Serve one UTF-8 JSON object, without duplicate keys, containing the complete
current list. Omit `next_url`. Use `items: []` for a valid empty list. A feed
must fit within 10 MiB (10,485,760 bytes) after decoding HTTP content encodings,
and contain at most 1,000 items. The array defines publisher order.

| Feed field | Required | Meaning |
| --- | --- | --- |
| `version` | Yes | `https://jsonfeed.org/version/1.1` |
| `title` | Yes | Nonblank plain-text list name |
| `feed_url` | Yes | Stable list identity and the effective URL of the successful response after redirects, using the reader's normal HTTPS URL canonicalization |
| `items` | Yes | Complete ordered array of cards |
| `_retoob.profile` | Yes | `"b-draft-1"` |
| `home_page_url` | No | HTTPS page for the feed |
| `description` | No | Plain-text summary |

| Item field | Required | Meaning |
| --- | --- | --- |
| `id` | Yes | Stable card identity within the feed, preserved through edits and reordering |
| `title` | Yes | Nonblank plain-text card title |
| `url` | Yes | Human-facing HTTPS page for the card |
| `content_text` | Yes | Plain text, which may be empty |
| `image` | No | HTTPS thumbnail URL |
| `date_published`, `date_modified` | No | The card's publication and modification times |
| `_retoob.media_id` | Yes | Stable identity of the underlying video across feeds |
| `_retoob.playback` | Yes | Playback descriptor defined below |
| `_retoob.recommendations` | No | Source occurrences, possibly empty |

Card IDs and media IDs are each unique in one feed. A reader uses the pair
of feed identity and card ID for selection. A new effective URL creates a new
list identity. A media ID can appear in multiple feeds and link cards about
the same video. Use `youtube:<video-id>` and `reddit:<media-id>` for those
providers. For other media, use a stable HTTPS identifier or retain an existing
stable identity when migrating. Treat IDs as opaque nonblank strings. Use at
most 1,024 characters (1,024 UTF-16 code units for the TV reader) and omit
U+0000 through U+001F. Never reuse a card ID for a different video.

## Playback

Set item `_retoob.playback.mode` to one of these values.

| Mode | Fields | Purpose |
| --- | --- | --- |
| `direct` | One JSON Feed `attachments` entry with `url` and `mime_type` | Play a media file or stream |
| `external` | A nonblank `playback.provider` and item `external_url` | Open a provider watch page |
| `web` | Item `external_url` | Open a browser page |
| `unavailable` | Optional plain-text `playback.reason` | Display the card without playback and show a default reason if omitted |

Publish MP4 as `video/mp4`, DASH as `application/dash+xml`, and HLS as
`application/vnd.apple.mpegurl` or `application/x-mpegurl`. A YouTube
descriptor uses provider `youtube` and the canonical watch URL
`https://www.youtube.com/watch?v=<video-id>`. The 11-character ID must match
`media_id`. Choose playback handlers in the reader. When a valid descriptor
has no supported handler, a reader may offer the human-facing item `url`.

The optional `playback.start_seconds` defaults to zero. Offsets and durations
are integers from 0 through 2,147,483,647. Write them as JSON integers without a
decimal point or exponent.

## Creator, dates, and provenance

| Optional item `_retoob` field | Meaning |
| --- | --- |
| `creator` | Object with a nonblank `name` and optional HTTPS `url` for the media creator |
| `duration_seconds` | Video duration |
| `media_published_at` | Publication time of the underlying video |
| `sort_at` | Listed date for reader views that sort by date. If absent, use `date_published`. An explicit `null` means the listed date is unknown. |
| `date_basis` | `publication`, `recommendation`, `import`, or `unknown`. Use `unknown` exactly when the listed date is unavailable. If omitted, use `publication` for a known listed date and `unknown` otherwise. |

Each recommendation has an `id` unique within the card and a `basis`.
Use `mention` for a source post that links to the video and `explicit` for
a deliberate recommendation. Use `inferred` or `unknown` where applicable.
Keep separate occurrences when multiple posts link to one video.

| Optional recommendation field | Meaning |
| --- | --- |
| `kind` | `manual`, `feed`, `playlist`, `community`, or `catalogue`. Defaults to `manual` for explicit recommendations and `feed` otherwise. |
| `attributed_to`, `attribution_url` | Display name and optional attribution link. Supply the name when including the link. |
| `source_url`, `discussion_url` | Source and discussion links |
| `upstream_id` | Source's own occurrence ID |
| `note` | Plain-text note associated with this occurrence |
| `published_at` | Time of the recommendation, if recorded as such |
| `created_at` | Time the occurrence record was created |
| `source_date` | Upstream publication date object with `value` and `precision` |
| `date_untrusted` | Boolean marking uncertain date evidence. Defaults to false. |
| `start_seconds` | Playback offset associated with this occurrence. Defaults to zero. |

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
[Profile 1](https://algoplay.com/retoob-feeds/spec/). The Algoplay rollout retains the original Profile 1
URLs for readers and independent direct subscriptions.

In a [version 1 collection](https://algoplay.com/retoob-feeds/schemas/retoob-directory-v1.schema.html), a publisher may add
`replaces_url` to an entry with the new Profile B `url`. Use distinct new and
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
