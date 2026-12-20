"""Write decks/CUR <Deck>.dck from hobbit-vault's decks.json: python3 scripts/cur.py ../hobbit-vault"""
import json, sys, collections
V = sys.argv[1] if len(sys.argv) > 1 else '../hobbit-vault'
cards = {c['id']: c for c in json.load(open(f'{V}/src/data/cards.json', encoding='utf-8'))}
IN_LTR = {'Flowering of the White Tree', 'Andúril, Flame of the West', 'Smite the Deathless', 'You Cannot Pass!'}
for d in json.load(open(f'{V}/src/data/decks.json', encoding='utf-8')):
    n = collections.Counter()
    for e in d['main']:
        c = cards[e['card']]; s = c['set']
        if s == 'HOC' and c['name'] in IN_LTR: s = 'LTR'
        n[(c['name'], s)] += e['qty']
    land = 'BLB' if d['short'] in ('Rabbits', 'Otters') else 'TLA' if d['short'] == 'Allies' else 'HOB'
    for b, q in (d.get('basics') or {}).items(): n[(b, land)] += q
    assert sum(n.values()) == 60, (d['short'], sum(n.values()))
    name = f"CUR {d['short']}"
    open(f'decks/{name}.dck', 'w', encoding='utf-8').write(f'[metadata]\nName={name}\n[Main]\n' + ''.join(f'{q} {k}|{s}\n' for (k, s), q in sorted(n.items())))
    print(name)
