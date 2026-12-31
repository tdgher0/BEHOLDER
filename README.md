# BEHOLDER

[Enter the gallery](https://tdgher0.github.io/BEHOLDER/)

BEHOLDER opens with **Hidden Stories**, a guided tour of 12 works. Choose an answer, then use **Read more** to discover a second detail. Select **All works** to browse freely. Tour and collection progress are kept separately on this device.

Explore hundreds of paintings and portraits, plus selected works on paper. A green check or red cross shows the result above the correct answer and its explanation. Tap the artwork to enlarge it, then tap a detail to zoom in or its caption for details and credits. Choose an answer to uncover the story behind the work. Progress stays in your browser.

## Run locally

Use Node 24. From `web/`, run `npm ci` and `npm run dev`. Build with `npm run build`.

## Daily releases

[GitHub Actions](https://github.com/tdgher0/BEHOLDER/actions/workflows/gallery.yml) runs daily at 04:17 UTC. The workflow collects up to 35 new works from the original feeds (25 Cleveland, five Rijksmuseum and five Met), checks the museum evidence and browser layout, saves verified packs and publishes the static gallery to GitHub Pages. A failed check leaves the previous release online. Use **Run workflow** for an extra release.

| Directory | Contents |
| --- | --- |
| [web/src](web/src) | React exhibition |
| [web/gallery](web/gallery) | Image files, checked packs and manifest |
| [exhibition](exhibition) | Museum adapters, questions and rights checks |
| [tests](tests) and [web/e2e](web/e2e) | Integrity and browser tests |

## Additional collections

Daily discovery searches public-domain Wikimedia Commons files by museum collection. It rotates through results for the National Palace Museum in Taipei, Victoria Memorial Hall in Kolkata, Museu Paulista in São Paulo, National Gallery of Victoria in Melbourne, the Uffizi, the Prado, the Art Institute of Chicago and the Louvre. See the Actions run summary for candidates. These are collection searches through Commons, not direct museum APIs.

The eight collections require reviewed attribution and original stories in `exhibition/collections.json`. Daily expansion automatically imports approved entries, checks the Commons rights flags and source links, and rejects near-duplicates before release. Image credits point to Commons and the story button links to supporting research. Discovery results alone never enter playable packs.

## Sources and rights

[Cleveland Museum of Art](https://www.clevelandart.org/open-access-api) and [The Met](https://www.metmuseum.org/hubs/open-access) supply open access records. [Rijksmuseum](https://data.rijksmuseum.nl/) images must carry the Public Domain Mark. The original exhibition also includes public-domain images from Wikimedia Commons. See the image source and rights links on each work. Images are resized and converted to WebP.

The importer looks for distinct passages with historical context. It ranks scenes across cultures, uses artwork-specific questions where available and builds new questions from details named in museum text. Duplicate prompts, still lifes and records with only technical notes are skipped. The Met requires editorial notes in `featured.json`, so a daily run can add zero works from that source.

Checks confirm agreement with provider metadata. Providers can revise records. Report corrections or rights concerns through [Issues](https://github.com/tdgher0/BEHOLDER/issues) with the artwork URL.

## Verify or extend

Use Python 3.12 from the project root.

```sh
python -m pip install -r exhibition/requirements.txt
python -m exhibition --add 25
python -m exhibition.expand --each 5
python -m exhibition.verify
python -m pytest tests/test_exhibition.py
```

Run `npm test`, `npm run build`, `npx playwright install chromium`, `npm run test:e2e` and `node e2e/gallery.mjs` inside web for browser coverage.
