# Generates site/parts/full.svg (razlaga) and site/parts/blank.svg + chips.json (vnos)
import json,os
exec(open('gen8_head.txt').read().split("s=open('shema.src.html')")[0])  # imports
h=open('gen8_head.txt').read()
h=h.replace("s=open('shema.src.html').read()\na=s.index('<svg viewBox'); b=s.index('</svg>')+6\n","")
exec(h)
ns={}
exec(h+open('gen8_full_body.txt').read(),ns)
gate=ns['gate']
full='\n'.join(ns['v'])
for k in GI: full=full.replace("'+GI['"+k+"']+'",GI[k])
os.makedirs('site/parts',exist_ok=True)
open('site/parts/full.svg','w').write(full)

# ---------- blank (entry) schema ----------
W,H0=1320,660; TY,CW=30,190; DY=86; CH=150+DY; RY,BLY=300,326; H=H0+DY
cx=[(660,'drop','Bojler'),(890,'rad','Kopalnice'),(1120,'house','Hiša')]
X0=80;VW=W-X0;v=[f'<svg viewBox="{X0} 0 {VW} {H}" role="img" aria-label="Prazna shema kurilnice za vnos odčitkov: polja so postavljena na mesta termometrov in nastavitev.">']
low=[]
P='class="pn"'
low.append(f'<line x1="448" y1="{BLY}" x2="1191" y2="{BLY}" {P} stroke-width="8" stroke-linecap="round"/>')
low.append(f'<polyline points="448,{BLY} 448,590 425,590" fill="none" {P} stroke-width="8" stroke-linejoin="round"/>')
for x,*_ in cx:
    c=x+CW//2; low.append(f'<line x1="{c-24}" y1="180" x2="{c-24}" y2="{BLY}" {P} stroke-width="8"/>')
low.append(f'<line x1="520" y1="400" x2="520" y2="{BLY}" {P} stroke-width="8"/>')
low.append(f'<polyline points="850,{BLY} 850,600 686,600" fill="none" {P} stroke-width="6" stroke-linejoin="round"/>')
low.append(f'<polyline points="1300,628 780,628 780,600" fill="none" {P} stroke-width="5" stroke-linejoin="round"/>')
low.append(gate(780,614,True)); low.append(gate(1270,628))
low.append(f'<path d="M838 {BLY-12} L862 {BLY+12} L862 {BLY-12} L838 {BLY+12} Z" class="valve"/>')
low.append('<rect x="862" y="336" width="22" height="18" rx="4" fill="var(--mut)"/>')
low.append('<polyline points="862,346 585,346 585,384" fill="none" class="wire"/><polyline points="585,346 318,346 318,398" fill="none" class="wire"/>')
low.append(f'<line x1="414" y1="{RY}" x2="1239" y2="{RY}" {P} stroke-width="8" stroke-linecap="round"/><line x1="414" y1="440" x2="414" y2="{RY}" {P} stroke-width="8" stroke-linecap="round"/>')
low.append(f'<line x1="560" y1="276" x2="560" y2="{RY}" stroke="var(--sep)" stroke-width="5"/><circle cx="560" cy="232" r="44" class="bodyn"/>')
for x,*_ in cx:
    c=x+CW//2
    low.append(f'<line x1="{c+24}" y1="180" x2="{c+24}" y2="{RY}" {P} stroke-width="8" stroke-linecap="round"/>')
low.append(f'<line x1="961" y1="264" x2="1009" y2="264" stroke="var(--sep)" stroke-width="3"/><path d="M997 252 L1021 276 L1021 252 L997 276 Z" class="valve"/>')
low.append('''<path d="M92 540 A32 9 0 0 1 156 540 V610 A32 9 0 0 1 92 610 Z" class="off"/><path d="M92 540 A32 9 0 0 0 156 540" class="off"/>
<text x="124" y="580" text-anchor="middle" class="tm" style="font-size:12px">olje</text><path d="M156 587 H288" class="off"/>''')
low.append('''<path d="M210 620 V470 Q210 430 252 430 H383 Q425 430 425 470 V620 Z" class="bodyn"/>
<path d="M236 430 L244 398 H392 L400 430 Z" class="bodyn"/>
<text x="318" y="420" text-anchor="middle" class="tm" style="font-size:12px;font-weight:600">Logamatic</text>
<text x="317.5" y="458" text-anchor="middle" class="tm" style="font-size:12px;font-weight:600">Kotel G125</text>''')
low.append('''<rect x="466" y="400" width="224" height="14" rx="3" class="bodyn"/>
<rect x="470" y="414" width="216" height="206" class="bodyn"/>
<rect x="490" y="414" width="176" height="206" class="frontn"/>
<text x="578" y="436" text-anchor="middle" class="tm" style="font-size:12px;font-weight:600">Peč G201</text>
<rect x="502" y="452" width="152" height="96" rx="6" class="doorn"/>
<rect x="502" y="556" width="152" height="40" rx="5" class="doorn"/>
<rect x="642" y="384" width="22" height="16" rx="3" fill="var(--mut)"/><circle cx="653" cy="380" r="10" fill="var(--mut)"/>
<polyline points="663,382 706,392 706,609 628,609" fill="none" stroke="var(--mut)" stroke-width="1.5" stroke-dasharray="2 3"/>
<rect x="566" y="384" width="38" height="16" rx="4" fill="var(--mut)"/><text x="585" y="396" text-anchor="middle" style="font-size:10px;font-weight:700;fill:var(--card)">Imit</text>''')
v.append(f'<g transform="translate(0 {DY})">'+'\n'.join(low)+'</g>')
for x,ic,t in cx:
    v.append(f'<rect x="{x}" y="{TY}" width="{CW}" height="{CH}" rx="18" class="cardv"/>')
    v.append(f'<rect x="{x+16}" y="{TY+14}" width="28" height="28" rx="8" fill="var(--mut)"/><g transform="translate({x+30} {TY+28}) scale(.78)">{G[ic]}</g>')
    v.append(f'<text x="{x+54}" y="{TY+33}" class="tl" style="font-weight:600">{t}</text>')
for x,n in ((890,'2'),(1120,'1')):
    v.append(f'<text x="{x+CW-16}" y="{TY+34}" text-anchor="end" class="tm" style="font-size:17px;font-weight:700">{n}</text>')
v.append('</svg>')
open('site/parts/blank.svg','w').write('\n'.join(v))
# chips: key, x, y (svg units, centre), kind, label, extra
L=lambda y:y+DY
chips=[
 ('zunaj',150,70,'num','zunaj',''),
 # bojler card
 ('bojler',710,110,'num','bojler','big'), ('bojl_rdec',710,170,'num','rdeča','r'), ('bojl_moder',800,170,'num','modra','b'),
 # krog 2
 ('k2_rdec',940,110,'num','rdeča','r'), ('k2_moder',1030,110,'num','modra','b'),
 ('seltron_t',940,170,'num','kopalnice','set'),('mesalni',1030,170,'sel','regulator','set'),
 # krog 1
 ('soba1',1170,110,'num','soba 1','big'), ('soba2',1260,110,'num','soba 2','big'),
 ('glave1',1170,170,'sel','glave 1','set'), ('glave2',1260,170,'sel','glave 2','set'),
 ('k1_rdec',1170,230,'num','rdeča','r'), ('k1_moder',1260,230,'num','modra','b'),
 # pumps
 ('wilo_tece',779,L(222),'pump','Wilo',''), ('wilo',852,L(222),'sel','Wilo','set'),
 ('seltron_tece',1009,L(222),'pump','Seltron',''), ('seltron',1082,L(222),'sel','Seltron','set'),
 ('k1_tece',1239,L(222),'pump','Grundfos',''), ('grundfos',1166,L(222),'sel','Grundfos','set'),
 ('ventil_k2',1080,L(282),'sel','mešalni','clk'),
 # boiler/stove
 ('kotel',317.5,L(500),'num','kotel','big'), ('restart',317.5,L(562),'tog','restart',''),
 ('pec',578,L(500),'num','peč','big'),
 ('poln_pred',538,L(578),'sel','drva pred','sm'), ('poln_po',618,L(578),'sel','drva po','sm'),
 ('ventil_pec',930,L(392),'sel','ventil peči','clk'),
 ('ata212',780,L(474),'num','ATA212','set'),
 ('imit_l',749,L(536),'num','Imit L','setsm'), ('imit_r',811,L(536),'num','Imit D','setsm'),
]
json.dump({'X0':X0,'W':VW,'H':H,'chips':chips},open('site/parts/chips.json','w'),ensure_ascii=False)
print(len(chips),'chips')
