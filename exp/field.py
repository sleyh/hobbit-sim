import json,collections,sys
d=json.load(open('results/latest.json'))
OPP={'4':['Friend Black-Green (Witherbloom)','Opp BG-B Aggro Pests','Friend Black-Red (Lorwyn Goblins)','Opp BR-B Goblin Burn']}
G=int(sys.argv[1]); pref=sys.argv[2:]
opp=OPP['4']
r=collections.defaultdict(dict)
for m in d['matchups']:
  if G*0.6<=m['games']<=G and m['b'] in opp and m['b'] not in r[m['a']] and any(m['a'].startswith(p) for p in pref): r[m['a']][m['b']]=(m['wins'][m['a']],m['games'])
r={a:v for a,v in r.items() if v}
for a,v in sorted(r.items(),key=lambda x:-sum(w for w,g in x[1].values())/sum(g for w,g in x[1].values())):
  W=sum(w for w,g in v.values()); N=sum(g for w,g in v.values())
  print(f"{W/N*100:5.1f}% n={N:4d} {a:28s}",' '.join(f"{v[o][0] if o in v else '--':>3}/{v[o][1] if o in v else '--'}" for o in opp))
