#!/usr/bin/env python3
"""verify_pack.py — manifest gates G1-G7 + composition/minutes recount (B1 / N-593).
Run from repo root: python3 03_Verticals/03_MindFleet-Academy-Platform/07_Programmes/02_Forward-Deployed-Engineer-Programme/04_Learner-Pack/tools/verify_pack.py
Exit 0 = all gates green; prints one line per gate with evidence."""
import re, glob, os, sys, hashlib

CANON="03_Verticals/03_MindFleet-Academy-Platform/07_Programmes/02_Forward-Deployed-Engineer-Programme/01_Canon"
PACK ="03_Verticals/03_MindFleet-Academy-Platform/07_Programmes/02_Forward-Deployed-Engineer-Programme/04_Learner-Pack"
BP   ="03_Verticals/03_MindFleet-Academy-Platform/07_Programmes/02_Forward-Deployed-Engineer-Programme/FDE-Programme-Blueprint-v1.0.md"
fails=[]
def gate(name, ok, ev): print(f'{"PASS" if ok else "FAIL"}  {name}: {ev}');  (ok or fails.append(name))

canon={os.path.basename(p)[:6]: p for p in glob.glob(CANON+"/*/*.md")}
recs ={os.path.basename(p)[:6]: p for p in glob.glob(PACK+"/*/*.pack.md")}
gate("G1 36/36 files", len(recs)==36 and set(recs)==set(canon), f"canon={len(canon)} pack={len(recs)} symmetric-diff={sorted(set(recs)^set(canon))}")

segs_ok=True; match_ok=True; leak_ok=True; layers={"A":0,"B":0,"C":0}; minutes=0; fm_sha={}; lc_sha={}
f412=False
for cid,p in sorted(recs.items()):
    t=open(p,encoding="utf-8").read()
    fm=t.split("---",2)[1]; body=t.split("---",2)[2]
    st=re.findall(r'\{type: (\w+),\s*title: "([^"]+)"',fm)
    for ty,ti in st:
        if len(re.findall(rf'^## {re.escape(ti)}\s*$',body,re.M))!=1: segs_ok=False; print("   G3 defect:",cid,ti)
    act_t=[ti for ty,ti in st if ty=="activity"][0]
    mt=re.search(r'match_title: "(.*?)"',fm).group(1)
    if mt!=act_t: match_ok=False; print("   G4 defect:",cid,mt,"!=",act_t)
    for bad in ("/home/","03_Verticals","[["):
        if bad in body: leak_ok=False; print("   G5 defect:",cid,bad)
    layers[re.search(r'^layer:\s*(\w)',fm,re.M).group(1)]+=1
    minutes+=int(re.search(r'^total_minutes:\s*(\d+)',fm,re.M).group(1))
    fm_sha[cid]=hashlib.sha256(("---"+fm+"---\n").encode()).hexdigest()[:16]  # basis: exact emitter bytes ---\n<fields>---\n
    lc_sha[cid]=hashlib.sha256(body.lstrip("\n").encode()).hexdigest()[:16]  # basis: learner_content bytes, no leading blank
    if cid=="F4.1.2": f412="sandbox_required: pyodide" in fm
gate("G3 segment-heading binding", segs_ok, "every segments[] title binds exactly one ## heading in all 36")
gate("G4 match_title parity", match_ok, "self_paced_activities[0].match_title == Lab heading in all 36")
gate("G5 no leaks", leak_ok, "no /home/, 03_Verticals, [[ in any learner_content")
gate("G6 F4.1.2 sandbox", f412, "F4.1.2 record carries sandbox_required: pyodide (canon patched per packet D7b)")

bpslugs=set(re.findall(r'`(F\d\.\d\.\d_[A-Za-z0-9\-]+)`',open(BP,encoding="utf-8").read()))
packslugs=set(os.path.basename(p)[:-8] for p in recs.values())
gate("G7 blueprint slug parity", bpslugs==packslugs, f"blueprint={len(bpslugs)} pack={len(packslugs)} diff={sorted(bpslugs^packslugs)}")

gate("composition", layers=={"A":18,"B":2,"C":16}, f"A/B/C = {layers['A']}/{layers['B']}/{layers['C']} (50/6/44, moat floor C>=35%)")
gate("minutes", minutes==7200, f"total_minutes sum = {minutes} (120 h)")

out="\n".join(f"{cid}  lc:{lc_sha[cid]}  fm:{fm_sha[cid]}" for cid in sorted(recs))
open("/tmp/pack_hashes_final.txt","w").write(out+"\n")
print("hash table written: /tmp/pack_hashes_final.txt")
sys.exit(1 if fails else 0)
