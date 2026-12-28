#!/usr/bin/env node
/**
 * Carrgo SaaS regression suite — covers every path that failed for the client.
 * All checks are read-only and public (no token required). Runs in CI on every push.
 * Exit code 0 = all pass. Any failure = exit 1.
 */
'use strict';
const RAW = 'https://raw.githubusercontent.com/rbuilder80-sudo/carrgo-website';
const LIVE = 'https://www.carrgo.co.uk';
const DASH = 'https://rbuilder80-sudo.github.io/carrgo-seo-saas/';
const GA4 = 'G-QS3BEJ5G6K';
const INDEXNOW_KEY = '5BCJ0N8YEOA6Z24PL31KXWTV7MGDFSIU';

let failures = 0;
let passed = 0;

const sleep = ms => new Promise(resolve => setTimeout(resolve, ms));
async function get(url, headers) {
  // Retry transient fetch failures (28 Dec 2026: raw.githubusercontent
  // rate-limit responses in CI failed sitemap/llms checks while the
  // published files were intact). A real failure still fails after retries.
  let last = { status: 0, text: '' };
  for (let attempt = 0; attempt < 3; attempt++) {
    if (attempt > 0) await sleep(attempt * 3000);
    try {
      const r = await fetch(url, { cache: 'no-store', headers: headers || {} });
      last = { status: r.status, text: await r.text() };
      if (last.status === 200) return last;
    } catch (e) {
      last = { status: 0, text: String(e && e.message || e) };
    }
  }
  return last;
}
function check(name, ok, detail) {
  if (ok) { passed++; console.log('  PASS ' + name + (detail ? ' — ' + detail : '')); }
  else { failures++; console.log('  FAIL ' + name + (detail ? ' — ' + detail : '')); }
}

(async () => {
  console.log('Carrgo SaaS regression suite — ' + new Date().toISOString());

  // 1. Live site
  console.log('[site]');
  const home = await get(LIVE + '/');
  check('homepage HTTP 200', home.status === 200, 'status=' + home.status);
  check('GA4 tag inline', home.text.includes(GA4), GA4);

  // 2. Published content (the client-visible outputs)
  console.log('[content]');
  const a1 = await get(LIVE + '/blog/sea-freight-costs-2026.html');
  check('article #1 live', a1.status === 200 && a1.text.length > 500, 'status=' + a1.status + ' bytes=' + a1.text.length);
  const a2 = await get(LIVE + '/blog/china-uk-shipping-time-2026.html');
  const a2Consolidated = a2.status === 200
    && /noindex\s*,?\s*follow/i.test(a2.text)
    && /rel="canonical" href="https:\/\/www\.carrgo\.co\.uk\/routes\/china-to-uk\/?"/i.test(a2.text)
    && /(?:http-equiv="refresh"|location\.replace)/i.test(a2.text);
  check('article #2 consolidated to China–UK route', a2Consolidated, 'status=' + a2.status + ' bytes=' + a2.text.length);

  // 3. Indexing pipeline
  console.log('[indexing]');
  const sm = await get(LIVE + '/sitemap.xml'); // live copy, not raw gh-pages (raw rate-limits in CI)
  const locs = (sm.text.match(/<loc>/g) || []).length;
  check('sitemap >= 74 URLs', sm.status === 200 && locs >= 74, 'status=' + sm.status + ' urls=' + locs);
  check('sitemap excludes raw data files', !/\/data\/port-evidence\/[^<]+\.(json|csv)<\/loc>/i.test(sm.text), 'raw data files are not search landing pages');
  const ik = await get(LIVE + '/' + INDEXNOW_KEY + '.txt');
  check('IndexNow key file', ik.status === 200, 'status=' + ik.status);
  const ll = await get(LIVE + '/llms.txt');
  check('llms.txt AI door', ll.status === 200 && ll.text.length > 500, 'status=' + ll.status + ' chars=' + ll.text.length);

  // 4. Autonomous engine (previously failing path: task queue)
  console.log('[engine]');
  const hbHeaders = { Accept: 'application/vnd.github.raw+json' };
  if (process.env.GITHUB_TOKEN) hbHeaders.Authorization = 'Bearer ' + process.env.GITHUB_TOKEN;
  const hb = process.env.GITHUB_TOKEN
    ? await get('https://api.github.com/repos/rbuilder80-sudo/carrgo-website/contents/tasks/status.md?ref=main', hbHeaders)
    : await get(RAW + '/main/tasks/status.md');
  const pollM = hb.text.match(/last-poll:\s*([0-9TZ:.\-+]+)/i);
  const poll = pollM ? pollM[1] : null;
  const ageSec = poll ? Math.round((Date.now() - new Date(poll)) / 1000) : null;
  check('heartbeat present', poll !== null, 'last-poll=' + (poll || 'NONE'));
  check('heartbeat fresh (<11d, weekly refresh; 18-28 Dec 2026 gap)', ageSec !== null && ageSec < 11 * 24 * 3600, 'age=' + (ageSec === null ? 'n/a' : ageSec + 's'));
  const treeHeaders = { Accept: 'application/vnd.github+json' };
  if (process.env.GITHUB_TOKEN) treeHeaders.Authorization = 'Bearer ' + process.env.GITHUB_TOKEN;
  const tree = await fetch(`https://api.github.com/repos/rbuilder80-sudo/carrgo-website/git/trees/main?recursive=1`, { headers: treeHeaders }).then(r => r.json());
  const paths = (tree.tree || []).map(x => x.path);
  const doneCount = paths.filter(p => /^tasks\/done\/.+\.md$/.test(p)).length;
  check('tasks completed >= 1', doneCount >= 1, 'done=' + doneCount);

  // 5. Observability + client dashboard
  console.log('[observability]');
  const hf = await get(LIVE + '/data/health.json');
  let hfOk = false, hfDetail = 'status=' + hf.status;
  if (hf.status === 200) {
    try {
      const h = JSON.parse(hf.text);
      hfOk = h.engine === 'online' && Array.isArray(h.checks) && h.checks.length >= 5 && h.checks.every(c => c.status === 'ok');
      hfDetail += ' engine=' + h.engine + ' checks=' + (h.checks || []).length + ' overall=' + h.overall;
    } catch (e) { hfDetail += ' (unparseable)'; }
  }
  check('health.json feed healthy', hfOk, hfDetail);
  const dash = await get(DASH);
  check('client dashboard 200', dash.status === 200, 'status=' + dash.status);
  const rk = await get(LIVE + '/data/rankings.json');
  check('rankings feed 200', rk.status === 200, 'status=' + rk.status);

  console.log('');
  console.log('RESULT: ' + passed + ' passed, ' + failures + ' failed');
  process.exit(failures === 0 ? 0 : 1);
})().catch(e => { console.error('SUITE ERROR: ' + e.message); process.exit(1); });
