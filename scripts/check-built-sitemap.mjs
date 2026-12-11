import assert from 'node:assert/strict';
import { existsSync, readFileSync, statSync } from 'node:fs';
import path from 'node:path';

const output = path.resolve(process.argv[2] || 'dist');
const sitemap = readFileSync(path.join(output, 'sitemap.xml'), 'utf8');
const urls = [...sitemap.matchAll(/<loc>(.*?)<\/loc>/g)].map(match => match[1]);
assert.ok(urls.length > 0, 'Built sitemap must contain URLs');
assert.equal(new Set(urls).size, urls.length, 'Sitemap contains duplicate URLs');
for (const location of urls) {
  const url = new URL(location);
  assert.equal(url.origin, 'https://www.carrgo.co.uk');
  const relative = decodeURIComponent(url.pathname).replace(/^\//, '');
  const target = path.resolve(output, relative.endsWith('/') || !relative ? `${relative}index.html` : relative);
  assert.ok(target.startsWith(output + path.sep), `Path escapes output: ${location}`);
  assert.ok(existsSync(target) && statSync(target).isFile(), `Sitemap URL has no built page: ${location}`);
  const html = readFileSync(target, 'utf8');
  assert.ok(!/<meta[^>]*name="robots"[^>]*content="[^"]*noindex/i.test(html), `Sitemap includes noindex: ${location}`);
  assert.ok(!/<meta[^>]*http-equiv="refresh"/i.test(html), `Sitemap includes redirect: ${location}`);
  assert.equal(html.match(/<link[^>]*rel="canonical"[^>]*href="([^"]+)"/i)?.[1], location, `Canonical mismatch: ${location}`);
}
console.log(`Built sitemap checks passed: ${urls.length} unique, indexable pages with matching canonicals and output files.`);

// These previously published URLs disappeared on a clean Pages rebuild.
// Assert their disposition independently of the sitemap generator.
const recoveredPages = [
  '/blog/uk-customs-clearance-process-2026.html',
  '/customs-clearance-manchester/',
  '/guides/',
  '/guides/customs-clearance/',
  '/guides/eori-number/',
  '/guides/import-vat/',
  '/guides/woocommerce-importing/',
  '/resources/china-uk-rates-july-2026/',
  '/services/break-bulk-project-cargo/',
  '/tools/uk-import-cost-tracker/',
  '/tools/woocommerce-uk-import-readiness-plugin/',
];
const site = 'https://www.carrgo.co.uk';
for (const slug of recoveredPages) {
  assert.ok(urls.includes(site + slug), `Previously published page missing from sitemap: ${slug}`);
}
const archive = '/resources/uk-port-congestion-report/archive/';
assert.ok(urls.includes(site + archive), 'Report archive redirect target must be indexable');
for (const date of ['2026-11-03', '2026-11-24', '2026-11-25', '2026-12-05']) {
  const slug = `/resources/uk-port-congestion-report/${date}/`;
  const stub = readFileSync(path.join(output, slug.slice(1), 'index.html'), 'utf8');
  assert.ok(!urls.includes(site + slug), `Archived redirect in sitemap: ${slug}`);
  assert.ok(stub.includes(`http-equiv="refresh" content="0; url=${archive}"`), `Invalid archive redirect: ${slug}`);
  assert.ok(stub.includes('name="robots" content="noindex, follow"'), `Indexable archive redirect: ${slug}`);
}
const workbook = 'assets/downloads/carrgo-uk-import-cost-tracker.xlsx';
const tracker = readFileSync(path.join(output, 'tools/uk-import-cost-tracker/index.html'), 'utf8');
assert.ok(tracker.includes(`href="/${workbook}"`), 'Import cost tracker download link missing');
assert.ok(statSync(path.join(output, workbook)).size > 0, 'Import cost tracker workbook is empty');
console.log('Recovery guard passed: 11 indexable pages, four archive redirects and the tracker download.');
