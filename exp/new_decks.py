import json
C={c['id']:c for c in json.load(open('/home/claude/hobbit-vault/src/data/cards.json'))}
F=json.load(open('/tmp/free2.json'));free=F['free'];ids=F['ids']
D={
'N1 Borg WB':("Command Subadjunct:2,Vexing Drone,Assembly Specialist,Free Borg Revolutionaries:4,DOT-7 Repair Squad:2,Emergency Medical Hologram,Rutherford, Upgraded Ensign,Command Decision,Shields Up!,Malfunctioning Holodeck,Test of Conviction,Collation Trimatrix,Relentless Drednok,Tenacious Drone,Collective Drone,Organic Avulsion Unit:2,Automated Warfare System,Assault Drone,Hive Mind Coprocessor,Rogue Artificial Intelligence,Eject the Warp Core,Impossible Choice,In the Pale Moonlight,Cybernetic Specialist,Tricorder,Combadge,Type-2 Phaser,Kurn, Son of Mogh,Blastoneuron,Tea, Earl Grey, Hot,Armus, Skin of Evil,Cardassia Prime:2,Federation Outpost",dict(Plains=10,Swamp=10)),
'N2 Klingons BR':("General Chang, Cold Warrior:2,Battle-Scarred Survivalist,Kurn, Son of Mogh,D'Ghor Bloodletter,The Duras Sisters,Munitions Enthusiast:2,Dahar Master:2,Cha'DIch Investigator:2,Boarding Action,Transporter Malfunction:2,Plasma Cascade:2,Encounter the Unknown,Planetary Bombardment,Impossible Choice,Eject the Warp Core,Tal Shiar Analyst,Fugitive Listener:2,Tenacious Drone,Starfleet Security,Cantankerous Captain,Sarcophagus, Ship of the Dead,Tal Shiar Operative,Silicate Surveyor,Horta,Vengeance Mission,In the Pale Moonlight,Rogue Artificial Intelligence,Savvy Profiteer:2,Armus, Skin of Evil,Qo'noS,Quark's Bar",dict(Mountain=10,Swamp=11)),
'N3 Mix WB':("Front Porch Sentries:2,Moonrise Cleric:2,Karai, Future of the Foot:2,Koya, Death from Above:2,Raven Eagle,Azog, Moria's Ruin:2,Kurn, Son of Mogh,Shark Shredder, Killer Clone:3,Head of the Hunt:2,Lord Dregg, Insect Invader,South Wind Avatar,Thalia, the Survivor,Saheeli, Consul of Oversight,The Fire Nation Drill,Death in the Family:4,Bilbo's Deadly Slice:3,Heartless Act,Epic Downfall,Erode,End of the Hunt,Umezawa's Jitte,Sword of Sinew and Steel,The Arkenstone,Moment of Reckoning,Foot Headquarters:4,Misty Palms Oasis:2",dict(Plains=7,Swamp=10)),
'N4 Mix BR':("Front Porch Sentries:2,Tokka & Rahzar, Terrible Twos,The Duras Sisters,The Infamous Cruelclaw:2,Azog, Moria's Ruin:2,Kurn, Son of Mogh,Raven Eagle,The Master of Lake-town:3,Shark Shredder, Killer Clone:3,Head of the Hunt:2,Bolg of the North:2,Smaug, Wicked Worm:2,Cruel Administrator,The Fire Nation Drill,Death in the Family:4,Bilbo's Deadly Slice:3,Heartless Act,Epic Downfall,End of the Hunt,Umezawa's Jitte,Sword of Sinew and Steel,The Arkenstone,Qo'noS,Boiling Rock Prison:2,Stingerquill Annex,Quark's Bar",dict(Mountain=7,Swamp=11)),
'N5 Mix BG':("Front Porch Sentries:2,Keen-Eyed Curator,Sméagol, Helpful Guide,Azog, Moria's Ruin:2,Kurn, Son of Mogh,Shark Shredder, Killer Clone:3,Head of the Hunt:2,South Wind Avatar,Hapatra, the Desert Fang,Putrid Pals:4,Large Bear:3,Tom, Bert, and William,The Chief Warg:2,Death in the Family:4,Bilbo's Deadly Slice:2,Heartless Act,Epic Downfall,Tainted Treats:3,Umezawa's Jitte,The Arkenstone,Deathcap Glade,Ferenginar,Illegitimate Business:2",dict(Forest=8,Swamp=11)),
}
names=sorted(free,key=len,reverse=True)
def parse(s):
    out={};s=s.strip()
    while s:
        for n in names:
            if s.startswith(n) and (len(s)==len(n) or s[len(n)] in ',:'): break
        else: raise Exception('not free: '+s[:50])
        s=s[len(n):];q=1
        if s.startswith(':'): q=int(s[1]);s=s[2:]
        out[n]=q;s=s[1:] if s.startswith(',') else s
    return out
for d,(txt,b) in D.items():
    m=parse(txt)
    for n,q in m.items():
        assert free[n]>=q,(d,n,q,free[n])
        if not C[ids[n][0]]['text']: print('NO TEXT',n)
    nl=sum(q for n,q in m.items() if 'Land' not in C[ids[n][0]]['types']);t=sum(m.values())+sum(b.values())
    print(d,'nonland',nl,'total',t);assert t==60
    open(f'decks/{d}.dck','w').write(f'[metadata]\nName={d}\n[Main]\n'+''.join(f"{q} {n}|{C[ids[n][0]]['set']}\n" for n,q in m.items())+''.join(f'{q} {n}|HOB\n' for n,q in b.items()))
