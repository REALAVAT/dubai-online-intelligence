
import re
d='/tmp/x/deal-optimization/scripts/'
s=open(d+'snapshot_dealoasis.py').read()
a='todo = [u for u, _ in pairs[OFF:OFF + N]]'
assert a in s
s=s.replace(a,'todo = [l.strip() for l in open("/tmp/perfume_urls.txt") if l.strip()]')
s=s.replace('if OFF == 0: todo += [u for u in morning if u not in todo]','')
open(d+'snapshot_perfume.py','w').write(s)
b=open(d+'build_universe.py').read()
a2='older = rd(ROOT / "data/dealoasis_older_deals_2026-12-10_pm.csv")'
assert a2 in b
b=b.replace(a2,a2+'\nolder = older + rd(ROOT / "data/dealoasis_perfume_candidates.csv")')
open(d+'build_universe.py','w').write(b)
print("ok")
