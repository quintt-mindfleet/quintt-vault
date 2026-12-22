# B-30 · Release v1.0.4 — discovery pass deployed

**2026-12-22 02:56 UTC.** `main` at **`881313b`** (merge of discovery commit `3d3e527`), 44 files.
Deployed to `/opt/quintt/releases/v1.0.4`; `/opt/quintt/current` repointed; service restarted.

## What shipped

Favicon set (SVG, ICO, 180px Apple, 192, 512, manifest) derived from the existing mark **by cropping,
not redrawing** · seven 1200×630 social cards (72–129 KB) mapped to six routes plus a neutral default ·
metadata audit across all 17 routes (titles 50–59, descriptions 140–158, no duplicates) ·
build-time `lastmod` on all 17 sitemap URLs · alt text on 53 rendered images (29 described, 24 decorative,
zero missing) and `aria-hidden` on 28 decorative SVGs · contact form labels and `name`/`email`
autocomplete with field names untouched · `/.well-known/security.txt` · one `Content-Signal` line.

Tests 265/265 across 45 files; build and lint exit 0.

## Verified live, at the public hostname

```
favicon.svg                    200
site.webmanifest               200
/.well-known/security.txt      200
/social/og/home.jpg            200
robots.txt                     Content-Signal: search=yes, ai-input=yes, ai-train=yes
sitemap.xml                    17 × <lastmod>
/academy og:image              https://www.quintt.co.in/social/og/academy.jpg
```

## Deliberately excluded from this pass

`agents.json`, `mcp.json`, WebMCP meta and `data-mcp-action` attributes — no ratified standard and no
consumer beyond one browser. Markdown content negotiation — deferred. Post-quantum key exchange — an
infrastructure change (AL2023 ships OpenSSL 3.2; ML-KEM needs 3.5 plus `X25519MLKEM768`), not a website fix,
and it belongs with the CDN decision.

## Still open

- `x-release: unknown`. `RELEASE_IDENTITY` was passed to the build but the build-info script reports
  `unknown`, so it reads a different variable name. The header is emitted from the build, not the runtime
  environment — setting `RELEASE_IDENTITY` in `/etc/quintt/website.env` has no effect on it.
- `v1.0.4` tag not yet created. Tag **after** a verified deploy, never before.
- Two Fly DNS records still present in Wix.
- `learn.quintt.co.in` still on `15.252.127.161`; its 301 to the Academy host is deferred to launch.
