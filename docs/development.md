# Development and deployment

[Repository guide](../README.md) / [Architecture](architecture.md) / [Sources](collection.md)

## Frontend

Use Node 24 and the lockfile in [web](../web). From the repository root run the following commands.

```sh
cd web
npm ci
npm run verify:deps
npm run lint
npm run typecheck
npm test
npm run build
npx playwright install chromium
npm run test:e2e
node e2e/tour.mjs
node e2e/gallery.mjs
npm run test:perf
```

Both lint and typecheck currently invoke TypeScript. Browser tests use the built site. The performance harness emulates mobile profiles on loopback, so its numbers are lab measurements. Use `CHROMIUM_PATH` to select an installed browser executable.

## Python content tools

From the repository root create a project environment with Python 3.12. On Windows PowerShell use `py -3.12 -m venv .venv` followed by `.\.venv\Scripts\Activate.ps1`. On macOS or Linux use `python3.12 -m venv .venv` followed by `source .venv/bin/activate`.

```sh
python -m pip install -r exhibition/requirements.txt
python -m pytest -q tests
python -m exhibition.verify
python -m exhibition.release_checks
```

Verification needs network access to source records. Release checks need a production build and a Git checkout. Keep each authored source, style, workflow and test file under 50 physical lines. Split by responsibility. Generated data and prose are separate from that rule.

### Run discovery locally

Use a clean working branch. These commands write artwork files, packs and search cursors. Inspect the diff and repeat verification before proposing changes.

```sh
python -m exhibition.scout
python -m exhibition --add 60
python -m exhibition.expand --each 15
```

## Production

The [gallery workflow](../.github/workflows/gallery.yml) is called by the [timer](../.github/workflows/daily.yml) until one scheduled discovery succeeds per UTC date. Choose **Run workflow** on main to start an extra run. Leave expansion enabled to discover works or disable it for validation only. Ordinary pushes validate existing content. A commit subject starting with `[discover]` also triggers collection.

1. The [composite action](../.github/actions/exhibition/action.yml) validates the content and runs browser tests. It commits changed content and cursors, then pushes main and verified atomically.
2. Cloudflare Pages watches `verified` with root `web`, command `npm run build` and output `dist`. The primary project is `beholderart`. Keep automatic production builds enabled and previews disabled.
3. The Actions variable `CLOUDFLARE_SITE` holds the HTTPS origin without a trailing slash. GitHub Pages publishes a redirect that preserves the query and fragment. Without the variable the workflow publishes the full gallery to GitHub Pages.
4. Check the Cloudflare deployment result separately from GitHub Actions. Load the [tour](https://beholderart.pages.dev/) and [collection](https://beholderart.pages.dev/?collection=all), answer a question and advance. Compare the live manifest with the verified branch.

### Troubleshooting

| Symptom | First check |
| --- | --- |
| No additions | Inspect discovery counts and source availability. Keep the rights and story rules intact. |
| Publication stopped | Find the failing verification or browser test in Actions. Correct the record or code and rerun. |
| Old version visible | Compare the verified commit to Cloudflare production and check the manifest version. |
| Capacity warning | Review [release checks](../exhibition/release_checks.py). The Cloudflare guard warns at 16,000 files and stops above 20,000 files or 25 MiB per asset. Plan capacity before the limit. |
| Analytics absent | Check the Pages project Metrics tab. Enable Web Analytics and redeploy. Avoid a second script in the app bundle. |
