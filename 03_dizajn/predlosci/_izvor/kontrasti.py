"""Izračun kontrasta (WCAG 2.x) za parove iz tokens.css. python3 -I kontrasti.py"""
def L(h):
    h=h.lstrip('#'); c=[int(h[i:i+2],16)/255 for i in (0,2,4)]
    c=[x/12.92 if x<=0.03928 else ((x+0.055)/1.055)**2.4 for x in c]
    return 0.2126*c[0]+0.7152*c[1]+0.0722*c[2]
def cr(a,b):
    a,b=L(a),L(b); return (max(a,b)+0.05)/(min(a,b)+0.05)
P=[
('#10212F','#FFFFFF','tinta: osnovni tekst','4.5'),
('#10212F','#F4F7FA','tinta na plohi','4.5'),
('#10212F','#EEF4F9','tinta na plavoj 50','4.5'),
('#4A5966','#FFFFFF','tinta-2: sekundarni tekst, meta','4.5'),
('#4A5966','#F4F7FA','tinta-2 na plohi','4.5'),
('#4A5966','#EEF4F9','tinta-2 na plavoj 50','4.5'),
('#02528A','#FFFFFF','plava: naslovi, poveznice, gumb','4.5'),
('#02528A','#F4F7FA','plava na plohi','4.5'),
('#02528A','#EEF4F9','plava na plavoj 50','4.5'),
('#013A63','#FFFFFF','plava 900: hover poveznice','4.5'),
('#FFFFFF','#02528A','bijela na plavoj traci','4.5'),
('#FFFFFF','#013A63','bijela na plavoj 900','4.5'),
('#7FBE41','#02528A','zelena na plavoj: SAMO veliki tekst/brojke','3'),
('#7FBE41','#013A63','zelena na plavoj 900: veliki tekst, crte','3'),
('#B9DD94','#02528A','zelena 300: mali tekst na plavoj','4.5'),
('#B9DD94','#013A63','zelena 300 na plavoj 900','4.5'),
('#D7E6F2','#02528A','plava 100t: sekundarni tekst na plavoj','4.5'),
('#D7E6F2','#013A63','plava 100t na plavoj 900','4.5'),
('#10212F','#7FBE41','tinta na zelenoj (broj koraka, gumb na tamnom)','4.5'),
('#3D6B17','#FFFFFF','zelena 700: status Otvoreno, kvačice','4.5'),
('#3D6B17','#EFF6E7','zelena 700 na zelenoj 50 (oznaka plaćanja, status)','4.5'),
('#3D6B17','#F4F7FA','zelena 700 na plohi','4.5'),
('#7A4B00','#FFF3D6','jantar: status Najavljeno','4.5'),
('#7A4B00','#FFFFFF','jantar na bijeloj','4.5'),
('#4A5966','#EEF1F4','status Zatvoreno','4.5'),
('#B3261E','#FFFFFF','crvena: greška','4.5'),
('#B3261E','#FCEBEA','crvena na crvenoj 50','4.5'),
('#5B4300','#FFF3D6','oznaka [u pripremi]','4.5'),
('#71808D','#FFFFFF','rub kontrole (polja, odabir)','3'),
('#71808D','#F4F7FA','rub kontrole na plohi','3'),
('#71808D','#EEF4F9','rub kontrole na plavoj 50','3'),
('#10212F','#FFFFFF','fokus unutarnji prsten (svijetle podloge)','3'),
('#7FBE41','#02528A','fokus vanjski prsten na plavoj','3'),
('#FFFFFF','#02528A','fokus unutarnji prsten na plavoj','3'),
('#7FBE41','#013A63','fokus vanjski prsten na plavoj 900','3'),
('#2F5A10','#7FBE41','karta: razred 3+ uz razred 2','3'),
('#FFFFFF','#2F5A10','karta: natpis na razredu 3+','4.5'),
('#10212F','#D3E8BC','karta: natpis na razredu 1','4.5'),
('#10212F','#E4E9EE','karta: natpis na razredu 0','4.5'),
('#7FBE41','#FFFFFF','zelena na bijeloj: NIKAD tekst','—'),
('#D5DEE6','#FFFFFF','ukrasna crta: ne nosi značenje','—'),
]
if __name__=='__main__':
    print('| Prednji plan | Pozadina | Upotreba | Omjer | Prag | Rezultat |\n|---|---|---|---:|---|---|')
    for a,b,u,t in P:
        r=cr(a,b); ok='—' if t=='—' else ('prolazi' if r>=float(t) else 'PADA')
        print(f'| `{a}` | `{b}` | {u} | {r:.2f} : 1 | {"≥ "+t.replace(".",",") if t!="—" else "ne koristi se za tekst"} | {ok} |'.replace('.',',',1) if False else f'| `{a}` | `{b}` | {u} | {r:.2f} : 1 | {("≥ "+t) if t!="—" else "ne za tekst"} | {ok} |')
