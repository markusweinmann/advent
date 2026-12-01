"""Prüft die Adventskalender vor jedem Push: Keine Überschrift darf die Lösung oder Pointe verraten.

Aufruf: python3 pruefen.py   (Exit 1 bei einem Treffer)
"""
import json, re, sys, glob

STOP = {'ein','eine','einen','der','die','das','den','dem','des','und','oder','weil','sie','es','er','du','ist',
        'sind','auf','zu','zum','im','in','mit','von','nicht','kann','können','man','so','schon','gar','nämlich',
        'beim','bei','bis','am','an','aus','als','wie','was','wer','dann','noch','mehr','also','hat','haben',
        'dich','dir','ich','mich','mir','auch','zurück','weiter','wird'}

def woerter(t):
    # Wortstämme ab 4 Buchstaben, damit auch »Landkarte« in »Landkarten« auffällt
    return {w[:6] for w in re.findall(r'[a-zäöüß]{4,}', t.lower()) if w not in STOP}

fehler = 0
for f in sorted(glob.glob('*.html')):
    s = open(f, encoding='utf-8').read()
    m = re.search(r'var DOORS=(\[.*?\]);\n', s)
    if not m:
        continue
    for i, d in enumerate(json.loads(m.group(1)), 1):
        if 'a' not in d:
            continue
        frage = ' '.join(d.get('p', []) + d.get('s', []))
        # Verraten = Wort steht in Überschrift und Lösung, aber nicht schon in der Frage
        treffer = (woerter(d['a']) & woerter(d['h'])) - woerter(frage)
        if treffer:
            fehler += 1
            print(f"{f} Türchen {i}: Überschrift »{d['h']}« verrät die Lösung ({', '.join(sorted(treffer))})")
print('Prüfung:', 'FEHLER' if fehler else 'ok, keine Überschrift verrät eine Lösung')
sys.exit(1 if fehler else 0)
