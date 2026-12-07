#!/usr/bin/env node
/**
 * Validate a port-evidence JSON file against what
 * src/pages/resources/PortCongestion.tsx requires to render it.
 *
 * Checks (exit 0 = valid, exit 1 = invalid):
 * - checkedOn is a YYYY-MM-DD date and checkedAt (when present) parses
 * - ports is an array of exactly the 17 known ports, unique slugs,
 *   each with a non-empty review and a sources array
 * - coverage === ports.length (the page throws otherwise)
 * - every id in a port's sources[] exists in sources[]
 * - every source has id, url, publisher, kind, confidence and a claim
 * - measurementObservedAt is null or a parseable date
 * - methodology is a non-empty string
 * - no verified health/congestion metrics are smuggled in:
 *   metricsForAllPorts (when present) must have null healthScore,
 *   congestionScore, waitingTimeHours, vesselsWaiting and
 *   berthUtilisationPercent
 *
 * Usage: node scripts/validate-port-evidence.mjs <file.json>
 */
import { readFile } from 'node:fs/promises';

const KNOWN_SLUGS = [
  'felixstowe', 'southampton', 'london-gateway', 'liverpool', 'bristol',
  'tilbury', 'immingham', 'grangemouth', 'holyhead', 'belfast', 'larne',
  'londonderry', 'dublin', 'cork', 'rosslare-europort', 'shannon-foynes',
  'waterford',
];

function fail(errors, message) {
  errors.push(message);
}

async function main() {
  const file = process.argv[2];
  if (!file) {
    console.error('Usage: node scripts/validate-port-evidence.mjs <file.json>');
    process.exit(1);
  }

  const errors = [];
  let data;
  try {
    data = JSON.parse(await readFile(file, 'utf8'));
  } catch (error) {
    console.error(`INVALID: cannot read/parse ${file}: ${error.message}`);
    process.exit(1);
  }

  if (!/^\d{4}-\d{2}-\d{2}$/.test(data.checkedOn || '') || Number.isNaN(Date.parse(data.checkedOn))) {
    fail(errors, `checkedOn is not a YYYY-MM-DD date: ${data.checkedOn}`);
  }
  if (data.checkedAt !== undefined && data.checkedAt !== null && Number.isNaN(Date.parse(data.checkedAt))) {
    fail(errors, `checkedAt does not parse as a date: ${data.checkedAt}`);
  }
  if (data.measurementObservedAt !== null && data.measurementObservedAt !== undefined
    && Number.isNaN(Date.parse(data.measurementObservedAt))) {
    fail(errors, `measurementObservedAt is neither null nor a date: ${data.measurementObservedAt}`);
  }
  if (typeof data.methodology !== 'string' || !data.methodology.trim()) {
    fail(errors, 'methodology is missing or empty');
  }

  if (!Array.isArray(data.ports)) {
    fail(errors, 'ports is not an array');
  } else {
    if (data.ports.length !== 17) fail(errors, `ports has ${data.ports.length} entries, expected 17`);
    const slugs = data.ports.map((p) => p?.slug);
    if (new Set(slugs).size !== slugs.length) fail(errors, 'port slugs are not unique');
    for (const slug of KNOWN_SLUGS) {
      if (!slugs.includes(slug)) fail(errors, `missing known port slug: ${slug}`);
    }
    for (const port of data.ports) {
      if (typeof port?.port !== 'string' || !port.port) fail(errors, `port entry missing name: ${JSON.stringify(port?.slug)}`);
      if (!Array.isArray(port?.sources)) fail(errors, `port ${port?.slug} sources is not an array`);
      if (typeof port?.review !== 'string' || !port.review.trim()) fail(errors, `port ${port?.slug} review is missing or empty`);
    }
  }
  if (data.coverage !== data.ports?.length) {
    fail(errors, `coverage (${data.coverage}) does not equal ports.length (${data.ports?.length}); the page rejects this file`);
  }

  if (!Array.isArray(data.sources)) {
    fail(errors, 'sources is not an array');
  } else {
    const ids = new Set(data.sources.map((s) => s?.id));
    for (const port of data.ports || []) {
      for (const id of port?.sources || []) {
        if (!ids.has(id)) fail(errors, `port ${port.slug} references unknown source id: ${id}`);
      }
    }
    for (const source of data.sources) {
      for (const field of ['id', 'url', 'publisher', 'kind', 'confidence']) {
        if (typeof source?.[field] !== 'string' || !source[field].trim()) {
          fail(errors, `source ${source?.id} has missing/empty ${field}`);
        }
      }
      if (source?.claim !== null && typeof source?.claim !== 'string') {
        fail(errors, `source ${source?.id} claim is neither a string nor null`);
      }
    }
  }

  const metrics = data.metricsForAllPorts;
  if (metrics) {
    for (const field of ['healthScore', 'congestionScore', 'waitingTimeHours', 'vesselsWaiting', 'berthUtilisationPercent']) {
      if (metrics[field] !== null && metrics[field] !== undefined) {
        fail(errors, `metricsForAllPorts.${field} is set (${metrics[field]}); unverified metrics must stay null`);
      }
    }
  }

  if (errors.length) {
    console.error(`INVALID: ${file}`);
    for (const error of errors) console.error(`  - ${error}`);
    process.exit(1);
  }
  console.log(`VALID: ${file} (checkedOn=${data.checkedOn}, coverage=${data.coverage}, ports=${data.ports.length}, sources=${data.sources.length})`);
}

main().catch((error) => {
  console.error(`ERROR: ${error.message}`);
  process.exit(1);
});
