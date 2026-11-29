# Retoob Feed Profile B, draft 1

**Project:** [Retoob repository on GitHub](https://github.com/josephgardner/retoob-feeds)

**Status:** Public draft. This version describes the `b-draft-1` format.

**Supersedes** [Profile 1](../../profile-1/).

**Schemas:** [Feed](https://algoplay.com/retoob-feeds/schemas/retoob-feed-b-draft-1.schema.json)
([reference](https://algoplay.com/retoob-feeds/schemas/retoob-feed-b-draft-1.schema.html)) ·
[Collection](https://algoplay.com/retoob-feeds/schemas/retoob-directory-v1.schema.json)
([reference](https://algoplay.com/retoob-feeds/schemas/retoob-directory-v1.schema.html))

<h2 id="introduction">1. Introduction</h2>

A Retoob feed is a list of playable videos that people can follow by URL. A film club can write a feed by hand, and a community can use a connector to generate one from its posts. The publisher serves the result at a public HTTPS URL. Members add that URL to a compatible reader, play the videos from their existing hosts, and see changes when the reader refreshes. Anyone can publish a feed without a Retoob account or backend.

Here is a feed with one film. The card’s `url` opens the club’s page about the film. The attachment’s `url` identifies the file to play.

```json
{
  "version": "https://jsonfeed.org/version/1.1",
  "title": "Film club",
  "feed_url": "https://club.example/feed.json",
  "_retoob": { "profile": "b-draft-1" },
  "items": [
    {
      "id": "opening-film",
      "title": "Opening film",
      "url": "https://club.example/films/opening",
      "content_text": "",
      "attachments": [
        {
          "url": "https://media.example/opening.mp4",
          "mime_type": "video/mp4"
        }
      ],
      "_retoob": {
        "media_id": "https://media.example/films/opening",
        "playback": { "mode": "direct" }
      }
    }
  ]
}
```

**Contents**

1. [Introduction](#introduction)
2. [Conventions and conformance](#conformance)
3. [Feed document](#feed-document)
4. [Video cards](#video-cards)
5. [Attribution and dates](#attribution-and-dates)
6. [Refresh and withdrawal](#refresh-and-withdrawal)
7. [Security and privacy](#security-and-privacy)
8. [References](#references)

[Appendix A. Collection migration](#profile-1-and-collection-migration) · [Appendix B. Examples and validation](#examples-and-validation)

<h2 id="conformance">2. Conventions and conformance</h2>

A *card* is one JSON Feed item describing a video. A *snapshot* is the complete, ordered list a reader accepts from one response. A *recommendation* records an occurrence, such as a club member choosing a film or a community post linking to it. Several occurrences can belong to one card.

Profile B uses JSON Feed 1.1 and adds a `_retoob` object at the feed and item levels. A name such as `_retoob.playback.mode` describes a path through nested objects. The feed-level `_retoob.profile` identifies the wire format. This draft describes the value `"b-draft-1"`. Readers and publishers may ignore unknown descriptive fields.

The schema describes document structure. Publishers also observe the identity, ordering, and size rules below. Readers validate a complete response before replacing their accepted snapshot.

<h2 id="feed-document">3. Feed document</h2>

<span id="feed-and-card-identity"></span>

The `items` array contains every video card currently in the feed, in the
publisher's chosen order. An empty feed uses `"items": []`.

<h2 id="document-requirements">3.1. Document requirements</h2>

- Serve the full list in a single response. Omit
  <span id="feed-next-url">`next_url`</span>, the JSON Feed pagination field.
- Encode the response as one UTF-8 JSON object. Keys must be unique within each
  object.
- Include at most 1,000 cards. The response must fit within 10 MiB
  (10,485,760 bytes) after decoding HTTP content encodings.

<h2 id="required-feed-fields">3.2. Required feed fields</h2>

See the [JSON Feed top-level field definitions](https://www.jsonfeed.org/version/1.1/#top-level).

- <span id="feed-version">`version`</span> — `https://jsonfeed.org/version/1.1`
- <span id="feed-title">`title`</span> — Nonblank plain-text list name
- <span id="feed-url">`feed_url`</span>
  — Stable list identity and the effective URL of the successful response
  after redirects, using the reader's normal HTTPS URL canonicalization
- <span id="feed-items">`items`</span> — Complete ordered array of cards
- <span id="feed-profile">`_retoob.profile`</span> — `"b-draft-1"`

<h2 id="optional-feed-fields">3.3. Optional feed fields</h2>

- <span id="feed-home-page-url">`home_page_url`</span> — HTTPS page for the feed
- <span id="feed-description">`description`</span> — Plain-text summary

<h2 id="video-cards">4. Video cards</h2>

<h2 id="feed-card-and-media-identities">4.1. Feed, card, and media identities</h2>

Card IDs and media IDs are each unique in one feed. A reader uses the pair
of feed identity and card ID for selection. A new effective URL creates a new
list identity. A media ID can appear in multiple feeds and link cards about
the same video. Use `youtube:<video-id>` and `reddit:<media-id>` for those
providers. For other media, use a stable HTTPS identifier or retain an existing
stable identity when migrating. Treat IDs as opaque nonblank strings. Use at
most 1,024 characters (1,024 UTF-16 code units for the TV reader) and omit
U+0000 through U+001F. Never reuse a card ID for a different video.

<h2 id="required-card-fields">4.2. Required card fields</h2>

See the [JSON Feed item field definitions](https://www.jsonfeed.org/version/1.1/#items). Profile B requires a string ID, a title, a human-facing URL, and a plain-text body for every card. An HTML-only body or numeric ID makes a Profile B snapshot invalid.

- <span id="card-id">`id`</span>
  — Stable card identity within the feed, preserved through edits and reordering
- <span id="card-title">`title`</span> — Nonblank plain-text card title
- <span id="card-url">`url`</span> — Human-facing HTTPS page for the card
- <span id="card-content-text">`content_text`</span>
  — What the publisher wants to say about this video, in plain text. Use `""` when the title is enough. A recommender’s comment belongs in that occurrence’s `note`.
- <span id="card-media-id">`_retoob.media_id`</span>
  — Stable identity of the underlying video across feeds
- <span id="card-playback">`_retoob.playback`</span> — [Playback descriptor](#playback)

<h2 id="optional-card-fields">4.3. Optional card fields</h2>

- <span id="card-image">`image`</span> — HTTPS thumbnail URL
- <span id="card-date-published">`date_published`</span>
  — The card's publication time
- <span id="card-date-modified">`date_modified`</span> — The card's modification time
- <span id="card-recommendations">`_retoob.recommendations`</span>
  — [Source occurrences](#recommendation-fields), possibly empty

<h2 id="playback">4.4. Playback</h2>

The reader selects a playback handler using <span id="playback-mode">`_retoob.playback.mode`</span>. A publisher supplies one of four modes.

- <span id="playback-direct">`direct`</span> — Play a file or stream. Supply exactly one <a id="card-attachments" href="https://www.jsonfeed.org/version/1.1/#attachments">JSON Feed attachment</a> in the card’s `attachments` array. Its <span id="attachment-url">`url`</span> identifies the media and its <span id="attachment-mime-type">`mime_type`</span> gives the actual type. Publish MP4 as `video/mp4`, DASH as `application/dash+xml`, and HLS as `application/vnd.apple.mpegurl` or `application/x-mpegurl`.
- <span id="playback-external">`external`</span> — Open a provider’s watch page. Supply a nonblank <span id="playback-provider">`playback.provider`</span> and the card’s <span id="card-external-url">`external_url`</span>. For provider `youtube`, use `https://www.youtube.com/watch?v=<video-id>` and set `media_id` to `youtube:<video-id>` with the same 11-character ID.
- <span id="playback-web">`web`</span> — Open the card’s `external_url` in a browser.
- <span id="playback-unavailable">`unavailable`</span> — Display the card without playback. An optional nonblank, plain-text <span id="playback-reason">`playback.reason`</span> supplies the explanation. Otherwise the reader uses its default reason.

If a valid descriptor has no supported handler, a reader may offer the human-facing card `url`. The optional <span id="playback-start-seconds">`playback.start_seconds`</span> defaults to zero. Write offsets and durations as JSON integers between 0 and 2,147,483,647 inclusive, without a decimal point or exponent.

<h2 id="attribution-and-dates">5. Attribution and dates</h2>

<span id="creator-dates-and-provenance"></span>

<h2 id="optional-item-_retoob-fields">5.1. Creator and listed date</h2>

These optional members belong to the card’s `_retoob` object. The creator made the video. The publisher chooses its position in the feed. A reader can use the listed date for a separate date-sorted view.

- <span id="card-creator">`creator`</span>
  — Object with a nonblank `name` and optional HTTPS `url` for the media
  creator
- <span id="card-duration-seconds">`duration_seconds`</span> — Video duration
- <span id="card-media-published-at">`media_published_at`</span>
  — Publication time of the underlying video
- <span id="card-sort-at">`sort_at`</span>
  — Listed date for reader views that sort by date. If absent, use
  `date_published`. An explicit `null` means the listed date is unknown.
- <span id="card-date-basis">`date_basis`</span>
  — `publication`, `recommendation`, `import`, or `unknown`. Use `unknown`
  exactly when the listed date is unavailable. If omitted, use `publication` for a known
  listed date and `unknown` otherwise.

<h2 id="recommendation-fields">5.2. Recommendation fields</h2>

Each recommendation has an <span id="recommendation-id">`id`</span> unique within the card
and a <span id="recommendation-basis">`basis`</span>.
Use `mention` for a source post that links to the video and `explicit` for
a deliberate recommendation. Use `inferred` when the source provides indirect evidence of a recommendation, and `unknown` when the basis cannot be determined.
Keep separate occurrences when multiple posts link to one video.

The following recommendation fields are optional.

- <span id="recommendation-kind">`kind`</span>
  — `manual`, `feed`, `playlist`, `community`, or `catalogue`. Defaults to
  `manual` for explicit recommendations and `feed` otherwise.
- <span id="recommendation-attributed-to">`attributed_to`</span>
  — Display name
- <span id="recommendation-attribution-url">`attribution_url`</span>
  — Attribution link. Include `attributed_to` when supplying this link.
- <span id="recommendation-source-url">`source_url`</span> — Source link
- <span id="recommendation-discussion-url">`discussion_url`</span>
  — Discussion link
- <span id="recommendation-upstream-id">`upstream_id`</span>
  — Source's own occurrence ID
- <span id="recommendation-note">`note`</span>
  — Plain-text note associated with this occurrence
- <span id="recommendation-published-at">`published_at`</span>
  — Time of the recommendation, if recorded as such
- <span id="recommendation-created-at">`created_at`</span>
  — Time the occurrence record was created
- <span id="recommendation-source-date">`source_date`</span>
  — Upstream publication date object with `value` and `precision`
- <span id="recommendation-date-untrusted">`date_untrusted`</span>
  — Boolean marking uncertain date evidence. Defaults to false.
- <span id="recommendation-start-seconds">`start_seconds`</span>
  — Playback offset associated with this occurrence. Defaults to zero.

<h2 id="date-and-url-formats">5.3. Date formats</h2>

Use RFC 3339 timestamps with time zone, seconds, and up to nine fractional
digits. A `source_date` has precision `exact` (UTC timestamp ending in `Z`),
`day` (`YYYY-MM-DD`), `month` (`YYYY-MM`), or `year` (`YYYY`). Omit unknown
optional values except when using the explicit `sort_at: null` override.
For example, publish a month-only source date as `{"value":"2026-11","precision":"month"}`. Preserve partial precision. A date inferred for sorting does not establish
a source post's exact date. Keep source, recommendation, card, and video
dates distinct.

<h2 id="refresh-and-withdrawal">6. Refresh and withdrawal</h2>

A publisher serves `application/feed+json` where possible. Readers also accept `application/json` for static hosting. Use normal HTTP caching and expose an ETag where feasible. The effective URL is the final URL after redirects.

- **200, complete and valid.** Replace the whole snapshot in publisher order. Remove every omitted card. A valid empty array leaves an available feed with zero cards.
- **304, matching validator.** Keep the snapshot and update its validation time only when the validator belongs to a previously accepted snapshot at the same effective URL. An unsolicited 304 supplies no usable snapshot.
- **404, failed fetch, or invalid response.** A reader may keep its last validated snapshot for a bounded period. An unchecked, oversized, or incomplete response cannot replace it. With no accepted snapshot, there are no cached cards to show. Retoob TV limits stale use to 24 hours after validation.
- **410 at the established effective feed URL.** Clear the stored cards and keep the subscription marked unavailable.
- **410 at a different redirect target.** Keep the established feed’s withdrawal state unchanged.

Serialize refreshes for a subscription or discard superseded results. A response from a request started before withdrawal cannot restore the withdrawn cards.

On a static host such as GitHub Pages, a publisher can remove every card by serving a valid empty snapshot. Readers apply it on their next successful refresh. GitHub Pages does not offer a publisher-controlled 410.

<h2 id="security-and-privacy">7. Security and privacy</h2>

Fetch feeds, images, and media anonymously over public HTTPS. Keep credentials, cookies, and device tokens out of these requests, including when a destination shares the reader’s own origin. Check each destination and redirect, including its resolved addresses, and block private networks. Bound requests and decoded responses. The [document limits](#document-requirements) apply to feeds.

Use public HTTPS URLs without embedded credentials. Attribution, source, and discussion links may include fragments. Feed, card, image, creator, and playback URLs omit fragments. Render text as plain text. A displayed attribution is a publisher’s claim. The reader controls the handler used for playback. A feed cannot select an executable or an app package.

<h2 id="references">8. References</h2>

- [JSON Feed 1.1](https://www.jsonfeed.org/version/1.1/) defines the base document and its extension mechanism.
- [RFC 3339 §5.6](https://www.rfc-editor.org/rfc/rfc3339.html#section-5.6) defines the timestamp syntax narrowed in §5.3.
- [RFC 9110](https://www.rfc-editor.org/rfc/rfc9110.html) and [RFC 9111 §4.3](https://www.rfc-editor.org/rfc/rfc9111.html#section-4.3) define HTTP response semantics and cache validation.

<h2 id="profile-1-and-collection-migration">Appendix A. Profile 1 and collection migration</h2>

Profile B uses distinct feed URLs and a separate reader cache namespace from
[Profile 1](../../profile-1/). The Algoplay rollout retains the original Profile 1
URLs for readers and independent direct subscriptions.

In a [version 1 collection](https://algoplay.com/retoob-feeds/schemas/retoob-directory-v1.schema.html), a publisher may add
<span id="collection-replaces-url">`replaces_url`</span> to an entry with the new Profile B `url`. Use distinct new and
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

<h2 id="examples-and-validation">Appendix B. Examples and validation</h2>

- [Manual screening list](examples/manual.json) with an
  MP4, a YouTube video, and explicit curator notes in authored order.
- [Reddit-style list](examples/reddit-videos.json) with
  multiple mentions of one YouTube video and a native DASH clip.

From the public retoob-feeds repository root, validate the examples with the pinned schema and additional checks for duplicate keys and IDs, listed dates, YouTube identity, and file size. Checking the effective URL and withdrawal behavior requires an HTTP exchange.

```sh
python3 -m pip install -r scripts/requirements-protocol.txt
python3 scripts/profile_b.py --schema spec/profile-b/draft-1/examples/*.json
```
