# Collection sources and selection

The monthly job searches Wikidata by collection for the National Palace Museum in Taipei, Victoria Memorial Hall in Kolkata, Museu Paulista in São Paulo, National Gallery of Victoria in Melbourne, the Uffizi, the Prado, the Art Institute of Chicago and the Louvre painting department. Linked searches also cover the Met, Rijksmuseum and National Gallery of Art in Washington. Each day the job rotates through up to 12 pages of 24 records per museum, accepting at most 25 per collection and 115 across linked searches. Eligibility, rights and uniqueness determine actual totals. The eight introductory records remain in `exhibition/collections.json`.

The importer uses linked claims about artists, sitters, patrons and exhibitions to write questions and short stories. Each passage has a source link. Commons must identify the matching JPEG as public domain. The job checks the original file revision, regenerates the text and answers from source data, and tests the gallery before release. These checks establish agreement with the cited records. They cannot rule out mistakes in those records. An empty batch adds nothing. An unavailable discovery feed can be skipped, but verification failures stop deployment.

## Sources and rights

[Cleveland Museum of Art](https://www.clevelandart.org/open-access-api) and [The Met](https://www.metmuseum.org/hubs/open-access) supply open access records. [Rijksmuseum](https://data.rijksmuseum.nl/) images must carry the Public Domain Mark. The original exhibition also includes public-domain images from Wikimedia Commons. See the image source and rights links on each work. Images are resized and converted to WebP.

The importer looks for distinct passages with historical context. It ranks scenes across cultures, uses artwork-specific questions where available and builds new questions from details named in museum text. Duplicate prompts, still lifes and records with only technical notes are skipped. The Met requires editorial notes in `featured.json`, so a monthly run can add zero works from that source.

Checks confirm agreement with provider metadata. Providers can revise records. Report corrections or rights concerns through [Issues](https://github.com/tdgher0/BEHOLDER/issues) with the artwork URL.

## Regional discovery

The monthly queue includes [26 additional collections](../exhibition/regions.py) across India, Africa, East and Southeast Asia, and South America. It alternates regions and rotates the starting museum in each region every day. Collection location does not determine the origin of a painting. The same evidence, image rights and duplicate checks apply everywhere.

## Indian art worldwide

A dedicated monthly search prioritizes paintings with India recorded as the country of origin or place of creation, plus artists with Indian citizenship and a birthplace linked to India. Holding museums can be abroad. Cleveland records use museum culture metadata, including paintings with a series credit after the work name. The catalogue title stays in the pack and image credit. All entries still require two sourced passages and the existing image, rights and duplicate checks.

## Worldwide regional discovery

Africa, Asia and South America each have a separate monthly search and cursor. India retains its dedicated search. These searches run in rotation ahead of the museum queue. Each scans up to 288 records and accepts at most 25 within the shared monthly limit. A work must have a matching origin or creation country, or an artist whose citizenship and birthplace country agree. Museum location alone does not qualify. See [country coverage](../exhibition/countries.json) for the explicit geography used. Historical territories without matching modern evidence may be missed. The Cleveland feed also prioritizes matching cultural metadata.

## African collections and subjects

Alongside the country search, the monthly job searches creation cities and historical territories, and artists with both African birthplace and work or historical citizenship records. A separate subject search covers depicted African places and portraits of people born there. Subject matches do not establish the artist's nationality or the painting's origin. See [the geographic index](../exhibition/african_places.json) and [additional museum sources](../exhibition/africa.py). These collections are searched through Wikidata and Commons. All additions pass the same story, attribution, public-domain and duplication checks before release.

## African artists

The monthly worldwide search prioritizes creators whose citizenship and birthplace
country agree. A sitter or landscape alone cannot qualify a creator. This conservative
rule can miss artists with incomplete records or cross-border histories.

The supplementary artist_archive.json contains editorial questions and stories
from museum, foundation and auction records. Imports recheck the artist name,
dates and geography, Commons public-domain metadata and exact file hash.
Newly discovered works still pass the regular evidence, rights and duplicate checks.
