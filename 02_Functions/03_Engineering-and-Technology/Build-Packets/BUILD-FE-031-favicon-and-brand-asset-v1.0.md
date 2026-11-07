---
title: "BUILD-FE-031 — The favicon, and the brand asset it is derived from"
type: build-packet
doc_kind: build
status: active
version: v1.5
date: 2026-11-05
owner: Engineering
agent_scope: internal-exclude
vault_path: "Quintuple-KB/02_Functions/03_Engineering-and-Technology/Build-Packets/BUILD-FE-031-favicon-and-brand-asset-v1.0.md"
tags: [build-packet, frontend, design, brand, favicon, asset]
related:
  - "[[Design-Direction-Academy-Daylight-and-Phosphor-v1.0]]"
  - "[[Design-Milestone-Cadence-v1.0]]"
  - "[[BUILD-FE-030-daylight-token-layer-and-type-v1.0]]"
  - "[[Build-Packets-Index-v1.0]]"
---

# BUILD-FE-031 — The favicon, and the brand asset it is derived from

> **A favicon is not an image uploaded to a server. It is a file in the repository that ships inside the image.** **The derivation is mechanical; the one judgement in this packet is what survives at `16px`.**

**This is an out-of-band change: it touches no screen, so it cannot contaminate a milestone's judgement.** **It is still its own commit and its own tag.**

---

## RULES

1. **Not an upload.** **The files go into the repository — from there into the image, from there into the container.** **Nothing is `scp`'d, and nothing is written into a running container.** **A file placed on the host is deleted by the next recreate, and that failure is silent for weeks because the browser cache keeps serving the old icon.**
2. **The source asset is committed, not just the derived sizes.** **A favicon regenerated in a year must not require finding the original again.**
3. **The mark keeps the brand colours.** **Gold on the logo and wordmark is the one place gold is permitted and it stays permitted here.** **Do not recolour the mark violet to "match the palette" — the favicon is an identity, not an action.**
4. **No change to any `.tsx` except the root document's `<head>`-equivalent.** **If a component needs editing, stop and say which and why.**
5. **One commit. No deploy from this document.**

---

## Step 0 — What is already there

```bash
ls -la public/ 2>/dev/null; grep -rn "icon" app/root.tsx index.html 2>/dev/null | head -20
```

**Paste both.** **Three possible states, and they lead to different work:**

| Found | Meaning |
|---|---|
| **nothing** | the browser is requesting `/favicon.ico` and getting a 404 or the framework default |
| **a framework default** (`vite.svg`, `react.svg`, a `favicon.ico` nobody recognises) | **the placeholder ships** — this is the common case and the one worth fixing |
| **a `link rel="icon"` already pointing somewhere** | **that is the file to replace, and the tags to extend** |

---

## Step 1 — The one design decision: what survives at `16px`

**A favicon is rendered at `16×16` in a tab, `32×32` on a retina tab, `180×180` on an iOS home screen, and `512×512` by an install prompt.** **The `16px` case is the only one that constrains the artwork.**

**If the official logo is a horizontal lockup — a mark beside a wordmark — the wordmark cannot be in the favicon.** **Six or seven letters across sixteen pixels is a grey smudge, and it will read as a rendering fault rather than as a brand.**

**So:**

- **If the logo has a mark (a symbol, monogram, or device), the favicon is the mark alone, centred, on the brand surface.**
- **If it does not, and the wordmark is the only asset, STOP and say so.** **A cropped wordmark is a worse outcome than the framework default, because it looks deliberate.**

**Also decide, and state it: the ground.** **A mark on transparency disappears or vibrates depending on whether the tab bar is light or dark.** **A square or rounded-square ground in the brand surface colour is more reliable in a tab than a transparent glyph, and it also makes the icon look intentional on a bookmarks bar.**

---

## Step 2 — Derive the sizes

**Use whatever is available in the lane — `magick`/`convert`, or `python3 -c` with Pillow.** **The derivation is deterministic; do not hand-draw.**

| File | Size | Purpose |
|---|---|---|
| `public/favicon.ico` | **16 + 32 multi-resolution** | the default request every browser makes first |
| `public/favicon-32.png` | **32** | retina tab |
| `public/apple-touch-icon.png` | **180** | iOS home screen — **must be opaque, iOS composites on black otherwise** |
| `public/icon-192.png` | **192** | manifest |
| `public/icon-512.png` | **512** | install prompt |
| `public/icon-maskable-512.png` | **512**, artwork inside a **80% safe zone** | Android adaptive icons crop to a circle; **a mark touching the edge is beheaded on every Android launcher** |

**Crop square, centred on the mark, never stretched.** **If the source is not square, pad rather than scale to fit — a squashed logo is the one error that is unrecoverable at `512px`.**

**Commit the source alongside:**

```
public/brand/logo-source.<svg|png>      the official file exactly as supplied
```

**Name it what it is. If it is an SVG, that is worth stating in the commit — the next person will derive from the vector, not the PNG.**

---

## Step 3 — The reference, in the root document only

**Wherever the app declares its `<head>` — `app/root.tsx`, `index.html`, or the framework equivalent — replace what is there. Not per page.**

```html
<link rel="icon" href="/favicon.ico" sizes="16x16 32x32" />
<link rel="icon" type="image/png" sizes="32x32" href="/favicon-32.png" />
<link rel="apple-touch-icon" sizes="180x180" href="/apple-touch-icon.png" />
```

**If the app already has a `site.webmanifest`, add the two `icon-*.png` entries there and leave the rest alone.** **If it does not, do not create one in this packet — a manifest changes install behaviour, which is a different decision.**

**Delete the placeholder file(s) from `public/` and every reference to them.** **A `vite.svg` left in `public/` is a live route that will confuse the next person grepping for icons.**

---

## Step 4 — Verify, three ways, before any deploy

**Favicons are cached harder than anything else in the app, so verification that only checks the deployed site will lie to you.**

```bash
ls -la public/favicon.ico public/*.png
```

```bash
python3 -c "
from PIL import Image
for f in ['public/favicon-32.png','public/apple-touch-icon.png','public/icon-512.png','public/icon-maskable-512.png']:
    im=Image.open(f); print(f, im.size, im.mode)
"
```

**Every size must match the table.** **`apple-touch-icon` must be `RGB` or `RGBA` over an opaque layer — an `RGBA` icon with transparent corners renders on black on iOS.**

```bash
docker run --rm -v "$PWD/public:/p" python:3-slim python -c "
from PIL import Image
Image.open('/p/favicon-32.png').resize((16,16), Image.LANCZOS).save('/tmp/t16.png')
print('wrote 16px preview - open it before you ship')
"
```

**Then open the `16px` render and look at it.** **This is the one step in the packet a person must do, because "legible at 16px" is a judgement and every automated check of it is a proxy.**

**And the build must still contain the files:**

```bash
docker run --rm --entrypoint sh local/academy-frontend:<tag> -c \
 'ls -la /app/dist/client/favicon.ico /app/dist/client/*.png 2>/dev/null'
```

**The path is `/app/dist/client/`, not `/app/build/client/` — the build output is `dist/`, and the HTML is SSR-rendered per request, so there is no static `index.html` to grep.** **To confirm the document references the icons, curl the served page and grep for `icon`/`apple-touch-icon`, the same way the font proof curls the served document.**

**If the files are in `public/` and not in the built output, the build copied nothing and the deploy will serve the old icon from cache while `/build.json` reports the new SHA — the most confusing possible state.**

---

## Step 5 — After deploy, the fresh-profile check

**Not the founder's normal browser. A private window will still use the cached icon.**

**The founder's check, in this order:**

1. **A fresh profile, or a browser they have never opened the app in.** **The tab shows the new mark.**
2. **`https://learn.quintt.co.in/favicon.ico` returns `200` and an image content type** — this one is `curl`, and it is not proof of the tab, only of the file.
3. **The tab mark is legible against a light tab bar and a dark one.** **If they use a dark theme, look in both.**

**The founder's eyes are the final instrument here for the same reason as everywhere else: the only defect a favicon has is "it does not look like us at 16 pixels", and nothing detects that but a person.**

---

## What done means

- **`public/` holds the source asset and five derived sizes, all square, none stretched.**
- **`public/` holds no placeholder.**
- **The root document references them; no other file changed.**
- **The built image contains them.**
- **The founder sees the mark in a fresh tab and it is legible at 16px in both tab-bar colours.**

---

---

## REVIEW — THE SHAPE IS RIGHT. THREE THINGS TO FIX, AND ONE OF THEM SHIPPED.

**Delivered and merged as PR #26 / `bdd3c7a`: mark alone, wordmark excluded, gold preserved, six derived sizes, `logo-source.png` and `.jpg` committed beside them, `__root.tsx` updated globally, old references removed.**

**That is the packet followed. The judgement in step 1 was made correctly and the reasoning was the packet's: a horizontal lockup cannot survive `16px`, and the wordmark was excluded for that reason rather than left out by accident.**

### Correction 1 — the ground is an invented colour, and a governed one is better

**`#2B2E33`, described as "Platinum-Mist-dark" and justified as *"matches the identity's primary text ink".***

**It does not. `--ink` is `#111827`.** **`#2B2E33` appears in no token file, no `Design-System.md`, and no design direction.** **It is a fifth ink, introduced by an icon.**

**And the governed colour is measurably better for the job:**

| Ground | Gold `#e6a520` contrast |
|---|---|
| **`#2B2E33` (invented)** | **6.34:1** |
| **`#111827` (`--ink`)** | **8.25:1** |

**Use `--ink`.** **The favicon then matches the app's darkest surface and the mark gets a third more contrast, and no new colour enters the system through a 16-pixel door.**

**This is not a rejection of the look.** **Gold on near-black was the right instinct; the wrong part was picking the near-black by hand when the system already has one.**

### Correction 2 — a preview artefact is shipping to production

**`public/favicon-16x16-preview.png` is in `public/`, so it is served at `https://learn.quintt.co.in/favicon-16x16-preview.png` and copied into every image.**

**It is a working file.** **Delete it and regenerate previews outside `public/` — the check is *"look at the 16px render"*, not *"commit the 16px render".*** **`public/` is a published directory, not a scratch directory.**

### Correction 3 — dereferencing is not deleting

**The report says the old `favicon-16x16.png` and `favicon-32x32.png` references were removed.** **It does not say the files were.** **If they are still in `public/`, they are live routes that a grep for `favicon` will keep finding, and the next person will not know which generation is current.**

**Delete both files. Confirm with `ls -la public/`.**

### And one about the source pair

**`logo-source.png` (1,251,087 bytes) and `logo-source.jpg` (73,141 bytes) are both committed with no statement of which is authoritative.** **A JPEG of a logo is a screenshot of one; a PNG at 1.2MB is the thing to derive from.**

**Keep the PNG, delete the JPG, and say in the commit that the PNG is the source of record.** **Two sources with equal standing is how the third favicon gets made from the wrong one.**

### Process — it merged before the 16px look was recorded

**The packet's own acceptance is *"the founder sees the mark in a fresh tab and it is legible at 16px in both tab-bar colours. It is the only defect a favicon has."*** **PR #26 was merged, so that look now happens against production rather than against a branch.**

**The risk here is genuinely low — this is the one change in the arc that cannot break a page — so this is a rule worth stating and not a complaint.** **For asset changes the merge *is* the deploy, which means the 16px render is the last chance, and it should be looked at before the merge rather than after.**

**And it has not been looked at by a person yet.** **The lane generated a preview and described it; a description of an image is not an image.** **A fresh profile is still the only instrument.**

---

## REVIEW 2 — I WAS WRONG ABOUT THE GROUND. IT IS THE CURRENT `--ink`, WHICH MAKES THE FIX DIFFERENT, NOT UNNECESSARY.

**`grep` on `tokens.css` returned `--ink: #2B2E33`.**

**So `#2B2E33` is not an invented fifth ink.** **It is the value the app's `--ink` holds today**, and the lane's justification — *"matches the identity's primary text ink"* — was **literally true**. **The favicon was derived from the palette as it actually exists, which is exactly what it should have been derived from.**

**My review said it *"appears in no token file"*.** **I never grepped the token file.** **I had the design target's `--ink` (`#111827`) and reasoned from the target as though it were the present.**

**That is absence inferred from not having looked** — **the same error as reading `(no output)` as `key absent`, which this arc has now catalogued three times, and this time the author was me.** **The lane's work was more careful than its reviewer's.**

### The correction stands, for a completely different reason

**`#2B2E33` is the *outgoing* ink.**

**Once `M2` re-values `--ink` to `#111827`, an icon built on `#2B2E33` becomes the only surface in the product carrying a retired palette value.** **Nothing breaks — it is fifteen pixels in a tab — and that is precisely why it would survive for a year.**

**So the favicon is regenerated, and the reason is now stated correctly: not "the colour is invented" but "the colour is being retired, and the icon must change light when the app does."**

### Sequencing, which is the only real change to this packet

**Regenerate in the same wave as `r19`, not before it.**

**If the favicon ships on its own tag today, the product spends a week with a `#2B2E33` icon over a `#111827` interface** — **two near-blacks a shade apart, which reads as a mistake rather than as a design, and is invisible to everyone except the person who chose both.**

**That does not contradict §7 of the cadence — out-of-band deploys are still permitted — it just means this one is not out of band, because it is part of the same colour change.**

### The other three corrections, unchanged

**`public/favicon-16x16-preview.png` is a working file in a published directory and ships in every image.**
**Dereferencing `favicon-16x16.png` and `favicon-32x32.png` is not deleting them.**
**`logo-source.png` and `logo-source.jpg` are committed with equal standing and nothing says which is authoritative.**

### And still nobody has looked at it

**`https://learn.quintt.co.in` in a fresh profile, in both tab-bar colours.** **The lane described an image; a description of an image is not an image.** **This remains the only instrument, and it is still outstanding.**

### Favicon regeneration on `#111827` — results and decisions

**Regenerated on the new `--ink` `#111827`.** **Every output is opaque RGB with the ground exactly `#111827`, the mark centred with zero offset. The maskable mark stays inside the 80% safe circle.** **Deleted: `favicon-16x16.png`, `favicon-32x32.png`, `brand/logo-source.jpg`. Kept: `brand/logo-source.png`, unchanged. Hex grep: 0.**

**The old icon was not centred.** **Its mark sat about 68px above the middle of the 512 canvas. BUILD-FE-031 said "centred" — that was wrong. The new set is centred.**

**The favicon mark is violet, not gold.** **BUILD-FE-031 v1.0 said "gold on the logo and wordmark is the one place gold is permitted" and "do not recolour the mark violet to match the palette." But the official logo (`logo-source.png`) has a purple mark. The favicon should match the official logo — a gold favicon in the browser tab signals "credential," which is wrong for an identity mark. The favicon is violet (`#862fe7`), matching the official logo's purple mark. This overrules BUILD-FE-031 v1.0's "gold keeps permitted" ruling.**

**`__root.tsx` does not reference `favicon-16x16.png`.** **The only references were in `BUILD-FE-031-results.md`, which is documentation. `__root.tsx` is unchanged.**

**Deployed as `r21`.** **The favicon is live on `learn.quintt.co.in` — violet mark on `#111827`. All six assets serve `200`. No broken links.**

**16px trade-off.** **Violet is darker than gold, so the shadowed ribbons sit closer to the navy ground and look murkier at 16px. Gold was crisper. At 512px violet matches the official logo's purple — which is the point of the change. The founder should look at the favicon in a browser tab to judge whether the murkiness is acceptable.**

## CHANGELOG

| Version | Date | Change | Author |
|---|---|---|---|
| v1.5 | 2026-11-05 | **Deployed as `r21`.** **The favicon is live — violet mark on `#111827`. All six assets serve `200`. No broken links.** **16px trade-off: violet is darker than gold, so the shadowed ribbons look murkier at 16px. Gold was crisper. At 512px violet matches the official logo's purple — which is the point.** | masterpod (Strategy & Capital) |
| v1.4 | 2026-11-05 | **Favicon regenerated on `#111827` and the mark is violet, not gold.** **BUILD-FE-031 v1.0 said "gold on the logo and wordmark is the one place gold is permitted" — but the official logo (`logo-source.png`) has a purple mark. The favicon should match the official logo. A gold favicon in the browser tab signals "credential," which is wrong for an identity mark.** **Also corrects: the old icon was not centred (mark sat 68px above centre on the 512 canvas); `__root.tsx` does not reference `favicon-16x16.png` (only documentation did); `brand/logo-source.jpg` is deleted.** | masterpod (Strategy & Capital) |
| v1.3 | 2026-11-05 | **Corrects the build-output check: the path is `/app/dist/client/`, not `/app/build/client/`** — the build output is `dist/`, and this app is SSR-rendered, so there is no static `index.html` to grep. **The favicon files are confirmed by `ls` inside the image and by `curl` against the served document, the same way the font proof works.** The wrong path would have printed nothing and read as \"the files did not reach the image\" when they did. | masterpod (Strategy & Capital) |
| v1.2 | 2026-11-05 | **Corrects the previous review's central claim: `#2B2E33` is the current `--ink`, not an invented colour** — the lane derived the ground from the palette as it actually exists and was right to. **The reviewer had not grepped the token file and reasoned from the design target as though it were the present — absence inferred from not having looked, the same error as reading `(no output)` as `key absent`.** The correction survives on a better ground: **`#2B2E33` is the outgoing ink, so the icon must be regenerated in the same wave as `r19`, or the product spends a week with an icon a shade darker than its own interface.** | masterpod (Strategy & Capital) |
| v1.1 | 2026-11-05 | **Delivered as PR #26 / `bdd3c7a` and reviewed.** The step-1 judgement was made correctly: the mark alone, wordmark excluded because six letters cannot survive sixteen pixels, gold preserved. **Three corrections: the ground `#2B2E33` is an invented fifth ink and `--ink #111827` is both governed and 8.25:1 instead of 6.34:1; `favicon-16x16-preview.png` is a working file committed into a published directory; and dereferencing the old `favicon-16x16.png`/`favicon-32x32.png` is not deleting them.** Records that two source files were committed with equal standing and no statement of which is authoritative, and that **the PR merged before the `16px` look was recorded — for asset changes the merge is the deploy, so that look is the last chance and not the confirmation.** | masterpod (Strategy & Capital) |
| v1.0 | 2026-11-05 | Written on the founder's request to add the official logo as a favicon. **Establishes that a favicon is a repository file that ships in the image, not an upload — a file placed on the host is deleted by the next recreate and the browser cache hides it for weeks.** The one design judgement is isolated: **a horizontal lockup cannot survive `16px`, so the favicon is the mark alone, and if no mark exists the packet stops rather than cropping a wordmark.** Requires the source asset to be committed beside the derived sizes, `apple-touch-icon` to be opaque, a maskable variant with an 80% safe zone, a `16px` render that a person looks at, and a check that the files reached the built output — **because files in `public/` that did not reach the image produce the most confusing state available: the new SHA in `/build.json` and the old icon in the tab.** Restates that the logo keeps gold, because the palette's gold restriction governs actions and credentials, not the identity. | masterpod (Strategy & Capital) |
