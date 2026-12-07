import json, sys, urllib.request, urllib.parse, time
UA={"User-Agent":"colour-study-script/1.0"}
def get(u):
    return json.load(urllib.request.urlopen(urllib.request.Request(u,headers=UA),timeout=30))
groups = {"Hiroshige":"Utagawa Hiroshige","Hokusai":"Katsushika Hokusai","Andrews":"Sybil Andrews","Power":"Cyril Edward Power",
          "Flight":"Claude Flight","Tschudi":"Lill Tschudi","Bawden":"Edward Bawden","Ravilious":"Eric Ravilious","Hall":"Ethel Spowers"}
out={}
for k,a in groups.items():
    q=urllib.parse.quote(a)
    u=f"https://api.artic.edu/api/v1/artworks/search?q={q}&limit=40&fields=id,title,artist_title,image_id,is_public_domain,date_display,medium_display,classification_title"
    d=get(u)["data"]
    hits=[x for x in d if x.get("image_id") and x.get("artist_title") and a.split()[-1].lower() in x["artist_title"].lower()]
    out[k]=hits
    print(k,len(hits),[ (x["title"][:30],x["medium_display"][:40] if x.get("medium_display") else "") for x in hits[:8]])
    time.sleep(1)
json.dump(out,open("/home/claude/study/aic_hits.json","w"),indent=1)
