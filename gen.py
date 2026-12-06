from PIL import Image, ImageDraw, ImageFont
import textwrap, math
W=1024
img=Image.new('RGB',(W,W),(246,242,232)); d=ImageDraw.Draw(img)
FB='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
FR='/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'
FS='/usr/share/fonts/truetype/liberation/LiberationSerif-Bold.ttf'
def F(p,s): return ImageFont.truetype(p,s)
def txt(x,y,s,f,c=(20,20,25),anchor='la'): d.text((x,y),s,font=f,fill=c,anchor=anchor)
def wrap(x,y,s,f,width,c=(35,35,40),lh=None,maxl=4):
    lh=lh or int(f.size*1.22); lines=[]
    for para in s.split('\n'):
        cur=''
        for w in para.split():
            t=(cur+' '+w).strip()
            if d.textlength(t,font=f)<=width: cur=t
            else: lines.append(cur); cur=w
        if cur: lines.append(cur)
    for i,l in enumerate(lines[:maxl]): txt(x,y+i*lh,l,f,c)
    return y+min(len(lines),maxl)*lh
def pill(x,y,s,bg):
    f=F(FB,10); w=d.textlength(s,font=f)+14
    d.rounded_rectangle([x,y,x+w,y+18],9,fill=bg); txt(x+7,y+3,s,f,(255,255,255)); return x+w
# masthead deep plum
d.rectangle([0,0,W,106],fill=(38,16,52))
d.rectangle([0,106,W,112],fill=(212,164,32))
txt(22,10,'THE WORLD IN ONE PAGE  •  GLOBAL BRIEFING',F(FB,13),(240,205,120))
txt(20,30,'Saturday 5 December 2026',F(FS,44),(255,250,238))
d.rectangle([742,0,W,106],fill=(240,214,150))
txt(1002,18,'31 STORIES',F(FB,17),(38,16,52),'ra')
txt(1002,42,'13 PICTURED',F(FB,13),(122,20,60),'ra')
txt(1002,64,'Labels: CONFIRMED / REPORTED / CLAIM',F(FR,11),(70,50,40),'ra')
# ticker
d.rectangle([0,112,W,138],fill=(178,24,32))
txt(14,117,'LIVE WIRE:  Kyiv barrage  •  Gambia votes  •  Fort Hood execution set 1pm CST  •  Hormuz incidents  •  Bitcoin below $50k',F(FB,13),(255,255,255))
# KPI shuffled order on dark band
d.rectangle([0,140,W,208],fill=(52,30,70))
kpis=[('1961','last US military\nexecution'),('1.15M','Gambia voters'),('123','drones over\nUkraine'),('26','dead, Fujian\ntunnel fire'),('3rd','night: Riyadh\nmissile downed'),('4','killed Kyiv /\nKaniv barrage'),('5 + ~30','Reko Diq dead /\nhostages')]
x=10
for v,l in kpis:
    d.rounded_rectangle([x,146,x+138,204],8,fill=(24,18,40),outline=(212,164,32),width=1)
    txt(x+69,150,v,F(FB,24),(255,214,90),'ma')
    for i,ln in enumerate(l.split('\n')): txt(x+69,180+i*12,ln,F(FR,10),(230,225,215),'ma')
    x+=144
# scene painter: distinct skyline/shape motifs per seed
def scene(x,y,w,h,seed,c1,c2):
    d.rounded_rectangle([x,y,x+w,y+h],6,fill=c1)
    for i in range(7):
        bx=x+8+i*(w-16)//7; bh=18+((seed*13+i*29)%(h-34))
        d.rectangle([bx,y+h-bh,bx+(w//10),y+h-6],fill=c2)
        for wy in range(y+h-bh+6,y+h-12,11):
            if (i+wy+seed)%3: d.rectangle([bx+4,wy,bx+9,wy+5],fill=(255,220,130))
    d.ellipse([x+w-52,y+8,x+w-22,y+38],fill=(255,214,90))
    d.line([x+6,y+h-6,x+w-6,y+h-6],fill=(255,255,255),width=2)
heroes=[
 ('1','USA · JUSTICE','Fort Hood: firing squad set for 1pm CST','First US military execution since 1961. WHY: the 2009 attack that killed 13 reaches its final hour.','SCHEDULED',(178,24,32),(70,40,90),(35,20,55)),
 ('2','AFRICA · ELECTION','Gambia votes as Barrow seeks a third term','1.15M voters, 7 candidates, marbles into drums. WHY: a rare incumbency test.','CONFIRMED',(20,120,70),(30,110,140),(16,60,80)),
 ('3','EUROPE · WAR','Russian barrage hits Kyiv and Kaniv overnight','123 drones, 25 cruise missiles; 4 killed. WHY: air defence and grid face winter strain.','CONFIRMED',(178,24,32),(40,50,110),(18,24,60)),
]
hx=10
for num,kick,title,body,lab,lc,c1,c2 in heroes:
    hd = num=='2'
    d.rounded_rectangle([hx,212,hx+330,448],10,fill=(30,26,48) if hd else (255,255,255),outline=(185,175,155),width=1)
    scene(hx+8,220,314,92,int(num)*7,c1,c2)
    d.ellipse([hx+14,226,hx+50,262],fill=(212,164,32)); txt(hx+32,233,num,F(FB,20),(30,20,10),'ma')
    txt(hx+10,318,kick,F(FB,11),(255,190,120) if hd else (150,30,60))
    yy=wrap(hx+10,334,title,F(FB,20),310,(248,245,238) if hd else (18,18,24),24,2)
    wrap(hx+10,yy+2,body,F(FR,12.5),310,(215,210,200) if hd else (55,52,50),16,4)
    pill(hx+10,422,lab,lc); txt(hx+322,424,'wire + reports',F(FR,10),(180,175,165) if hd else (120,115,105),'ra')
    hx+=340
cards=[
 ('4','CHINA','Fujian tunnel truck fire kills 26','Tunnel blaze leaves 26 dead.','CONFIRMED',(150,60,30)),
 ('5','PAKISTAN','Reko Diq mine attack: 5 killed','~24–30 hostages, incl. foreigners.','REPORTED',(90,70,30)),
 ('6','SAUDI','Houthi missile downed over Riyadh','Third straight night of fire.','REPORTED',(60,60,120)),
 ('7','HORMUZ','US F-16 down off Oman; pilot rescued','Cause disputed.','CLAIM',(178,24,32)),
 ('8','MARKETS','Bitcoin slides below $50k','~$41–45k intraday range.','REPORTED',(180,120,20)),
 ('9','UKRAINE','All-day power cuts after grid strikes','Cities ration electricity.','CONFIRMED',(40,90,140)),
 ('10','QATAR','Doha Forum opens amid stalemate','Iran / US impasse in focus.','REPORTED',(110,40,110)),
 ('11','UAE','Tankers hit, fire off Fujairah','Shipping near Hormuz on alert.','REPORTED',(30,110,110)),
 ('12','RUSSIA','Sarov explosion: 5 dead','Radiation reported normal.','REPORTED',(80,80,90)),
 ('13','USA','Waltz named White House press sec.','New face for the briefing room.','REPORTED',(50,70,130)),
]
for i,(num,kick,title,body,lab,c1) in enumerate(cards):
    cx=10+(i%5)*204; cy=456+(i//5)*150
    dark = (i%2==1) if i<5 else (i%2==0)
    d.rounded_rectangle([cx,cy,cx+196,cy+142],8,fill=(26,30,52) if dark else (255,255,255),outline=(190,180,160),width=1)
    scene(cx+6,cy+6,184,46,i*11+3,c1,tuple(max(0,v-45) for v in c1))
    d.ellipse([cx+10,cy+10,cx+36,cy+36],fill=(255,255,255)); txt(cx+23,cy+14,num,F(FB,13),(30,20,40),'ma')
    txt(cx+8,cy+56,kick,F(FB,9.5),(255,190,120) if dark else (150,30,60))
    yy=wrap(cx+8,cy+69,title,F(FB,13),180,(245,242,235) if dark else (20,20,26),16,2)
    wrap(cx+8,yy+1,body,F(FR,10.5),180,(205,200,195) if dark else (70,66,60),13,2)
    pill(cx+8,cy+120,lab,(90,90,100) if lab=='REPORTED' else (178,24,32) if lab=='CLAIM' else (20,120,70))
# bottom: ALSO dark left, map right (randomised vs usual)
d.rounded_rectangle([10,764,512,972],10,fill=(24,28,44),outline=(60,70,100),width=1)
txt(22,772,'ALSO TODAY — numbered, sourced',F(FB,15),(240,205,120))
also=[
 ('14','Kaniv dam hit claim','CLAIM'),('15','Farasan pier hit','REPORTED'),
 ('16','Qassem protest drive','REPORTED'),('17','Artex claim; China denies','CLAIM'),
 ('18','Marbles as ballots','CONFIRMED'),('19','7 candidates listed','CONFIRMED'),
 ('20','950+ secured at mine','REPORTED'),('21','Drone-boat pilot rescue','REPORTED'),
 ('22','Iran: friendly-fire claim','CLAIM'),('23','US: SAM belief','CLAIM'),
 ('24','Quantum / AI fears','REPORTED'),('25','Araghchi; stalemate','REPORTED'),
 ('26','Radiation normal','REPORTED'),('27','2009 attack killed 13','CONFIRMED'),
 ('28','25 cruise missiles','CONFIRMED'),('29','Grid strikes deepen cuts','CONFIRMED'),
 ('30','Hormuz risk rises','REPORTED'),('31','Tanker fire off Fujairah','REPORTED'),
]
for i,(n,t,lab) in enumerate(also):
    ax=22+(i//9)*248; ay=798+(i%9)*19
    txt(ax,ay,n,F(FB,11),(240,205,120))
    wrap(ax+26,ay+1,t,F(FR,10),140,(235,232,225),12,1)
    txt(ax+240,ay+2,lab,F(FB,7),(40,90,160),'ra')
# map panel right
d.rounded_rectangle([522,764,1014,972],10,fill=(214,232,240),outline=(150,170,185),width=1)
txt(534,772,'WHERE IT HAPPENED — pins match story numbers',F(FB,13),(25,50,75))
# stylised continents
for pts in [[(545,830),(610,805),(660,825),(640,870),(590,885),(555,865)],
            [(620,890),(655,885),(665,930),(635,955),(615,925)],
            [(700,820),(760,800),(830,815),(860,845),(800,870),(720,860)],
            [(715,875),(770,870),(790,915),(750,945),(720,915)],
            [(845,885),(905,875),(945,905),(915,940),(860,930)]]:
    d.polygon(pts,fill=(150,190,140),outline=(110,150,105))
pins=[('1',575,845),('2',705,900),('3',745,832),('4',875,855),('5',815,860),('6',775,875),('7',800,885),('8',600,820),('9',750,840),('10',790,895),('11',810,895),('12',800,825),('13',640,835)]
for n,px,py in pins:
    d.ellipse([px-10,py-10,px+10,py+10],fill=(178,24,32),outline=(255,255,255),width=2)
    txt(px,py-7,n,F(FB,10),(255,255,255),'ma')
txt(534,948,'Map is schematic; pins are approximate.',F(FR,10),(70,90,105))
# footer date check
d.rectangle([0,980,W,1024],fill=(240,214,150))
txt(14,986,'DATE CHECK: Bolton 6 months, US jobs −6,000 (Nov) and Tunisia migrants 23 dead are 4 Dec finals — left out of leads.',F(FB,12),(60,30,20))
txt(14,1005,'Hormuz F-16 cause and Kaniv dam damage remain CLAIM. Sources: wire reports cross-checked 5 Dec 2026.',F(FR,11),(80,55,35))
img.save('entry.png'); print('saved',img.size)
