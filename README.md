# BEHOLDER

**[Visit beholderart.pages.dev](https://beholderart.pages.dev/)** &nbsp; / &nbsp; [Explore the full collection](https://beholderart.pages.dev/?collection=all) &nbsp; / &nbsp; [Monthly release checks](https://github.com/tdgher0/BEHOLDER/actions/workflows/gallery.yml)

BEHOLDER is an interactive art exhibition. Each round pairs a painting with a question about the work, its maker or the people who first saw it. Look closely, choose one of four answers, then uncover the story and follow the evidence back to its source.

[![The guided tour showing Heart of the Andes alongside a question about how visitors explored the painting](docs/gallery.jpg)](https://beholderart.pages.dev/)

*Frederic Edwin Church, [Heart of the Andes](https://www.metmuseum.org/art/collection/search/10481), 1859. The Metropolitan Museum of Art, [CC0](https://creativecommons.org/publicdomain/zero/1.0/).*

## Inside the exhibition

- **Hidden Stories** opens with a guided sequence of 12 works. The first question asks what Church suggested visitors use to explore his enormous landscape.
- **The Collection** shuffles more than 1,200 works. Zoom into details, skip a work or return later on the same browser.
- **After each answer**, a green check or red cross shows the result above the explanation. Read more for a second passage or open the image credit and sources.

## How it works

The browser loads a static exhibition. A separate Python pipeline searches museum collections, prepares questions and checks the evidence behind each release. Visitors can play without an account or a connection to a museum API.

```mermaid
flowchart LR
  A[Museum APIs and archives] --> C[Python importer]
  B[Wikidata and Commons] --> C
  C --> D[Check rights, sources and duplicates]
  D --> E[Build packs and test the gallery]
  E --> F[Verified Git branch]
  F --> G[Cloudflare Pages]
  G --> H[React gallery]
  H --> I[Progress in IndexedDB]
```

| Layer | Technology | Responsibility |
| --- | --- | --- |
| Exhibition | React 19, TypeScript, CSS | Responsive gallery, zoom, answers and story panels |
| Browser data | JSON, WebP, Web Crypto, IndexedDB | Pack verification, image preloading and local progress |
| Content | Python 3.12, Requests, Pillow, ImageHash | Museum adapters, image preparation and duplicate detection |
| Quality | pytest, Node test runner, Playwright | Evidence rules, quiz behavior and browser layouts |
| Delivery | Node 24, Vite 6, GitHub Actions, Cloudflare Pages | Static build, monthly checks and production hosting |

## Run the gallery locally

Install Node.js 24 and Git. The gallery data is included in the checkout.

```sh
git clone https://github.com/tdgher0/BEHOLDER.git
cd BEHOLDER/web
npm ci
npm run dev
```

Open the local URL printed by Vite. Use `npm run build` followed by `npm run preview` to try the production build.

## Reproduce the mobile performance test

From `web/` after `npm ci`, run the production build and the [Chromium harness](web/e2e/performance.mjs).

```sh
npm run build
npx playwright install chromium
npm run test:perf
```

| Emulated profile | Bandwidth | Round-trip time | CPU slowdown |
| --- | ---: | ---: | ---: |
| Good mobile | 10 Mbps | 50 ms | 2× |
| Slow mobile | 1.6 Mbps | 150 ms | 4× |

The default is three trials per profile. Set `PERF_OUTPUT` to a writable file path to save the JSON. Compare runs on the same machine and Chromium version, with matching content version and challenge count. The harness serves built assets over loopback. Public network and physical device performance can differ.

## Deploy a verified gallery

Follow the [release guide](docs/development.md). Cloudflare Pages uses the `verified` branch, root `web`, build command `npm run build` and output directory `dist`. Keep source evidence outside the public build. After release, open a round, inspect a detail, reveal its story and check the museum citation. Confirm a reload restores progress.

## Navigate the repository

| Path | Start here to change |
| --- | --- |
| [web/src/app](web/src/app) and [components](web/src/components) | App composition and shared controls |
| [web/src/features/discovery](web/src/features/discovery) | Round state, navigation and artwork display |
| [web/src/domain](web/src/domain) | Scoring, selection, types and validation |
| [web/src/content](web/src/content) and [persistence](web/src/persistence) | Pack loading, the image queue and saved progress |
| [web/gallery/content](web/gallery/content) | Published manifest, content packs and images |
| [exhibition](exhibition) | Content discovery, editorial records and verification |
| [tests](tests), [web/test](web/test) and [web/e2e](web/e2e) | Python, frontend and browser tests |
| [.github](.github) | Scheduled importer and deployment workflow |

## Releases and provenance

The [monthly timer](https://github.com/tdgher0/BEHOLDER/actions/workflows/daily.yml) checks for a missing monthly release on the second at 12:37 UTC. The [Cloudflare timer](timer/worker.mjs) runs first at 04:45 UTC on the second. A run can add zero works. Only a passing release advances the `verified` branch that Cloudflare builds. The [GitHub Pages address](https://tdgher0.github.io/BEHOLDER/) forwards visitors to production.

Each work links to its source and image rights. The collection includes public-domain and CC0 material. Check the individual credit before reuse. To report a correction, [open an issue](https://github.com/tdgher0/BEHOLDER/issues/new) with the artwork title and source URL.

[System architecture](docs/architecture.md) &nbsp; / &nbsp; [Sources and selection](docs/collection.md) &nbsp; / &nbsp; [Development and deployment](docs/development.md)


## Maintaining the exhibition

- [Requirements and acceptance checks](docs/requirements.md)
- [Run reports, incident response, capacity and recovery](docs/operations.md)
- [Security](SECURITY.md) · [Privacy](PRIVACY.md) · [Contributing](CONTRIBUTING.md) · [Changes](CHANGELOG.md)

At 18,000 content files the next discovery starts a new collection from zero, restores the twelve guided paintings and imports fresh candidates. A failed rebuild leaves the previous release available. Git history retains previous editions.
