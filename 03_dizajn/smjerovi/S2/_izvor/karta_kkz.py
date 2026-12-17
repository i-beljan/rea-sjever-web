"""Karta KKŽ za S2. Ulaz: pojednostavljeni geoBoundaries HRV ADM2 GeoJSON (simplifiedGeometryGeoJSON iz
https://www.geoboundaries.org/api/current/gbOpen/HRV/ADM2/). Pokretanje: python3 -I karta_kkz.py <ulaz.geojson> <izlaz.json>
Rječnik KKZ: razina suradnje (3 = 3+ usluga i projekata, 2, 1, 0 = još ne surađujemo), očitano s karte u brošuri v3 — PROVJERITI."""
import json, math, sys
from shapely.geometry import shape, mapping
from shapely.ops import unary_union
g=json.load(open(sys.argv[1]))
KKZ={'Grad Koprivnica':3,'Grad Križevci':3,'Grad Đurđevac':0,
'Općina Legrad':3,'Općina Đelekovec':3,'Općina Gola':3,'Općina Hlebine':3,'Općina Novigrad Podravski':3,'Općina Ferdinandovac':3,
'Općina Koprivnički Ivanec':2,'Općina Peteranec':2,'Općina Koprivnički Bregi':2,'Općina Virje':2,'Općina Gornja Rijeka':2,
'Općina Drnje':1,'Općina Rasinja':1,'Općina Novo Virje':1,'Općina Kalinovac':1,'Općina Kloštar Podravski':1,'Općina Kalnik':1,'Općina Sveti Petar Orehovec':1,
'Općina Sokolovac':0,'Općina Molve':0,'Općina Sveti Ivan Žabno':0,'Općina Podravske Sesvete':0}
feats={f['properties']['shapeName']:shape(f['geometry']) for f in g['features']}
missing=[k for k in KKZ if k not in feats]; print('missing',missing)
lat0=46.1; kx=math.cos(math.radians(lat0))
def proj(geom, minx, maxy, s):
    from shapely.affinity import affine_transform
    # x'=(lon*kx - minx)*s ; y'=(maxy - lat)*s
    return affine_transform(geom,[kx*s,0,0,-s,-minx*s,maxy*s])
def path(geom,prec=1):
    out=[]
    polys=[geom] if geom.geom_type=='Polygon' else list(geom.geoms)
    for p in polys:
        for ring in [p.exterior]+list(p.interiors):
            c=list(ring.coords)
            out.append('M'+'L'.join(f'{x:.{prec}f} {y:.{prec}f}' for x,y in c[:-1])+'Z')
    return ''.join(out)
kk=unary_union([feats[k] for k in KKZ])
b=kk.bounds; W=800
minx=b[0]*kx; maxx=b[2]*kx; s=W/(maxx-minx); H=(b[3]-b[1])*s
print('H',H)
res=[]
for k,v in KKZ.items():
    p=proj(feats[k],minx,b[3],s).simplify(0.8)
    c=p.representative_point()
    name=k.replace('Grad ','').replace('Općina ','')
    res.append(dict(n=name,t='grad' if k.startswith('Grad') else 'općina',c=v,d=path(p),x=round(c.x),y=round(c.y)))
outline=path(proj(kk,minx,b[3],s).simplify(0.8))
# Croatia small
hr=unary_union(list(feats.values())).buffer(0)
hb=hr.bounds; Wc=240; mx=hb[0]*kx; sc=Wc/(hb[2]*kx-mx); Hc=(hb[3]-hb[1])*sc
hrp=proj(hr,mx,hb[3],sc).simplify(0.9)
from shapely.geometry import MultiPolygon
hrp=MultiPolygon([q for q in (hrp.geoms if hrp.geom_type=='MultiPolygon' else [hrp]) if q.area>3])
hrp=max(hrp.geoms,key=lambda q:q.area) if hrp.geom_type=='MultiPolygon' and False else hrp
kkp=proj(kk,mx,hb[3],sc).simplify(0.4)
json.dump(dict(W=W,H=round(H),m=res,outline=outline,hrW=Wc,hrH=round(Hc),hr=path(hrp),hrk=path(kkp)),open(sys.argv[2],'w'),ensure_ascii=False)
import os;print(os.path.getsize(sys.argv[2]))
