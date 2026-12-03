#!/usr/bin/env python3
"""Build spellsets/spells.json from EverQuest Legends' spells_us.txt.

Usage:  python3 tools/build_spells.py "D:/EverQuest Legends/spells_us.txt"

Keeps only entries a spellcasting class can memorise: at least one of the 12
casting classes has a level below 254, and column 99 (the combat-ability flag:
Rogue poisons, Disrupting Shot, Skull Bash...) is 0.
Each record is [id, name, levels, icon]; levels lists the 12 casting classes in
the order of "classes", blank where that class can't use the spell; icon is the
index into Spells01.tga... (36 icons of 40x40 per sheet).
"""
import json, os, sys, datetime
CL = 'WAR CLR PAL RNG SHD DRU MNK BRD ROG SHM NEC WIZ MAG ENC BST BER'.split()
CS = [c for c in CL if c not in ('WAR', 'MNK', 'ROG', 'BER')]
src = sys.argv[1] if len(sys.argv) > 1 else 'spells_us.txt'
out = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'spells.json')
rows = []
with open(src, encoding='latin1') as f:
    for line in f:
        p = line.rstrip('\r\n').split('^')
        if len(p) < 100 or not p[0].isdigit() or p[99] not in ('', '0'):
            continue
        lv = dict(zip(CL, p[36:52]))
        keep = [lv[c] if lv[c].isdigit() and int(lv[c]) < 254 else '' for c in CS]
        if not any(keep):
            continue
        rows.append([int(p[0]), p[1], ','.join(keep), int(p[76]) if p[76].lstrip('-').isdigit() else 0])
stamp = datetime.date.fromtimestamp(os.path.getmtime(src)).isoformat()
with open(out, 'w', encoding='utf-8') as f:
    f.write('{"v":1,"updated":"%s","classes":%s,"spells":[\n' % (stamp, json.dumps(CS)))
    f.write(',\n'.join(json.dumps(r, ensure_ascii=False, separators=(',', ':')) for r in rows))
    f.write('\n]}\n')
print(len(rows), 'spells ->', os.path.normpath(out), '(data from', stamp + ')')
