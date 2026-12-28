#!/usr/bin/env node
/**
 * Refresh the Carrgo port-congestion evidence files from VesselAPI.
 *
 * Writes public/data/port-evidence/latest.json (+ latest.csv) and a dated
 * copy (YYYY-MM-DD.json / .csv) in the EXACT schema that
 * src/pages/resources/PortCongestion.tsx expects:
 *   checkedOn, checkedAt, measurementObservedAt, coverage (= ports.length),
 *   methodology, ports[] (port, slug, sources[], review, observedAt,
 *   confidence, missingEvidence), sources[] (id, url, publisher,
 *   publishedOn, publishedAt, checkedAt, kind, confidence, claim,
 *   validThrough).
 *
 * HONESTY RULES (do not weaken them):
 * - VesselAPI inbound-vessel and port-event counts are vessel-movement
 *   observations only. They are NOT measurements of queues, waiting time
 *   or berth utilisation, and no health score, congestion score, wait
 *   time, ranking or forecast is derived from them. measurementObservedAt
 *   stays null and metricsForAllPorts stays all-null.
 * - Operator notices from earlier dated files are NOT carried forward:
 *   only observations from this run are recorded. Historical dated files
 *   remain in the repo as the record of earlier reviews.
 * - A port whose VesselAPI calls fail is listed with sources: [] and a
 *   review saying no observation was available — never invented.
 * - If the key is missing, or every port fails, exit non-zero and write
 *   nothing, so a scheduled run can never publish an empty file.
 *
 * Usage:
 *   VESSELAPI_KEY=... node scripts/refresh-port-evidence.mjs [--dry-run] [--mock] [--out <dir>]
 *   --mock     use deterministic stub counts instead of the network (for
 *              testing the output schema without a key or API access)
 *   --dry-run  print a summary and write no files
 *   --force    bypass the quota guard (manual use only; the workflow
 *              never passes this)
 *   --out      output directory (default public/data/port-evidence)
 *
 * QUOTA: free quota is 150 calls/month. A full 17-port refresh costs
 * 34 calls, so full refresh daily (~1020/month) is impossible free.
 * --daily-rotating (the scheduled mode, owner 28 Dec 2026) refreshes
 * 2 ports/day = 4 calls/day (~124/month, inside free quota), rotating
 * through all 17 ports every 9 days and merging into latest.json.
 * Carried ports keep their original observedAt/source dates verbatim —
 * checkedOn is the daily check date, per-port dates stay honest.
 * QUOTA GUARD: full mode no-ops if latest.json is under 5 days old;
 * daily mode no-ops if already checked today (retry-safe, zero calls).
 *
 * The API key comes from the environment only (repo secret VESSELAPI_KEY
 * in GitHub Actions). It is never written to any file or log.
 */
import { mkdir, readFile, writeFile } from 'node:fs/promises';
import { existsSync } from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';

const VESSEL_API_BASE_URL = 'https://api.vesselapi.com';
const FETCH_TIMEOUT_MS = 30000;

const PORTS = [
  { slug: 'felixstowe', name: 'Felixstowe', unlocode: 'GBFXT' },
  { slug: 'southampton', name: 'Southampton', unlocode: 'GBSOU' },
  { slug: 'london-gateway', name: 'London Gateway', unlocode: 'GBLGP' },
  { slug: 'liverpool', name: 'Liverpool', unlocode: 'GBLIV' },
  { slug: 'bristol', name: 'Bristol', unlocode: 'GBBRS' },
  { slug: 'tilbury', name: 'Tilbury', unlocode: 'GBTIL' },
  { slug: 'immingham', name: 'Immingham', unlocode: 'GBIMM' },
  { slug: 'grangemouth', name: 'Grangemouth', unlocode: 'GBGRG' },
  { slug: 'holyhead', name: 'Holyhead', unlocode: 'GBHLY' },
  { slug: 'belfast', name: 'Belfast', unlocode: 'GBBEL' },
  { slug: 'larne', name: 'Larne', unlocode: 'GBLAR' },
  { slug: 'londonderry', name: 'Londonderry', unlocode: 'GBLDY' },
  { slug: 'dublin', name: 'Dublin', unlocode: 'IEDUB' },
  { slug: 'cork', name: 'Cork', unlocode: 'IEORK' },
  { slug: 'rosslare-europort', name: 'Rosslare Europort', unlocode: 'IEROS' },
  { slug: 'shannon-foynes', name: 'Shannon Foynes', unlocode: 'IEFOV' },
  { slug: 'waterford', name: 'Waterford', unlocode: 'IEWAT' },
];

const METHODOLOGY =
  'VesselAPI vessel-movement observation, not an AIS feed and not a measurement of port-wide congestion. ' +
  'Counts are inbound vessels and port events recorded in the 24 hours to the check time. ' +
  'A count supports only its stated port and period. Missing measurements remain null; ' +
  'no score, ranking, forecast or historical change is calculated. ' +
  'Health scores run high-is-good; congestion scores run high-is-bad. Neither is currently verified.';

const MISSING_EVIDENCE =
  'Timestamped port-wide queue, waiting-time and berth-utilisation measurements suitable for comparison.';

const REUSE =
  'Original factual summaries with links; source documents are not republished or relicensed. Source owners retain their rights.';

/** London calendar date (YYYY-MM-DD) for a given instant. */
function londonDate(date) {
  const parts = new Intl.DateTimeFormat('en-GB', {
    timeZone: 'Europe/London',
    year: 'numeric',
    month: '2-digit',
    day: '2-digit',
  }).formatToParts(date);
  const get = (type) => parts.find((p) => p.type === type).value;
  return `${get('year')}-${get('month')}-${get('day')}`;
}

function plural(n, word) {
  return `${n} ${word}${n === 1 ? '' : 's'}`;
}

function buildUrl(apiPath, params = {}) {
  const url = new URL(apiPath, VESSEL_API_BASE_URL);
  for (const [key, value] of Object.entries(params)) {
    if (value !== undefined && value !== null && value !== '') url.searchParams.set(key, String(value));
  }
  return url;
}

function getArray(body, preferredKeys) {
  for (const key of preferredKeys) {
    if (Array.isArray(body?.[key])) return body[key];
  }
  return [];
}

async function vesselFetch(apiPath, params, apiKey) {
  const response = await fetch(buildUrl(apiPath, params), {
    headers: { accept: 'application/json', authorization: `Bearer ${apiKey}` },
    signal: AbortSignal.timeout(FETCH_TIMEOUT_MS),
  });
  const text = await response.text();
  let body = null;
  if (text) {
    try {
      body = JSON.parse(text);
    } catch {
      body = { raw: text };
    }
  }
  if (!response.ok) {
    const error = new Error(body?.error?.message || `VesselAPI returned ${response.status}`);
    error.status = response.status;
    throw error;
  }
  return body;
}

async function observePort(port, apiKey, from, to) {
  const [eventsResult, inboundResult] = await Promise.allSettled([
    vesselFetch(`/v1/portevents/port/${port.unlocode}`, {
      'time.from': from,
      'time.to': to,
      'pagination.limit': 50,
    }, apiKey),
    vesselFetch(`/v1/port/${port.unlocode}/inbound`, { 'pagination.limit': 50 }, apiKey),
  ]);
  if (eventsResult.status === 'rejected' && inboundResult.status === 'rejected') {
    return { ...port, ok: false, inbound: null, events: null, error: eventsResult.reason?.message || 'VesselAPI request failed' };
  }
  const events = eventsResult.status === 'fulfilled'
    ? getArray(eventsResult.value, ['events', 'portEvents', 'data', 'vessels'])
    : [];
  const inbound = inboundResult.status === 'fulfilled'
    ? getArray(inboundResult.value, ['vesselETAs', 'vessels', 'inbound', 'data'])
    : [];
  return { ...port, ok: true, inbound: inbound.length, events: events.length, error: null };
}

/** Deterministic stub counts for --mock (no network, no key). */
function mockObservePort(port) {
  let hash = 0;
  for (const ch of port.slug) hash = (hash * 31 + ch.charCodeAt(0)) >>> 0;
  return { ...port, ok: true, inbound: hash % 13, events: (hash >>> 4) % 7, error: null };
}

function csvCell(value) {
  if (value === null || value === undefined) return '';
  const text = String(value);
  return /[",\n]/.test(text) ? `"${text.replace(/"/g, '""')}"` : text;
}

function sourcesToCsv(sources) {
  const header = [
    'source_id', 'publisher', 'kind', 'ports', 'source_url', 'source_published_on',
    'source_published_at', 'checked_on', 'checked_at', 'valid_from', 'valid_through',
    'supported_claim', 'confidence', 'missing_evidence',
  ];
  const lines = [header.join(',')];
  for (const source of sources) {
    lines.push([
      source.id, source.publisher, source.kind, source.ports.join('; '), source.url,
      source.publishedOn, source.publishedAt ?? '', source.checkedOn, source.checkedAt,
      source.validFrom ?? '', source.validThrough ?? '', source.supportedClaim,
      source.confidence, source.missingEvidence,
    ].map(csvCell).join(','));
  }
  return lines.join('\n') + '\n';
}

function buildEvidence({ observations, checkedOn, checkedAt, previous, carried = null }) {
  const sources = [];
  const ports = [];
  const vesselApiPorts = {};

  for (const obs of observations) {
    vesselApiPorts[obs.slug] = { inbound: obs.inbound, events: obs.events, ok: obs.ok };
    if (!obs.ok) {
      ports.push({
        port: obs.name,
        slug: obs.slug,
        sources: [],
        review: `No VesselAPI observation was available for ${obs.name} in this run. No primary operational measurement was reviewed.`,
        observedAt: null,
        confidence: 'none — no observation in this run',
        missingEvidence: MISSING_EVIDENCE,
        changesSinceLastComparableObservation: null,
      });
      continue;
    }
    const sourceId = `vesselapi-${obs.slug}-${checkedOn}`;
    const claim = `VesselAPI reported ${plural(obs.inbound, 'vessel')} inbound to ${obs.name} and ${plural(obs.events, 'port event')} in the 24 hours to ${checkedAt}. This is a vessel-movement count, not a port-wide congestion measurement.`;
    sources.push({
      id: sourceId,
      publisher: 'VesselAPI',
      url: 'https://api.vesselapi.com',
      publishedOn: checkedOn,
      checkedOn,
      kind: 'vessel-movement-observation',
      access: 'VesselAPI vessel-movement data; counts only, no operator notice text',
      confidence: 'low for congestion; vessel counts do not measure queues, waiting time or berth utilisation',
      claim,
      supportedClaim: claim,
      publishedAt: null,
      checkedAt,
      observedAt: checkedAt,
      missingEvidence: MISSING_EVIDENCE,
    });
    ports.push({
      port: obs.name,
      slug: obs.slug,
      sources: [sourceId],
      review: `VesselAPI recorded ${plural(obs.inbound, 'vessel')} inbound and ${plural(obs.events, 'port event')} for ${obs.name} in the 24 hours to ${checkedAt}. Vessel movements are not a measurement of port-wide congestion: no timestamped queue, waiting-time or berth-utilisation measurement was verified, so congestion remains unknown.`,
      observedAt: checkedAt,
      confidence: 'low for congestion; vessel counts do not measure queues, waiting time or berth utilisation',
      missingEvidence: MISSING_EVIDENCE,
      changesSinceLastComparableObservation: changeNote(obs, previous),
    });
  }

  if (carried) {
    for (const port of carried.ports) ports.push(port);
    for (const source of carried.sources) sources.push(source);
    Object.assign(vesselApiPorts, carried.vesselApiPorts);
    ports.sort((a, b) => PORTS.findIndex((p) => p.slug === a.slug) - PORTS.findIndex((p) => p.slug === b.slug));
  }
  const previousVesselApi = previous?.vesselApi?.ports || null;
  let changesSincePreviousCheck;
  const failedPorts = observations.filter((o) => !o.ok).map((o) => o.name);
  if (!previousVesselApi) {
    changesSincePreviousCheck = 'First VesselAPI-observation run; no previous VesselAPI counts to compare. Earlier dated files record primary-notice reviews, not vessel-movement counts.';
  } else {
    const inboundChanged = observations.filter((o) => o.ok && previousVesselApi[o.slug]?.inbound !== o.inbound);
    const eventsChanged = observations.filter((o) => o.ok && previousVesselApi[o.slug]?.events !== o.events);
    changesSincePreviousCheck =
      `Inbound vessel counts changed at ${inboundChanged.length} of 17 ports since the previous check` +
      (inboundChanged.length ? `: ${inboundChanged.map((o) => o.name).join(', ')}` : '') +
      `. Port-event counts changed at ${eventsChanged.length} of 17 ports` +
      (eventsChanged.length ? `: ${eventsChanged.map((o) => o.name).join(', ')}` : '') + '.';
  }
  if (failedPorts.length) {
    changesSincePreviousCheck += ` No VesselAPI observation was available for ${failedPorts.join(', ')} in this run.`;
  }

  return {
    schemaVersion: 1,
    checkedOn,
    checkedAt,
    measurementObservedAt: null,
    previousComparableObservation: null,
    coverage: ports.length,
    status: 'unverified-metrics',
    methodology: carried ? METHODOLOGY + ' Daily rotating refresh: 2 ports re-observed each day within the VesselAPI free quota; other ports carry their last observation with its original date shown per port.' : METHODOLOGY,
    metricsForAllPorts: {
      observedAt: null,
      healthScore: null,
      congestionScore: null,
      waitingTimeHours: null,
      vesselsWaiting: null,
      berthUtilisationPercent: null,
      forecast: null,
      historicalChange: null,
      confidence: null,
      missingEvidence: null,
    },
    reuse: REUSE,
    vesselApi: {
      observedAt: checkedAt,
      windowHours: 24,
      source: 'VesselAPI',
      ports: vesselApiPorts,
    },
    audit: {
      sourceBranch: 'main',
      sourceCommit: process.env.GITHUB_SHA || null,
      changesSincePrevious: changesSincePreviousCheck,
      findings: [],
    },
    changesSincePreviousCheck,
    sources,
    ports,
  };
}

function changeNote(obs, previous) {
  const prev = previous?.vesselApi?.ports?.[obs.slug];
  if (!prev || prev.inbound === undefined) return null;
  if (prev.inbound === obs.inbound && prev.events === obs.events) return 'No change in VesselAPI counts since the previous check.';
  return `VesselAPI counts changed since the previous check (was ${prev.inbound ?? 'unknown'} inbound, ${prev.events ?? 'unknown'} events; now ${obs.inbound} inbound, ${obs.events} events).`;
}

async function main() {
  const args = process.argv.slice(2);
  const dryRun = args.includes('--dry-run');
  const mock = args.includes('--mock');
  const outIndex = args.indexOf('--out');
  const outDir = outIndex >= 0 && args[outIndex + 1]
    ? path.resolve(args[outIndex + 1])
    : path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..', 'public', 'data', 'port-evidence');

  const now = new Date();
  const checkedOn = londonDate(now);
  const checkedAt = now.toISOString();
  const from = new Date(now.getTime() - 24 * 60 * 60 * 1000).toISOString();
  const to = checkedAt;

  let previous = null;
  const previousPath = path.join(outDir, 'latest.json');
  if (existsSync(previousPath)) {
    try {
      previous = JSON.parse(await readFile(previousPath, 'utf8'));
    } catch {
      console.error('WARNING: previous latest.json could not be parsed; continuing without a comparison.');
    }
  }

  // Quota guard: a refresh under 5 days old means this run (scheduled
  // Monday or a retry) must make zero VesselAPI calls and succeed as a
  // no-op, so the 150/month free quota is never double-spent.
  const force = args.includes('--force');
  const dailyRotating = args.includes('--daily-rotating');
  if (dailyRotating && !force && previous?.checkedOn === checkedOn) {
    console.log(`Daily guard: latest.json already checked ${checkedOn}; zero VesselAPI calls.`);
    return;
  }
  const previousCheckedAt = previous?.checkedAt ? Date.parse(previous.checkedAt) : NaN;
  if (!dailyRotating && !force && Number.isFinite(previousCheckedAt)) {
    const ageMs = now.getTime() - previousCheckedAt;
    if (ageMs >= 0 && ageMs < 5 * 24 * 60 * 60 * 1000) {
      console.log(`Quota guard: latest.json checked ${previous.checkedAt} is under 5 days old; making zero VesselAPI calls and leaving data unchanged. Next real refresh is the first scheduled run at least 5 days after that check.`);
      return;
    }
  }

  const apiKey = process.env.VESSELAPI_KEY;
  if (!mock && !apiKey) {
    console.error('ERROR: VESSELAPI_KEY is not set. Set the repo secret VESSELAPI_KEY (or use --mock to test without a key).');
    process.exit(1);
  }

  // Daily rotating: 2 ports/day (4 calls), full cycle every 9 days.
  const epochDays = Math.floor(Date.parse(`${checkedOn}T00:00:00Z`) / 86400000);
  const dailyPorts = dailyRotating
    ? [0, 1].map((i) => PORTS[(epochDays * 2 + i) % PORTS.length])
    : PORTS;
  if (dailyRotating) console.log(`Daily rotating refresh: ${dailyPorts.map((p) => p.name).join(', ')} (4 VesselAPI calls)`);
  const observations = mock
    ? dailyPorts.map(mockObservePort)
    : (await Promise.allSettled(dailyPorts.map((port) => observePort(port, apiKey, from, to))))
      .map((result, i) => (result.status === 'fulfilled' ? result.value : { ...dailyPorts[i], ok: false, inbound: null, events: null, error: result.reason?.message || 'request failed' }));

  const succeeded = observations.filter((o) => o.ok).length;
  const failed = observations.filter((o) => !o.ok);
  for (const o of failed) console.error(`WARNING: no VesselAPI observation for ${o.name}: ${o.error}`);
  if (succeeded === 0) {
    console.error('ERROR: VesselAPI returned no usable observation. Writing nothing.');
    process.exit(1);
  }

  let carried = null;
  if (dailyRotating && previous?.ports?.length === 17) {
    const refreshed = new Set(dailyPorts.map((p) => p.slug));
    const carriedPorts = previous.ports.filter((p) => !refreshed.has(p.slug));
    const carriedSourceIds = new Set(carriedPorts.flatMap((p) => p.sources || []));
    carried = {
      ports: carriedPorts,
      sources: (previous.sources || []).filter((src) => carriedSourceIds.has(src.id)),
      vesselApiPorts: Object.fromEntries(Object.entries(previous.vesselApi?.ports || {}).filter(([slug]) => !refreshed.has(slug))),
    };
  }
  const evidence = buildEvidence({ observations, checkedOn, checkedAt, previous, carried });
  const json = JSON.stringify(evidence, null, 2) + '\n';
  const csv = sourcesToCsv(evidence.sources.map((s) => ({ ...s, ports: evidence.ports.filter((p) => p.sources.includes(s.id)).map((p) => p.port) })));

  console.log(`checkedOn=${checkedOn} checkedAt=${checkedAt} refreshed=${succeeded}/${dailyPorts.length} ports this run, ${failed.length} without observation, sources=${evidence.sources.length}, coverage=${evidence.coverage}`);
  if (dryRun) {
    console.log('Dry run — no files written.');
    console.log(json.slice(0, 2000));
    return;
  }

  await mkdir(outDir, { recursive: true });
  await writeFile(path.join(outDir, `${checkedOn}.json`), json, 'utf8');
  await writeFile(path.join(outDir, 'latest.json'), json, 'utf8');
  await writeFile(path.join(outDir, `${checkedOn}.csv`), csv, 'utf8');
  await writeFile(path.join(outDir, 'latest.csv'), csv, 'utf8');
  console.log(`Wrote ${checkedOn}.json/.csv and latest.json/.csv to ${outDir}`);
}

main().catch((error) => {
  console.error(`ERROR: ${error.message}`);
  process.exit(1);
});
