# B-03 v3.5d — contrast by construction, and the transform conflict

Supersedes the monotonicity argument in v3.5c §B3. Arena 2 is right: a fixed scrim over a
moving image does not bound intermediate luminance.

## 1. Why the old argument failed

Text sits on a fixed screen rectangle. As the image translates and scales, *different pixels
slide under that rectangle*, and their luminance does not vary monotonically with scroll.
Endpoints do not bound the interior. Withdrawn.

## 2. The bound that does hold — union of overlap

Parallax travel is bounded: `translateY ±3.5%`, `scale 1.03 → 1.08` on an image overscanned to
118%. Therefore the set of image pixels that can ever appear under the type is a computable
region — roughly the type's columns across the full image height, widened by the travel. Take
the **brightest pixel in that region after the scrim**, and contrast against rice. That is a
worst case over every scroll position and every width at once, not a sample.

Measured on the current assets (desktop, type in the left 50%, `veil-l` stops .95/.86/.46/.24):

| Band | worst-case background L | rice @ 1.00 | @ .86 | @ .80 | @ .74 (shipped) | @ .66 |
|---|---|---|---|---|---|---|
| hero | 0.0965 | 6.00 | 5.30 | 5.00 | **4.70** | 4.30 ✗ |
| method | 0.0692 | 7.38 | 6.49 | 6.11 | 5.72 | 5.21 |
| limits | 0.0988 | 5.91 | 5.22 | 4.93 | **4.63** | 4.24 ✗ |

Mobile scrim (α ≥ .82 across the frame) measures 12.9–13.1 at full opacity — not the constraint.

## 3. Ruling — secondary text over an image is ≥ .80, not .74

At .74 the hero and limits bands sit at 4.63–4.70:1. That passes the letter of AA with no
margin, and the matcha grade can only lift bright pixels further. **Set secondary text over
image bands to `rgba(247,233,215,.80)` minimum** (4.93–6.11:1). Full-opacity rice is `.95+`.
`.66` and below is a FAIL wherever text sits on an image.

## 4. Verification method (paste and run)

The bound must be recomputed on the **composited** result, not the source file, once the grade
is applied. Client-side: sample the brightest pixel of the type rectangle across the scrub, at
four widths, and take the maximum — that is the same union, obtained empirically.

```python
# worst-case bound for a veil band: brightest pixel under the scrim, in the type region
from PIL import Image
def lin(v):
    v/=255
    return v/12.92 if v<=0.04045 else ((v+0.055)/1.055)**2.4
def lum(c): return 0.2126*lin(c[0])+0.7152*lin(c[1])+0.0722*lin(c[2])
RICE=(0xF7,0xE9,0xD7); SCRIM=(18,7,10); L_RICE=lum(RICE)
def interp(x,stops):
    for i in range(len(stops)-1):
        x0,a0=stops[i]; x1,a1=stops[i+1]
        if x0<=x<=x1:
            t=0 if x1==x0 else (x-x0)/(x1-x0)
            return a0+(a1-a0)*t
    return stops[-1][1]
def worst_bg(path,stops,region):
    im=Image.open(path).convert('RGB'); W,H=im.size
    im=im.crop((int(region[0]*W),0,int(region[1]*W),H)).resize((160,90))
    w=0
    for y in range(90):
        for x in range(160):
            px=im.getpixel((x,y)); fx=region[0]+(region[1]-region[0])*(x/160)
            a=interp(fx,stops)
            comp=tuple(SCRIM[i]*a+px[i]*(1-a) for i in range(3))
            w=max(w,lum(comp))
    return w
def cr_over(bgL,a): return round(((a*L_RICE+(1-a)*bgL)+0.05)/(bgL+0.05),2)
```

## 5. The transform conflict — fix by composition, not by separation

Hover elevation and the scroll scrub both want `transform` on the same element. A CSS
`:hover{transform:...}` overwrites the inline scroll transform, and vice versa. One transform,
composed from two custom properties:

```css
.card{
  --scroll-y:0px; --lift:0px; --rest:0px;
  transform: translate3d(0, calc(var(--scroll-y) + var(--rest) + var(--lift)), 0);
  transition: transform .32s cubic-bezier(.16,.84,.44,1), box-shadow .32s cubic-bezier(.16,.84,.44,1);
}
.card:hover{ --lift:-2px; }
.card.is-resting{ --rest:8px; }   /* no resting state in use; reserved */
```
JavaScript writes the property, never the transform:

```js
el.style.setProperty('--scroll-y', `${offset}px`);   // NOT el.style.transform = ...
```
Two owners, one property, no overwrite. The same pattern applies to the governance cards and
the bento cells, whose scrub is `M-bento`.

## 6. Component list — extended to fourteen

The v3.5c list covered Home. Add the four surfaces Arena 2 found missing:

| # | Component | States |
|---|---|---|
| 11 | Programme pricing card | default, hover |
| 12 | Programme / Academy module card | default, hover |
| 13 | Header bar and mega-menu panel | default, open |
| 14 | Footer panel | default |

Same pass test: tokens only, `background`/`border`/`radius` declared, hover changes border,
shadow or transform only.

## 7. Uppercase — classify declarations, not strings

Six CSS declarations govern more strings than six. That is expected and not a gap: **the
decision is per declaration**, and every string the declaration touches inherits it.

| Declaration | Decision |
|---|---|
| `text-transform:uppercase` on a status/label class | remove; string already sentence case in content |
| `text-transform:uppercase` on an eyebrow class | delete the class and every element using it |
| `letter-spacing` ≥ .12em combined with small caps | remove the tracking even if the transform stays |
| any remaining declaration | report and justify; abbreviations may keep caps without tracking |

Report the six as `file:line | selector | strings affected (count) | decision`. A declaration
with no affected strings is deleted anyway.

## 8. Closing v3.5
1. Elevation applied to all fourteen, inventory attached.
2. Contrast bound reported per band at four widths, with the `.80` floor implemented.
3. Six declarations ruled and acted on.
4. Transform composition implemented (grep proves no `style.transform` writes on card elements).
5. Commits per item, pushed. PR open.
