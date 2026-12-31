# BEHOLDER

[Enter the gallery](https://beholder-e1j.pages.dev/)

BEHOLDER opens with **Hidden Stories**, a guided tour of 12 works. Choose an answer, then use **Read more** to discover a second detail. Select **All works** to browse freely. Tour and collection progress are kept separately on this device.

Explore hundreds of paintings and portraits, plus selected works on paper. A green check or red cross shows the result above the correct answer and its explanation. Tap the artwork to enlarge it, then tap a detail to zoom in or its caption for details and credits. Choose an answer to uncover the story behind the work. Progress stays in your browser.

## Run locally

Use Node 24. From `web/`, run `npm ci` and `npm run dev`. Build with `npm run build`.

## Daily releases

[GitHub Actions](https://github.com/tdgher0/BEHOLDER/actions/workflows/gallery.yml) runs daily at 04:17 UTC. The workflow collects up to 60 from Cleveland and up to 15 per other original feed, checks the museum evidence and browser layout, saves verified packs and publishes the static gallery to GitHub Pages. A failed check leaves the previous release online. Use **Run workflow** for an extra release.

| Directory | Contents |
| --- | --- |
| [web/src](web/src) | React exhibition |
| [web/gallery](web/gallery) | Image files, checked packs and manifest |
| [exhibition](exhibition) | Museum adapters, questions and rights checks |
| [tests](tests) and [web/e2e](web/e2e) | Integrity and browser tests |

## Additional collections

The daily job searches Wikidata by collection for the National Palace Museum in Taipei, Victoria Memorial Hall in Kolkata, Museu Paulista in São Paulo, National Gallery of Victoria in Melbourne, the Uffizi, the Prado, the Art Institute of Chicago and the Louvre painting department. Linked searches also cover the Met, Rijksmuseum and National Gallery of Art in Washington. Each day the job rotates through up to 12 pages of 24 records per museum, accepting at most 25 per collection and 115 across linked searches. Eligibility, rights and uniqueness determine actual totals. The eight introductory records remain in `exhibition/collections.json`.

The importer uses linked claims about artists, sitters, patrons and exhibitions to write questions and short stories. Each passage has a source link. Commons must identify the matching JPEG as public domain. The job checks the original file revision, regenerates the text and answers from source data, and tests the gallery before release. These checks establish agreement with the cited records. They cannot rule out mistakes in those records. An empty batch adds nothing. An unavailable discovery feed can be skipped, but verification failures stop deployment.

## Sources and rights

[Cleveland Museum of Art](https://www.clevelandart.org/open-access-api) and [The Met](https://www.metmuseum.org/hubs/open-access) supply open access records. [Rijksmuseum](https://data.rijksmuseum.nl/) images must carry the Public Domain Mark. The original exhibition also includes public-domain images from Wikimedia Commons. See the image source and rights links on each work. Images are resized and converted to WebP.

The importer looks for distinct passages with historical context. It ranks scenes across cultures, uses artwork-specific questions where available and builds new questions from details named in museum text. Duplicate prompts, still lifes and records with only technical notes are skipped. The Met requires editorial notes in `featured.json`, so a daily run can add zero works from that source.

Checks confirm agreement with provider metadata. Providers can revise records. Report corrections or rights concerns through [Issues](https://github.com/tdgher0/BEHOLDER/issues) with the artwork URL.

## Verify or extend

Use Python 3.12 from the project root.

```sh
python -m pip install -r exhibition/requirements.txt
python -m exhibition.scout
python -m exhibition --add 60
python -m exhibition.expand --each 15
python -m exhibition.verify
python -m pytest tests/test_exhibition.py tests/test_collections.py tests/test_linked.py
```

Run `npm test`, `npm run build`, `npx playwright install chromium`, `npm run test:e2e` and `node e2e/gallery.mjs` inside web for browser coverage.

Transient museum API failures get up to three attempts with backoff. A linked collection still unavailable after a timeout gets one more pass at the same offset after the other museums. Failed searches retain their position. Published records must still pass verification.

## Regional discovery

The daily queue starts with [26 additional collections](exhibition/regions.py) across India, Africa, East and Southeast Asia, and South America. It alternates regions and rotates the starting museum in each region every day. Collection location does not determine the origin of a painting. The same evidence, image rights and duplicate checks apply everywhere.

## Indian art worldwide

A dedicated daily search prioritizes paintings with India recorded as the country of origin or place of creation, plus artists with Indian citizenship and a birthplace linked to India. Holding museums can be abroad. Cleveland records use museum culture metadata, including paintings with a series credit after the work name. The catalogue title stays in the pack and image credit. All entries still require two sourced passages and the existing image, rights and duplicate checks.

## Worldwide regional discovery

Africa, Asia and South America each have a separate daily search and cursor. India retains its dedicated search. These searches run in rotation ahead of the museum queue. Each scans up to 288 records and accepts at most 25 within the shared daily limit. A work must have a matching origin or creation country, or an artist whose citizenship and birthplace country agree. Museum location alone does not qualify. See [country coverage](exhibition/countries.json) for the explicit geography used. Historical territories without matching modern evidence may be missed. The Cleveland feed also prioritizes matching cultural metadata.

## African collections and subjects

Alongside the country search, the daily job searches creation cities and historical territories, and artists with both African birthplace and work or historical citizenship records. A separate subject search covers depicted African places and portraits of people born there. Subject matches do not establish the artist's nationality or the painting's origin. See [the geographic index](exhibition/african_places.json) and [additional museum sources](exhibition/africa.py). These collections are searched through Wikidata and Commons. All additions pass the same story, attribution, public-domain and duplication checks before release.

## African artists

The daily worldwide search prioritizes creators whose citizenship and birthplace
country agree. A sitter or landscape alone cannot qualify a creator. This conservative
rule can miss artists with incomplete records or cross-border histories.

The supplementary artist_archive.json contains editorial questions and stories
from museum, foundation and auction records. Imports recheck the artist name,
dates and geography, Commons public-domain metadata and exact file hash.
Newly discovered works still pass the regular evidence, rights and duplicate checks.

## Release checks

Run `python -m exhibition.release_checks` from the public checkout after building web/dist. CI enforces 49 lines per source module, warns at 700 MB and stops before publishing at 950 MB while GitHub Pages hosts the gallery. The previous Pages release stays available if verification fails.

## Cloudflare Pages Free

GitHub Actions advances the verified branch only after release checks pass.
Cloudflare Pages uses production branch `verified`,
preview branches disabled, root `web`, build `npm run build`, output `dist`
and Node 24. Keep automatic production builds enabled. Images are copied unchanged.
Verify the Cloudflare URL, artwork count and quiz before setting the GitHub Actions
repository variable `CLOUDFLARE_SITE` to the HTTPS pages.dev origin without a trailing slash.
The release workflow publishes a small redirect on GitHub Pages preserving query and hash.
Leave that variable unset for standalone GitHub hosting. Browser progress is origin-specific.
CI warns at 16,000 files and blocks releases over 20,000 files or 25 MiB per file.

## Traffic and performance

Cloudflare Pages injects Web Analytics in production. Check Workers & Pages
> beholder > Metrics > Web Analytics. Keep the loader out of the app bundle
to avoid duplicate visits. No custom visitor IDs, quiz answers or progress
are submitted. Local builds and browser tests remain independent of analytics.
