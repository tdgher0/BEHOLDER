# System architecture

[Gallery](https://beholderart.pages.dev/) / [Repository guide](../README.md) / [Development](development.md)

## What happens when someone visits?

1. The browser preloads [the manifest](../web/gallery/content/manifest.json) alongside the app. The header count is computed at build time so the JavaScript bundle does not carry a second copy of the index.
2. [Discovery](../web/src/features/discovery/model) reads progress from IndexedDB. The [game rules](../web/src/domain/game.ts) filter seen and removed IDs, then follow the tour order or shuffle the collection.
3. [packIndex.ts](../web/src/content/packIndex.ts) maps each ID to a pack and position once per manifest. The browser can start decoding an image while fetching its question.
4. [packs.ts](../web/src/content/packs.ts) checks the SHA-256 digest and validates records before display. A bounded memory cache holds six packs. [images.ts](../web/src/content/images.ts) compares the expected image path and hash with the pack and retries failed image loads.
5. The [round queue](../web/src/features/discovery/model/useRoundQueue.ts) prepares up to three rounds, reduced to one on supported data-saving or 2G connections. A refresh at exhaustion can pick up newly published works.
6. The visitor answers or skips. The browser stores progress locally, with an in-memory fallback when persistent storage is unavailable. A new device or hostname starts a separate history.

## From a museum record to a release

| Stage | Responsibility | Entry point |
| --- | --- | --- |
| Discover | Rotate museum and regional searches, tracking offsets across runs | [scout.py](../exhibition/scout.py) |
| Select | Rank Cleveland candidates and compose questions from source details | [__main__.py](../exhibition/__main__.py) |
| Expand | Process editorial archives, Rijksmuseum and Met candidates | [expand.py](../exhibition/expand.py) |
| Package | Copy WebP images, write JSON packs of up to 25 records and update the manifest | [publish.py](../exhibition/publish.py) |
| Validate | Recheck source agreement, attribution, rights and file integrity | [verify.py](../exhibition/verify.py) and [check.py](../exhibition/check.py) |
| Release | Run frontend tests and browser checks before advancing the verified branch | [Release action](../.github/actions/exhibition/action.yml) |

The importer may skip an unavailable discovery source. A failed verification blocks the release. Search results depend on what museums document and make available. [Collection methodology](collection.md) explains the distinction between holding location, artist origin and subject.

## Delivery and privacy

Cloudflare Pages builds the verified branch and serves static files. The gallery can continue to serve its last deployment during museum downtime. [Cache headers](../web/gallery/_headers) allow long-lived caching for content-addressed images and packs while the manifest must be revalidated.

Cloudflare Web Analytics is limited to traffic and performance. Quiz answers, scores and custom visitor IDs are excluded. Museum citations open only when a visitor chooses to follow them.
