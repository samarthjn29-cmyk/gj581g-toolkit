import json, urllib.request, urllib.parse, time, sys
UA={"User-Agent":"colour-study-script/1.0"}
def get(u): return json.load(urllib.request.urlopen(urllib.request.Request(u,headers=UA),timeout=30))
res={}
for q in sys.argv[1:]:
    ids=get(f"https://collectionapi.metmuseum.org/public/collection/v1.1/search?q={urllib.parse.quote(q)}&hasImages=true&limit=25").get("objectIDs") or []
    hits=[]
    for i in ids[:25]:
        try: o=get(f"https://collectionapi.metmuseum.org/public/collection/v1/objects/{i}")
        except Exception as e: continue
        if q.split()[-1].lower() in (o.get("artistDisplayName") or "").lower() and (o.get("primaryImageSmall") or o.get("primaryImage")):
            hits.append({k:o.get(k) for k in ["objectID","title","artistDisplayName","objectDate","medium","isPublicDomain","primaryImageSmall","primaryImage"]})
        time.sleep(0.2)
    res[q]=hits; print(q,len(hits),[(h["title"][:28],(h["medium"] or "")[:25],h["isPublicDomain"]) for h in hits[:10]])
json.dump(res,open("/home/claude/study/met_hits.json","w"),indent=1)
