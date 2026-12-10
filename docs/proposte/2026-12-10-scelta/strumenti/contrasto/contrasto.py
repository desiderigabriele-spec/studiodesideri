import json,re,sys; from PIL import Image
def L(c):
    c=[x/255 for x in c[:3]]; c=[x/12.92 if x<=.03928 else ((x+.055)/1.055)**2.4 for x in c]; return .2126*c[0]+.7152*c[1]+.0722*c[2]
im=Image.open(sys.argv[1] if len(sys.argv)>1 else 'cfondo.png').convert('RGB'); W,H=im.size; px=im.load(); peggio=99
for it in json.load(open('citems.json')):
    m=list(map(float,re.findall(r'[\d.]+',it['c']))); lt=L(m); w=99
    for y in range(max(0,int(it['y'])),min(H,int(it['y']+it['h'])),2):
        for x in range(max(0,int(it['x'])),min(W,int(it['x']+it['w'])),2):
            l=L(px[x,y]); c=(max(l,lt)+.05)/(min(l,lt)+.05); w=min(w,c)
    g=it['fs']>=24 or (it['fs']>=18.66 and it['fw']>=700); ok=w>=(3 if g else 4.5)
    print(('ok ' if ok else 'NO ')+f"{w:.2f}"+(' (grande)' if g else '')+'  '+it['t'])
