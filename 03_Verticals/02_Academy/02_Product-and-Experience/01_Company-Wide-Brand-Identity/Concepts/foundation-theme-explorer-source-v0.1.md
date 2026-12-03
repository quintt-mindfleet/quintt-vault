---
title: "Quintuple — Theme Explorer Specimen Source"
type: vertical-kb
status: draft
version: v0.1
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
agent_scope: internal-exclude
related: ["[[quintuple-visual-foundation-batch-review-v0.1]]"]
tags: [quintuple, brand, design-specimen, draft]
---

# Local theme explorer specimen — source

The repository excludes `.html` files, so this optional local design specimen is preserved as vault-native Markdown. To use it, copy the complete code block into a local file named `foundation-theme-explorer-study.html` and open that file in a browser. It runs without a backend, network dependency or saved settings. It is a **draft visual comparison**, not product code, a production asset, an approved final theme treatment or an accessibility audit. The Founder subsequently approved the [[academy-connected-organisation-platform-experience-v0.1|discussed starting context-to-theme direction]], not this specimen. The first and second treatments use the selected palette reference values; the platform treatment is a quieter proposed use of the first, not a new approved palette. The action control in the preview is deliberately non-functional.

```html
<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Quintuple — theme explorer design study</title>
<style>
:root{color-scheme:light;--page:#F6E4CD;--ink:#243518;--accent:#EB4418;--accent-ink:#000000;--surface:#fffaf3;--rule:#8b8b79;--decor-opacity:.18}
*{box-sizing:border-box}body{margin:0;color:var(--ink);background:var(--page);font-family:"Atkinson Hyperlegible Next",Arial,sans-serif;line-height:1.5}button,select,input{font:inherit}button,select{cursor:pointer}button:focus-visible,select:focus-visible,input:focus-visible{outline:3px solid #000;outline-offset:3px}header{padding:1rem clamp(1rem,5vw,4.5rem);border-bottom:1px solid var(--rule);display:flex;justify-content:space-between;gap:1rem;align-items:center;flex-wrap:wrap}header strong{letter-spacing:.08em;font-size:.95rem}.tag{font-size:.875rem}.wrap{max-width:1080px;margin:auto;padding:2rem clamp(1rem,4vw,2.5rem) 4rem}.toolbar{border:1px solid var(--rule);border-radius:1rem;padding:1.2rem;background:var(--surface);display:flex;flex-wrap:wrap;gap:1rem;align-items:end}.field{display:grid;gap:.3rem;font-weight:700}.field select{border:1px solid var(--ink);border-radius:.4rem;background:#fff;color:#111;padding:.65rem}.field input{width:5rem;height:2.85rem;padding:.2rem;border:1px solid var(--ink);border-radius:.4rem;background:#fff}.reset{background:#fff;color:#111;border:1px solid var(--ink);border-radius:.4rem;padding:.65rem 1rem}.feedback{margin:.75rem 0 0;font-size:.94rem}.feedback strong{font-weight:700}.notice{margin:1rem 0;color:var(--ink);font-size:.94rem}.stage{position:relative;isolation:isolate;overflow:hidden;padding:clamp(1.25rem,3vw,2rem);border:1px solid var(--rule);border-radius:1.2rem;background:var(--surface)}.stage::before,.stage::after{content:"";position:absolute;z-index:-1;width:18rem;height:31rem;border:2.2rem solid var(--ink);border-radius:50%;opacity:var(--decor-opacity);transform:rotate(42deg);pointer-events:none}.stage::before{left:-15rem;top:5rem}.stage::after{right:-15rem;bottom:-12rem;border-color:var(--accent)}.crumb{font-size:.88rem;margin:0 0 .6rem}h1,h2,h3,h4{font-family:"Bricolage Grotesque",Arial,sans-serif;line-height:1.15}h1,.stage h2{font-size:clamp(2.3rem,5vw,3.6rem);margin:.2rem 0}.intro{font-size:1.13rem;margin:.3rem 0 1.7rem}.panel{border:1px solid var(--rule);border-radius:.85rem;padding:1.2rem;background:var(--surface)}.panel h3{font-size:1.05rem;margin:0 0 1rem}.cards{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:1rem}.card{border:1px solid var(--rule);border-radius:.65rem;padding:1.1rem;min-height:8.5rem;display:flex;flex-direction:column;align-items:flex-start;justify-content:space-between;background:var(--surface)}.card h4{font-size:1.16rem;margin:0}.card span{text-decoration:underline;text-underline-offset:.18rem}.primary{display:inline-block;background:var(--accent);color:var(--accent-ink);border:2px solid var(--ink);border-radius:.45rem;padding:.6rem 1.1rem;font-weight:700;margin-top:1.1rem}.context{border-left:3px solid var(--ink);padding-left:.8rem;font-size:.94rem;margin:1.3rem 0 0}.foot{font-size:.9rem;margin-top:1.2rem}.foot code{font-family:monospace}.visually-muted{opacity:.9}@media(max-width:640px){.cards{grid-template-columns:1fr}.card{min-height:6.5rem}header{align-items:flex-start}.wrap{padding-top:1.25rem}}
</style>
</head>
<body>
<header><strong>QUINTUPLE ACADEMY</strong><span class="tag">Local design specimen · no account or service</span></header>
<main class="wrap">
<h1>Theme explorer</h1>
<p>Compare the same illustrative layout with different palette treatments. Changes are temporary and affect this specimen only.</p>
<section class="toolbar" aria-label="Theme comparison controls">
<label class="field" for="theme">Palette treatment <select id="theme"><option value="primary">Primary — green / cream / vermilion</option><option value="secondary">Secondary — plum / rice / matcha</option><option value="platform">Platform idea — restrained primary</option></select></label>
<label class="field" for="accent">Try an accent <input type="color" id="accent" value="#eb4418"></label>
<button class="reset" type="button" id="reset">Reset accent</button>
</section>
<p id="feedback" class="feedback" aria-live="polite"></p>
<p class="notice">The contrast readout checks only two solid colour pairs, not accessibility of the page. The specimen selects black or white for the accent-button label. Other text, focus, boundaries, graphics and real rendered states require separate testing. Proposed context mapping and custom accents are not approved policies.</p>
<section class="stage" aria-label="Illustrative shared workspace preview">
<p class="crumb">Home &rsaquo; Workspace</p><h2>Your workspace</h2><p class="intro">Explore your available destinations.</p>
<div class="panel"><h3>One Quintuple experience</h3><div class="cards"><article class="card"><h4>Learning</h4><span>Explore</span></article><article class="card"><h4>Support</h4><span>Explore</span></article><article class="card"><h4>Account &amp; Trust</h4><span>Explore</span></article></div></div>
<div class="primary">Continue · example</div><p class="context"><strong>Your context</strong><br>Illustrative example</p>
</section>
<p class="foot"><strong>Design only.</strong> Destination labels and the Continue example are not working controls; no account data is used. Font names fall back to installed fonts because no font files are included. Backdrops here are simple CSS shapes, not the generated concept imagery or a final logo. No theme selection is saved. Open this file in a browser; JavaScript is needed to change the preview and calculate ratios.</p>
</main>
<script>
(function(){
'use strict';
const palettes={primary:{page:'#F6E4CD',ink:'#243518',accent:'#EB4418',surface:'#FFFAF3',rule:'#8B8B79',decor:'.18'},secondary:{page:'#F7E9D7',ink:'#3D1219',accent:'#95CA41',surface:'#FFFAF5',rule:'#937F7A',decor:'.18'},platform:{page:'#F6E4CD',ink:'#243518',accent:'#EB4418',surface:'#FFFAF3',rule:'#8B8B79',decor:'.07'}};
const theme=document.getElementById('theme'),accent=document.getElementById('accent'),feedback=document.getElementById('feedback'),root=document.documentElement;
function lum(hex){const rgb=[1,3,5].map(i=>parseInt(hex.slice(i,i+2),16)/255).map(x=>x<=0.04045?x/12.92:Math.pow((x+0.055)/1.055,2.4));return 0.2126*rgb[0]+0.7152*rgb[1]+0.0722*rgb[2]}
function ratio(a,b){const x=lum(a),y=lum(b);return (Math.max(x,y)+.05)/(Math.min(x,y)+.05)}
function render(){const p=palettes[theme.value],a=accent.value,black=ratio(a,'#000000'),white=ratio(a,'#FFFFFF'),on=black>=white?'#000000':'#FFFFFF',fill=ratio(a,on),page=ratio(a,p.page);for(const [key,value] of Object.entries({page:p.page,ink:p.ink,accent:a,'accent-ink':on,surface:p.surface,rule:p.rule,'decor-opacity':p.decor}))root.style.setProperty('--'+key,value);feedback.textContent='Accent '+a.toUpperCase()+' on page: '+page.toFixed(2)+':1'+(page>=4.5?' (normal-text threshold met for this pair).':' (below the normal-text threshold).')+' Button label '+on+' on accent: '+fill.toFixed(2)+':1'+(fill>=4.5?' (threshold met for this pair).':' (below the normal-text threshold).')}
function setTheme(){accent.value=palettes[theme.value].accent;render()}
theme.addEventListener('change',setTheme);accent.addEventListener('input',render);document.getElementById('reset').addEventListener('click',setTheme);setTheme();
})();
</script>
</body>
</html>
```

## Change log

| Revision | Change | Decision / status |
|---|---|---|
| 0.1 | Preserved the self-contained local visual comparison specimen as Markdown source in accordance with the vault's `.html` exclusion. | Founder requested batch exploration; at that time the specimen and proposed mappings awaited review. No product implementation approved. |
| Theme-status clarification | Clarified the later approved starting context-to-theme direction without approving this specimen. | Final treatments and product implementation remain separate. |
