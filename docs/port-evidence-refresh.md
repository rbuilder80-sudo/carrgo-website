# Port-evidence auto-refresh

The port congestion tracker (`src/pages/resources/PortCongestion.tsx`) reads
the static file `public/data/port-evidence/latest.json`. That file is
refreshed automatically, once a week on Mondays, from VesselAPI.
Weekly fits the VesselAPI free quota: each refresh uses 34 calls
(17 ports x 2), so weekly is about 147 calls a month against the
150-call free allowance. Daily would need about 1,054 calls a month.

## What runs when

- **Workflow:** `.github/workflows/port-evidence-refresh.yml`
- **Schedule:** 06:00 UTC, every Monday, plus manual runs via
  Actions → "Refresh port evidence" → Run workflow.
- **Quota guard:** if `latest.json` was checked under 5 days ago, the
  generator makes **zero** VesselAPI calls and exits successfully
  without writing anything. The manual Fri 18 Dec 2026 refresh
  therefore replaces Mon 21 Dec 2026 (that scheduled run is a
  quota-free no-op), and the next real refresh is Mon 28 Dec 2026.
  Without this, 18 + 21 + 28 Dec + 4 + 11 Jan would be 5 x 34 = 170
  calls, over the 150 free quota. `--force` bypasses the guard for
  manual use only; the workflow never passes it.
  - 06:00 UTC is 06:00 London time in winter (GMT). During BST
    (summer) it runs at 07:00 London time.
- **Generator:** `scripts/refresh-port-evidence.mjs` (Node, no extra
  dependencies). It calls the same VesselAPI endpoints the Netlify function
  uses — `/v1/portevents/port/{unlocode}` and `/v1/port/{unlocode}/inbound`
  — for the same 17 UK & Ireland ports, over the 24 hours to the run time.

## What it writes

- `public/data/port-evidence/latest.json` and `latest.csv`
- A dated copy for the day: `YYYY-MM-DD.json` and `YYYY-MM-DD.csv`
  (the tracker page links to the dated JSON from its methodology section)

The workflow commits **data files only** and pushes to `main`. That push
triggers the normal site deploy, so the refreshed evidence goes live with
the next build. No site code or page changes are made by this pipeline.

## The API key

The key comes from the repo secret **`VESSELAPI_KEY`**
(Settings → Secrets and variables → Actions → New repository secret).
It is read from the environment only — it is never written into code,
files, logs or a commit. Without the secret, the generator exits without
writing anything and the workflow run fails visibly; no empty or stale
file is ever published in its place.

## Honesty rules (what the evidence does and does not claim)

The tracker page deliberately withholds metrics. This generator follows
the same rules:

- VesselAPI inbound-vessel and port-event counts are **vessel-movement
  observations only**. They are not measurements of queues, waiting time
  or berth utilisation. No health score, congestion score, wait time,
  ranking or forecast is derived from them.
- `measurementObservedAt` stays `null` and `metricsForAllPorts` stays
  all-null, exactly as the page expects for unverified measurements.
- Operator notices from earlier dated files are **not** carried forward:
  each run records only observations from that run. Historical dated
  files stay in the repo as the record of earlier reviews.
- A port whose VesselAPI calls fail is listed with `sources: []` and a
  review saying no observation was available — nothing is invented.
- If every port fails, the generator writes nothing and exits non-zero.

## Testing without a key

```sh
# Schema check against the live file
node scripts/validate-port-evidence.mjs public/data/port-evidence/latest.json

# Dry run with deterministic stub counts (writes nothing)
node scripts/refresh-port-evidence.mjs --mock --dry-run --force

# Full mock run into a throwaway directory, then validate it
node scripts/refresh-port-evidence.mjs --mock --force --out /tmp/port-evidence-test
node scripts/validate-port-evidence.mjs /tmp/port-evidence-test/latest.json
```

The validator (`scripts/validate-port-evidence.mjs`) checks the exact
invariants the page enforces — `coverage` equals `ports.length`, all 17
known port slugs present, every referenced source id exists, dates parse,
and no verified metric is smuggled in. The workflow runs it after every
generation, before anything is committed.
