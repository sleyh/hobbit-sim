import json,re,sys,collections
V='/home/claude/hobbit-vault/src/data/'
C={c['id']:c for c in json.load(open(V+'cards.json'))}
P=json.load(open('/tmp/pool.json'));ids=P['ids']
def load(f):
    d=collections.OrderedDict()
    for l in open(f'decks/{f}.dck'):
        m=re.match(r'(\d+) (.+)\|(\w+)',l)
        if m: d[m[2]]=[d.get(m[2],[0])[0]+int(m[1]),m[3]]
    return d
def build(name,base,cut,add,pool,basics=None):
    d=load(base) if base else {}
    for n,q in cut.items():
        d[n][0]-=q;assert d[n][0]>=0,(name,n)
    for n,q in add.items():
        s=C[ids[n][0]]['set'] if n in ids else 'HOB';d[n]=[d.get(n,[0])[0]+q,d.get(n,[0,s])[1]]
    for n,q in (basics or {}).items(): d[n]=[q,'HOB']
    d={n:v for n,v in d.items() if v[0]}
    B={'Plains','Swamp','Mountain','Forest','Island'}
    for n,(q,s) in d.items():
        if n not in B:
            assert P[pool].get(n,0)>=q,(name,n,q,P[pool].get(n,0));assert q<=4,n
    nl=sum(q for n,(q,s) in d.items() if n not in B and 'Land' not in C[ids[n][0]]['types']);t=sum(v[0] for v in d.values())
    print(name,nl,t);assert t==60,(name,t)
    open(f'decks/{name}.dck','w').write(f'[metadata]\nName={name}\n[Main]\n'+''.join(f'{q} {n}|{s}\n' for n,(q,s) in d.items()))
def app(k):
    d=[x for x in json.load(open(V+'decks.json')) if x['id']==k][0];m=collections.Counter(d['basics'])
    for e in d['main']: m[C[e['card']]['name']]+=e['qty']
    return m
if __name__=='__main__':
    for k,f in(('wolves','CUR Wolves'),('dwarves','X H4 Eowyn+Merry')):
        a=app(k);b={n:v[0] for n,v in load(f).items()};print('app diff',k,{n:(a[n],b.get(n,0)) for n in set(a)|set(b) if a[n]!=b.get(n,0)})
    c8={"Azog, Moria's Ruin":2,'Head of the Hunt':2,'The Arkenstone':1,'The Master of Lake-town':2,'Smaug, Wicked Worm':1}
    v='N4 Mix BR'
    build('A1 Villains Big',v,c8,{'South Wind Avatar':2,'Zhao, Ruthless Admiral':2,'Slash, Reptile Rampager':1,'Combustion Man':1,'Sword of Vengeance':1,'Zuko, Exiled Prince':1},'keep')
    build('A2 Villains Fast',v,c8,{'Munitions Enthusiast':2,'Raphael, Most Attitude':2,'Transporter Malfunction':2,'Slash, Reptile Rampager':1,'Sword of Vengeance':1},'keep')
    build('A3 Villains Mix',v,c8,{'South Wind Avatar':1,'Slash, Reptile Rampager':1,'Combustion Man':1,'Shredder, Unrelenting':2,'Lord Dregg, Insect Invader':2,'Munitions Enthusiast':1},'keep')
    dw='X H4 Eowyn+Merry';x1={'Belladonna Took':1,'Rising of the Day':1,'Gandalf, Spark Starter':1,'Settle the Wreckage':1}
    a1={"Umezawa's Jitte":1,'Smaug the Magnificent':1,'Swords to Plowshares':1,'Erode':1}
    build('M1 Mega Dwarves',dw,x1,a1,'own')
    build('M2 Mega Dwarves Arken',dw,{**x1,'Balin, Loremaster':1,'Pinecone Strike':1},{**a1,'The Arkenstone':1,'Orcrist, Goblin-cleaver':1},'own')
    build('M3 Mega Wolves','CUR Wolves',{'Quarrel':4,'Duskwatch Hunter':2,'Reverent Howl':1},{"Umezawa's Jitte":1,'Go for the Throat':1,'Death in the Family':4,'Head of the Hunt':1},'own')
    build('M4 Mega WB',None,{},{'Swords to Plowshares':2,'Path to Exile':1,'Erode':1,'Go for the Throat':2,'Death in the Family':4,"Umezawa's Jitte":1,'Palace Jailer':1,'Heartless Act':1,"Azog, Moria's Ruin":2,'Shark Shredder, Killer Clone':3,'Head of the Hunt':4,'Thalia, the Survivor':1,'Saheeli, Consul of Oversight':1,'The Arkenstone':1,'Super Shredder':1,'Karai, Future of the Foot':2,'Kurn, Son of Mogh':1,'The Queen of Dale':2,'The Master of Lake-town':2,'Raven Eagle':1,'Moonrise Cleric':2,'South Wind Avatar':1,'Foot Headquarters':4,'Misty Palms Oasis':2},'own',dict(Swamp=10,Plains=7))
    build('M5 Mega BR',None,{},{'Smaug the Magnificent':3,'Smaug, Wicked Worm':3,'Smaug the Impenetrable':1,"Umezawa's Jitte":1,'Go for the Throat':2,"Bilbo's Deadly Slice":2,'Death in the Family':4,'Heartless Act':1,'Epic Downfall':1,"Azog, Moria's Ruin":2,'Head of the Hunt':3,'Shark Shredder, Killer Clone':3,'The Infamous Cruelclaw':2,'Kurn, Son of Mogh':1,'Super Shredder':1,'Tokka & Rahzar, Terrible Twos':1,'Raven Eagle':1,'The Master of Lake-town':2,'Bolg of the North':1,'The Arkenstone':1,"Dragonhawk, Fate's Tempest":1,"Qo'noS":1,'Boiling Rock Prison':2,'Stingerquill Annex':1,"Quark's Bar":1},'own',dict(Swamp=10,Mountain=8))
