# Running BEHOLDER

Check [Actions](https://github.com/tdgher0/BEHOLDER/actions) for the **schedule** event. The monthly timer checks on the second at 12:37 UTC after Cloudflare’s 04:45 UTC attempt. It records the date and run ID in exhibition/schedule.json only when the gallery passes. GitHub retries if the monthly receipt is missing. A tick after success skips discovery. The confirm job checks the receipt against the run ID and polls the live manifest, pack and image after publication. A confirmation failure needs investigation even if the Git release succeeded. Ordinary pushes and manual gallery runs cannot certify a timer. Check the receipt trigger and run ID. A native timer has event schedule. The Worker has event workflow_dispatch and a UTC tick that must match the Cloudflare scheduled invocation log. A dispatch alone cannot prove a timer fired. Times are requests and jobs can queue.

The gallery summary shows net changes from the checkout, credit institutions, artists, exact-year centuries, single Wikidata citizenship where available, storage and linked-search skips. Missing or ambiguous evidence stays unknown. Country identifiers can appear without labels. Counts of skips include repeat candidate encounters. Reports are visible in public Actions logs. Cloudflare Web Analytics is a separate owner dashboard for traffic and performance.

## Incident response

1. Production health requests the home page, compares the live manifest with main, checks a recent pack and image by SHA-256 and flags missing scheduled proof after the third UTC day of the month. It samples four source pages every two hours. Redirects and blocked requests are inconclusive. Investigate 404 and 410 responses before republishing.
2. Check GitHub Actions notification preferences for failures. The health probes share GitHub's scheduler. If GitHub is down or schedules are disabled, they cannot alert. Inspect the Actions history directly after outages.
3. Check failed source requests, verification logs, workflow permissions and the Cloudflare deployment of verified. Retry **BEHOLDER gallery** on main with expansion off for validation, on for missed discovery. Do not override a rights failure.
4. Compare the deployed manifest and image with the release. Open both gallery modes, answer, inspect citations and reload. Confirm the GitHub Pages redirect.

## Capacity and recovery

The trigger counts content files including packs before discovery. At 18,000 the importer empties the active index in a staging directory, keeps removals, restores the tour and resets linked search cursors. New progress keys start at zero. Past browser data can remain on visitors' devices. Builds exceeding 20,000 total files or 25 MiB per asset fail. Review capacity at the 16,000-file warning.

The atomic publication tags the previous checkout as archive-RUN_ID when it removes media. This is a Git recovery point in the same repository. History and old deployments still consume storage. Monitor repository size, build time and plan limits independently.

To recover, branch from main and restore web/gallery/content and exhibition/cursors.json from a known good revision using git restore --source=REVISION -- web/gallery/content exhibition/cursors.json. Carry forward current removals and recheck rights. Run the checks in development.md and review the diff before merging. Rehearse on an isolated checkout. Never force-push verified.


## Cloudflare timer

The scheduled-only Worker in timer/worker.mjs checks the public receipt at 04:45 UTC on the second of each month. It uses a short-lived BEHOLDER-only Actions write token minted with the private GitHub App using the encrypted APP_CREDENTIAL binding to request the monthly workflow when needed. It has no HTTP route. Both schedulers share the same concurrency group and UTC receipt. The backup still depends on GitHub accepting workflow dispatches.

Deploy from timer with Wrangler and the checked-in configuration. Keep the App key only in Worker secrets. Rotate if compromised. Installation tokens are issued on demand. Check the invocation logs for dispatch status, match the UTC tick in exhibition/schedule.json and open the linked run by ID. The confirm job compares the published manifest and hashes against verified. Never paste credentials in logs or tickets.

## Source drift

A renamed comparison painting can update only the quoted title after regeneration and full verification against the same references, story, quiz, licence and file revision. Failed linked records, mismatched Cleveland evidence and failed international rights checks are excluded from the release. Review exhibition/quarantine.json and the previous Git revision before restoring any work. Transport errors, damaged packs, tour changes and more than five exclusions halt publication. The workflow archives the previous commit on media deletion.
