#!/usr/bin/env python3
"""Publish a fresh dist/ build onto a gh-pages checkout.

GitHub Pages for this repo is configured as Deploy from a branch:
gh-pages, not GitHub Actions. The old deploy workflow uploaded a
Pages artifact, so the next push to gh-pages (for example the weekly
port-congestion report on 2026-12-16) rebuilt the site from the stale
gh-pages tree and the France/Poland/Vietnam/DDP static pages, which
only existed in dist/, returned 404 again.

This script merges dist/ over the gh-pages checkout instead of
replacing it: files that only exist on gh-pages (legacy pages and the
weekly congestion reports) are preserved, the sitemap is union-merged
so neither side loses URLs, and the congestion-report index is kept
when it links newer reports than the build contains.
"""
import re
import shutil
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

REQUIRED = [
    "routes/france-to-uk/index.html",
    "routes/poland-to-uk/index.html",
    "routes/vietnam-to-uk/index.html",
    "services/ddp-shipping-uk/index.html",
]
SITEMAP_NS = "http://www.sitemaps.org/schemas/sitemap/0.9"


def newest_date(path):
    if not path.is_file():
        return ""
    dates = re.findall(r"20\d\d-\d\d-\d\d", path.read_text(errors="ignore"))
    return max(dates, default="")


def sitemap_url_is_indexable(loc, target_dir):
    """Drop union-merged URLs whose published page is noindex, a redirect
    stub, or canonicalised elsewhere (Ahrefs 20 Dec 2026: 4 noindex /
    non-canonical congestion stubs kept re-entering the sitemap)."""
    path = loc.replace("https://www.carrgo.co.uk", "").strip("/")
    page = target_dir / path / "index.html" if path else target_dir / "index.html"
    if loc.endswith(".html"):
        page = target_dir / path
    if not page.is_file():
        return True  # legacy gh-pages-only URL we cannot inspect; keep
    html = page.read_text(errors="ignore")
    robots = re.search(r'<meta name="robots" content="([^"]*)"', html, re.I)
    if robots and "noindex" in robots.group(1).lower():
        return False
    if re.search(r'<meta http-equiv="refresh"', html, re.I):
        return False
    canonical = re.search(r'<link rel="canonical" href="([^"]+)"', html, re.I)
    if canonical and canonical.group(1).rstrip("/") != loc.rstrip("/"):
        return False
    return True


def merge_sitemap(new_file, target_file, target_dir):
    if not target_file.is_file():
        shutil.copy2(new_file, target_file)
        return
    ET.register_namespace("", SITEMAP_NS)
    new_tree = ET.parse(new_file)
    new_root = new_tree.getroot()
    seen = set()
    for url in new_root.findall(f"{{{SITEMAP_NS}}}url"):
        loc = url.findtext(f"{{{SITEMAP_NS}}}loc")
        if loc:
            seen.add(loc.strip())
    old_root = ET.parse(target_file).getroot()
    kept = 0
    for url in old_root.findall(f"{{{SITEMAP_NS}}}url"):
        loc = url.findtext(f"{{{SITEMAP_NS}}}loc")
        if loc and loc.strip() not in seen and sitemap_url_is_indexable(loc.strip(), target_dir):
            new_root.append(url)
            kept += 1
    new_tree.write(target_file, encoding="UTF-8", xml_declaration=True)
    print(f"sitemap: kept {kept} gh-pages-only URLs")


def main():
    if len(sys.argv) != 3:
        raise SystemExit("usage: publish-gh-pages.py <dist-dir> <gh-pages-checkout>")
    dist = Path(sys.argv[1])
    target = Path(sys.argv[2])
    if not dist.is_dir() or not target.is_dir():
        raise SystemExit(f"missing directory: {dist} or {target}")
    missing = [rel for rel in REQUIRED if not (dist / rel).is_file()]
    if missing:
        raise SystemExit(f"build is missing required static pages: {missing}")
    preserve = set()
    congestion_index = "resources/uk-port-congestion-report/index.html"
    if newest_date(target / congestion_index) > newest_date(dist / congestion_index):
        preserve.add(congestion_index)
        print(f"preserving newer {congestion_index} from gh-pages")
    copied = 0
    for path in sorted(dist.rglob("*")):
        if not path.is_file():
            continue
        rel = path.relative_to(dist).as_posix()
        if rel in preserve or rel == "sitemap.xml":
            continue
        out = target / rel
        out.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(path, out)
        copied += 1
    merge_sitemap(dist / "sitemap.xml", target / "sitemap.xml", target)
    (target / "CNAME").write_text("www.carrgo.co.uk\n")
    (target / ".nojekyll").touch()
    missing = [rel for rel in REQUIRED if not (target / rel).is_file()]
    if missing:
        raise SystemExit(f"publish did not produce required pages: {missing}")
    print(f"published {copied} build files onto {target}; required pages present")


if __name__ == "__main__":
    main()
