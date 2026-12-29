#!/usr/bin/env python3
import csv, io, json, os, urllib.request, datetime
def fetch(sym):
    url=f"https://stooq.com/q/d/l/?s={sym.lower()}.us&i=d"
    req=urllib.request.Request(url,headers={"User-Agent":"Mozilla/5.0"})
    txt=urllib.request.urlopen(req,timeout=30).read().decode()
    rows=list(csv.DictReader(io.StringIO(txt)))
    return [float(r["Close"]) for r in rows if r.get("Close") not in (None,"","N/D")]
out={}
for sym in ["QQQ","NVDA","SPY"]:
    try:
        c=fetch(sym)
    except Exception as e:
        out[sym+"_error"]=str(e)[:200]; continue
    if len(c)<=60:
        out[sym+"_error"]=f"empty_or_short_data bars={len(c)}"; continue
    for h in (5,20,60):
        fwd=[c[i+h]/c[i]-1 for i in range(len(c)-h)]
        if not fwd: continue
        out[f"{sym}_{h}d"]={"n":len(fwd),"win_rate":round(sum(1 for x in fwd if x>0)/len(fwd),4),"median":round(sorted(fwd)[len(fwd)//2],4)}
    out[sym+"_last"]={"bars":len(c),"last_close":c[-1]}
os.makedirs("out",exist_ok=True)
json.dump({"checked_utc":datetime.datetime.now(datetime.timezone.utc).isoformat(),"baseline":out},open("out/public_backtest.json","w"),indent=2)
print(json.dumps(out,indent=2))
