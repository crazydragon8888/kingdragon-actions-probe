#!/usr/bin/env python3
import ftplib, hashlib, io, json, os, datetime
WATCH={"NVDA","QQQ","GME","TSLA","AMD","GOOGL","INTC","SPY","AAPL","MSFT","META","AMZN"}
os.makedirs("out",exist_ok=True)
res={"checked_utc":datetime.datetime.now(datetime.timezone.utc).isoformat()}
try:
    buf=io.BytesIO()
    ftp=ftplib.FTP("ftp2.interactivebrokers.com",timeout=60)
    ftp.login("shortstock","")
    ftp.retrbinary("RETR usa.txt",buf.write); ftp.quit()
    data=buf.getvalue(); lines=data.decode("utf-8","ignore").splitlines()
    hits=[l for l in lines if l.split("|")[0].strip() in WATCH or l.split(",")[0].strip() in WATCH]
    res.update(bytes=len(data),lines=len(lines),sha256=hashlib.sha256(data).hexdigest(),header=lines[:3],watch_hits=hits[:50])
except Exception as e:
    res["error"]=str(e)[:300]
json.dump(res,open("out/borrow_fee_ftp.json","w"),indent=2,ensure_ascii=False)
print(json.dumps(res,indent=2,ensure_ascii=False)[:3000])
