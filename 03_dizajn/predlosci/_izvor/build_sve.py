"""Jedna skripta za sve predloške (F3, integracija).
Pokretanje (iz bilo kojeg direktorija):  python3 -I -B build_sve.py
Gradi redom: build.py (naslovnica, usluga OJN, publika Gradovi i općine, Građani, vodič, komponente.html),
build_2a.py (Javne ustanove, reference, studija slučaja, projekti, projekt, novosti, vijest),
build_2b.py (dokumenti, kontakt, alati, PITAI, javni pozivi, pretraga, pretraga-prazno, 404, EN naslovnica, izjava),
zatim predlosci/index.html (pregled, za naručitelja). Mijenja se izvor (*.tpl.html i build*.py), ne gotov HTML.
Zajedničko (zaglavlje, podnožje, ikone, obrada filtara i ćelija) je u build.py."""
import os, runpy, sys
D = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, D)
sys.dont_write_bytecode = True
for name in ('build.py', 'build_2a.py', 'build_2b.py', 'build_index.py'):
    print('==', name)
    runpy.run_path(os.path.join(D, name), run_name='__main__')
