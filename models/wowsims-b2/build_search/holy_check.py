import bsearch as B
from concurrent.futures import ThreadPoolExecutor
X={"live old HB1":("beta","50325115202121251-5-0503"),"live new":("beta","50320215012101251-50012-2530")}
X={"live old HB1":("beta","50325115202121251-5-0503"),"live new":("beta","50320215012101251-50012-05230000200"),"prop old HB2":("prop","50320115202101251-50122000000000002-0503"),"prop new":("prop","50320215012101251-50122000000000002-0503")}
jobs=[]
for n,(m,c) in X.items():
    b=B.decode(c,m); print(n,c,B.valid(b,m),sum(b.values()),{k:v for k,v in b.items() if v})
    for d,t,a in [(1,60,"pace_nolv"),(1,600,"eff"),(9,60,"pace_nolv"),(9,300,"hps_nolv"),(9,600,"hps_nolv")]: jobs.append((n,b,m,d,t,a))
b=B.decode(X["live old HB1"][1],"beta")
for bl in (2,0):
    for t,a in [(60,"pace_nolv_rnd"),(300,"hps_nolv_rnd"),(600,"hps_nolv_rnd")]: jobs.append((f"HS random, Boundless {bl}",dict(b,bl=bl),"beta",9,t,a))
with ThreadPoolExecutor(4) as ex: R=list(ex.map(lambda j:B.run_holy_one(*j[1:],3000),jobs))
for j,r in zip(jobs,R): print(f"{j[0]:26s} targets={j[3]} dur={j[4]} {j[5]} hps={r['hps']:.1f} hpm={r['hpm']}")
