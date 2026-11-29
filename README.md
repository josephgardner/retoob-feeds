# Retoob TV

**Your video feeds. Your TV.**

Retoob is a video-feed viewer for **Android TV and Google TV**. Browse community-curated videos from across the web, follow the feeds you care about, and watch them from a remote-friendly interface. Your subscriptions are based on public, portable feeds rather than a single centralized video list.

**[Download Retoob TV 0.7.2 preview 1 (APK)](https://github.com/josephgardner/retoob-feeds/releases/download/tv-v0.7.2-preview.1/retoob-tv-0.7.2-preview.1.apk)** · [Release notes and checksums](https://github.com/josephgardner/retoob-feeds/releases/tag/tv-v0.7.2-preview.1) · [Browse public feeds](https://algoplay.com/retoob-feeds/)

> **Preview:** Retoob is currently distributed here as an Android TV APK for sideloading. This repository contains the public feeds, publishing tools, documentation, and TV releases; the Android app's source is maintained separately.

**Pick your path:**

- **Watch on your TV:** [install the app](#install-on-android-tv--google-tv), then [get started](#get-started).
- **Publish feeds or build a reader:** read the [feed specification](https://algoplay.com/retoob-feeds/spec/), then the [developer reference](#developer-reference). You don't need the app to use the format.

## Screenshots

Two real 1920×1080 captures from an Android TV emulator:

| Home — browse video shelves | Feeds — explore individual lists |
| --- | --- |
| ![Retoob Home screen](assets/screenshots/home.png) | ![Retoob Feeds screen](assets/screenshots/feeds.png) |

## Install on Android TV / Google TV

1. [Download the preview APK](https://github.com/josephgardner/retoob-feeds/releases/download/tv-v0.7.2-preview.1/retoob-tv-0.7.2-preview.1.apk).
2. Transfer the APK to your TV and open it with a file manager that can install APKs. If prompted, allow installation from that app in your TV's **Install unknown apps** settings. The exact menu names vary by device.
3. Install and launch **Retoob**.

**With ADB:** If your TV or emulator is connected and listed by `adb devices`, install from the folder containing the APK:

```sh
adb install -r retoob-tv-0.7.2-preview.1.apk
```

The release page also offers `SHA256SUMS` to verify the downloaded file.

If Retoob is already installed, open **Settings → Check for updates**.

## Get started

1. **Home:** Browse video shelves from your feeds. Choose **View all** to explore more.
2. **Feeds:** Open a particular feed and browse its video grid.
3. **Add feed:** Subscribe to a public feed URL or a directory of feeds. For example:
   - **Feed directory:** `https://algoplay.com/retoob-feeds/feeds.json`
   - **Single feed:** `https://algoplay.com/retoob-feeds/tech-night/feed.json`
4. **Settings:** Manage subscriptions, hide or restore feeds, and check for updates.

The Algoplay collection is included on new installations, so you can start browsing without setting up a publisher. Use your TV remote to navigate and select a video. Playback depends on the source and supported playback handlers on your device.

## How Retoob works

```text
Communities / curators / source APIs
                  |
        Publishers and connectors
                  |
        Public JSON video feeds
             or directories
                  |
              Retoob TV
```

Retoob consumes standardized JSON feeds hosted over HTTP. You can hand-curate a list, generate one from an existing community, or publish a collection of feeds. A Retoob account, central backend, or database is **not** required to publish a feed.

Want to look around? [Explore the public directory](https://algoplay.com/retoob-feeds/), including [Hacker News videos](https://algoplay.com/retoob-feeds/hn-new-videos/feed.json) and [HackerTube catalogue videos](https://algoplay.com/retoob-feeds/hackertube-software/feed.json).

## Developer reference

Retoob feeds use JSON Feed 1.1 with Retoob extensions. A collection can list feeds for readers to follow. Anyone can publish or read feeds without the app or a Retoob account.

- [Current feed specification](https://algoplay.com/retoob-feeds/spec/) points to the draft used by the default catalogue.
- [Profile B, draft 1](https://algoplay.com/retoob-feeds/spec/profile-b/draft-1/) ([source and examples](spec/profile-b/draft-1/)) has a [schema](docs/schemas/retoob-feed-b-draft-1.schema.json) and a [conformance checker](scripts/profile_b.py).
- [Profile 1](https://algoplay.com/retoob-feeds/spec/profile-1/) ([source](spec/profile-1/README.md)) documents the original format. See its [schema](docs/schemas/retoob-feed-v1.schema.json) and [conformance checker](scripts/check-protocol.py).
- [Collection schema](docs/schemas/retoob-directory-v1.schema.json) ([reference](https://algoplay.com/retoob-feeds/schemas/retoob-directory-v1.schema.html))
- [Manual/static publisher example](examples/static-publisher/)
- [Hacker News connector example](examples/hn-publisher/)
- [Publishing and connector guide](PUBLISHING.md): how the feeds in this repository are built, credited and deployed

**Repository layout:** `docs/` is the published site root, served at [algoplay.com/retoob-feeds](https://algoplay.com/retoob-feeds/), not documentation. It holds the feeds, collections, HTML viewer and canonical schemas. The publishing pipeline rewrites the feeds and the viewer files (`index.html`, `viewer.js`, `viewer.css`) on every refresh, so direct edits to them in `docs/` are overwritten. `spec/` holds the specification source, `examples/` the publishers, and `scripts/` the validation and site build tools. The site's specification and schema reference pages are generated during deployment. The Android app's source is maintained separately.
