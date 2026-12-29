#!/usr/bin/env python3
import hashlib, json, urllib.request, datetime, os
UA={"User-Agent":"Mozilla/5.0 (public-data-health-check; contact via github repo)"}
today=datetime.date.today()
targets=[]
for i in range(1,6):
    d=(today-datetime.timedelta(days=i)).strftime("%Y%m%d")
    targets.append((f"FINRA-RegSHO-{d}",f"https://cdn.finra.org/equity/regsho/daily/CNMSshvol{d}.txt"))
targets += [
 ("SEC-EDGAR-submissions-NVDA","https://data.sec.gov/submissions/CIK0001045810.json"),
 ("OCC-daily-open-interest","https://www.theocc.com/market-data/market-data-reports/volume-and-open-interest/daily-open-interest"),
 ("ICI-combined-flows-page","https://www.ici.org/research/stats/combined_flows"),
 ("ICI-flows-xls-2026","https://www.ici.org/sites/default/files/2026-01/combined_flows_data_2026.xls"),
]
out=[]
for name,url in targets:
    try:
        req=urllib.request.Request(url,headers=UA)
        with urllib.request.urlopen(req,timeout=30) as r:
            body=r.read(2_000_000)
            out.append({"name":name,"url":url,"status":r.status,"bytes":len(body),"sha256_head":hashlib.sha256(body).hexdigest()[:16],"content_type":r.headers.get("Content-Type","")})
    except Exception as e:
        out.append({"name":name,"url":url,"error":str(e)[:200]})
os.makedirs("out",exist_ok=True)
json.dump({"checked_utc":datetime.datetime.utcnow().isoformat()+"Z","results":out},open("out/public_health.json","w"),indent=2,ensure_ascii=False)
for r in out: print(r)
