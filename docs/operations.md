# Running BEHOLDER

Check [Actions](https://github.com/tdgher0/BEHOLDER/actions) for the **schedule** event. The daily timer checks at minutes 07, 22, 37 and 52 of each UTC hour. It records the date and run ID in exhibition/schedule.json only when the gallery passes. The next tick retries missing releases. A tick after success skips discovery. The confirm job checks the receipt against the run ID and polls the live manifest, pack and image after publication. A confirmation failure needs investigation even if the Git release succeeded. Ordinary pushes and manual runs cannot certify a timer. Times are requests and jobs can queue.

The gallery summary shows net changes from the checkout, credit institutions, artists, exact-year centuries, single Wikidata citizenship where available, storage and linked-search skips. Missing or ambiguous evidence stays unknown. Country identifiers can appear without labels. Counts of skips include repeat candidate encounters. Reports are visible in public Actions logs. Cloudflare Web Analytics is a separate owner dashboard for traffic and performance.

## Incident response

1. Production health requests the home page, compares the live manifest with main, checks a recent pack and image by SHA-256 and flags missing scheduled proof across two UTC dates. It samples four source pages every two hours. Redirects and blocked requests are inconclusive. Investigate 404 and 410 responses before republishing.
2. Check GitHub Actions notification preferences for failures. The probes share GitHub's scheduler. If GitHub is down or schedules are disabled, they cannot alert. Inspect the Actions history directly after outages.
3. Check failed source requests, verification logs, workflow permissions and the Cloudflare deployment of verified. Retry **BEHOLDER gallery** on main with expansion off for validation, on for missed discovery. Do not override a rights failure.
4. Compare the deployed manifest and image with the release. Open both gallery modes, answer, inspect citations and reload. Confirm the GitHub Pages redirect.

## Capacity and recovery

The trigger counts content files including packs before discovery. At 18,000 the importer empties the active index in a staging directory, keeps removals, restores the tour and resets linked search cursors. New progress keys start at zero. Past browser data can remain on visitors' devices. Builds exceeding 20,000 total files or 25 MiB per asset fail. Review capacity at the 16,000-file warning.

The atomic publication tags the previous checkout as archive-RUN_ID when it removes media. This is a Git recovery point in the same repository. History and old deployments still consume storage. Monitor repository size, build time and plan limits independently.

To recover, branch from main and restore web/gallery/content and exhibition/cursors.json from a known good revision using git restore --source=REVISION -- web/gallery/content exhibition/cursors.json. Carry forward current removals and recheck rights. Run the checks in development.md and review the diff before merging. Rehearse on an isolated checkout. Never force-push verified.
