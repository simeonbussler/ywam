import sys,json,re,urllib.request,urllib.parse
from concurrent.futures import ThreadPoolExecutor
def search(q):
    u="https://www.youtube.com/results?hl=de&gl=DE&search_query="+urllib.parse.quote(q)
    h=urllib.request.urlopen(urllib.request.Request(u,headers={"User-Agent":"Mozilla/5.0","Accept-Language":"de-DE,de","Cookie":"SOCS=CAI; CONSENT=YES+1"}),timeout=30).read().decode()
    d=json.loads(re.search(r"var ytInitialData = (\{.*?\});</script>",h,re.S).group(1))
    out=[]
    def walk(o):
        if isinstance(o,dict):
            v=o.get("videoRenderer")
            if v:
                out.append((v["videoId"],"".join(r["text"] for r in v["title"]["runs"]),v.get("ownerText",{}).get("runs",[{}])[0].get("text",""),v.get("viewCountText",{}).get("simpleText",""),v.get("lengthText",{}).get("simpleText","")))
            for x in o.values(): walk(x)
        elif isinstance(o,list):
            for x in o: walk(x)
    walk(d);return out
if __name__=="__main__":
    with ThreadPoolExecutor(5) as ex:
        for q,r in zip(sys.argv[1:],ex.map(search,sys.argv[1:])):
            print("##",q)
            for x in r[:8]: print(" | ".join(x))
