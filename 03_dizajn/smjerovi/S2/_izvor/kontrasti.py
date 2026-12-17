def L(h):
    h=h.lstrip('#');c=[int(h[i:i+2],16)/255 for i in (0,2,4)]
    c=[x/12.92 if x<=0.04045 else ((x+0.055)/1.055)**2.4 for x in c]
    return 0.2126*c[0]+0.7152*c[1]+0.0722*c[2]
def cr(a,b):
    la,lb=sorted([L(a),L(b)],reverse=True);return (la+0.05)/(lb+0.05)
P=[("#10212F","#FFFFFF","osnovni tekst","T"),("#4A5966","#FFFFFF","sekundarni tekst, meta","T"),("#4A5966","#F4F7FA","sekundarni tekst na sivoj","T"),
("#02528A","#FFFFFF","poveznice, naslovi, fokus","T"),("#02528A","#F4F7FA","poveznice na sivoj plohi","T"),("#02528A","#EEF4F9","oznaka AI, hover","T"),
("#FFFFFF","#02528A","tekst na plavoj (gumb, traka)","T"),("#FFFFFF","#013A63","tekst na tamnoj plohi","T"),("#C9D8E6","#013A63","meta na tamnoj plohi","T"),
("#DCE7F1","#013A63","sekundarni tekst na tamnoj","T"),("#DCE7F1","#02528A","meta u bloku primjera","T"),("#7FBE41","#02528A","velika zelena brojka / naslov na plavoj (samo veliki tekst)","L"),
("#10212F","#7FBE41","tekst gumba na tamnoj plohi","T"),("#9FD16B","#013A63","fokus na tamnoj plohi","U"),("#9FD16B","#02528A","fokus na plavoj","U"),
("#3D6B17","#FFFFFF","zelena za tekst (status otvoren)","T"),("#3D6B17","#EFF6E7","oznaka modela plaćanja","T"),("#8A4B00","#FFFFFF","status najavljen","T"),
("#71808D","#FFFFFF","rubovi polja i kontrola","U"),("#FFFFFF","#2F5A10","natpis na karti, razred 3+","T"),("#10212F","#7FBE41","natpis na karti, razred 2","T"),
("#10212F","#D3E8BC","natpis na karti, razred 1","T"),("#10212F","#E4E9EE","natpis na karti, razred 0","T"),("#10212F","#EEF4F9","pitanje u PITAI primjeru","T"),("#10212F","#EFF6E7","odgovor u PITAI primjeru","T"),
("#7FBE41","#FFFFFF","zelena na bijeloj (ZABRANJENO za tekst; samo ukras uz tekst)","X"),("#2F5A10","#7FBE41","razred 3+ uz razred 2 na karti","U"),("#7FBE41","#D3E8BC","razred 2 uz razred 1 (1 ima i šrafuru)","X")]
print("| Prvi plan | Pozadina | Uporaba | Omjer | Zahtjev | Rezultat |\n|---|---|---|---:|---|---|")
for a,b,u,k in P:
    r=cr(a,b); req={"T":4.5,"L":3,"U":3,"X":99}[k]
    rq={"T":"≥ 4,5 (tekst)","L":"≥ 3 (veliki tekst)","U":"≥ 3 (netekstualno)","X":"nije za tekst"}[k]
    res="prolazi" if r>=req else ("ne koristi se za tekst" if k=="X" else "NE PROLAZI")
    print(f"| `{a}` | `{b}` | {u} | {r:.2f} : 1 | {rq} | {res} |".replace('.',',',0))
