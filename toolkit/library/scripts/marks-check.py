#!/usr/bin/env python3
"""Every drawn mark leaves before its shot's cut (Sam, 3 Dec 2026). FAIL if an overlay mark or a CutoutRig object mark has
no offSec, or offSec later than the shot's length (Sam 3 Dec 2026: marks may leave with the cut, never carry past it). usage: marks-check.py ACT.json"""
import sys,json
d=json.load(open(sys.argv[1])); bad=0
for b in d['beats']:
    L=b['end']-b['start']; ms=list((b.get('overlay') or {}).get('marks',[]))
    for o in (b.get('props') or {}).get('objects',[]): ms+=o.get('marks',[])
    for m in ms:
        off=m.get('offSec')
        if off is None or off>L+1e-6: bad+=1; print(f"FAIL {b['id']} {m.get('kind')} at {m.get('at')} offSec={off} shot={L:.2f}")
print(f"{bad} marks that may carry into the next shot"); sys.exit(1 if bad else 0)
