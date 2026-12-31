"""Vídeo da divisão por espectro partidário, só entre ministros com filiação partidária.

Uso: python gerar_video.py saida.mp4 [processos]
     python gerar_video.py quadro 40 quadro.png
"""
import sys,os,subprocess,numpy as np,functools
from PIL import Image,ImageDraw,ImageFont
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from retratos import RAIZ,wb as _wb,K,G,NE,share,snap,dt,END
import datetime as D
from espectro import KP,bloco
W,H,FPS=1080,1350,60
X0,X1,SX0,SX1,Y0,CH=88,940,948,1048,178,752
INK=(22,22,27);BG=(253,253,253);GR=(128,130,137)
def yr(d):
    a=D.datetime(d.year,1,1);return d.year+(d-a).total_seconds()/((D.datetime(d.year+1,1,1)-a).total_seconds())
# (chave, bloco, cor)
B=[('PT','Esquerda',(200,36,34)),('OE','Esquerda',(238,112,90)),
   ('MDB','Centro',(228,168,40)),('PSDB','Centro',(192,130,14)),('OC','Centro',(243,208,128)),
   ('OD','Direita',(128,170,242)),('PP','Direita',(52,110,222)),('PFL','Direita',(24,58,142))]
BL=[('Esquerda',(200,36,34)),('Centro',(172,114,6)),('Direita',(30,84,196))]
LC={'OE':(214,84,62),'MDB':(186,128,10),'PSDB':(150,98,8),'OC':(180,136,40),'OD':(84,132,220)}
FAM={'PT':'PT','PMDB':'MDB','MDB':'MDB','PSDB':'PSDB','PFL':'PFL','DEM':'PFL','União Brasil':'PFL','PDS':'PP','PPB':'PP','PP':'PP'}
RESTO={'Esquerda':'OE','Centro':'OC','Direita':'OD'}
def nome(k,t):
    if k=='MDB': return 'PMDB' if t<2017.97 else 'MDB'
    if k=='PFL': return 'PFL' if t<2007.24 else 'DEM' if t<2022.1 else 'União'
    if k=='PP': return 'PDS' if t<1993.3 else 'PPB' if t<2003.3 else 'PP'
    return {'PT':'PT','PSDB':'PSDB'}.get(k,'Outros')
SEMP=('Sem partido','Não localizado')
def vec(c):
    c={p:v for p,v in c.items() if p not in SEMP};n=sum(c.values());o={b[0]:0. for b in B}
    # o PP de 1993-1995 é outro partido (Partido Progressista), somado a "Outros"
    for p,v in c.items(): o[FAM.get(p) or RESTO[bloco(p)]]+=v/n
    return [o[b[0]] for b in B]
T0=yr(dt('1985-03-15'));L4=yr(END);T1=L4+1.3
def C2(k,g):
    k=dict(k)
    if g=='Itamar' and 'PP' in k: k['PTR']=k.pop('PP')
    return k
kt=[];kv=[]
for i,(g,_) in enumerate(G):
    ks=[(yr(d),vec(C2(k,g))) for gg,d,k in KP if gg==g]
    a=T0 if i==0 else yr(dt(G[i][1]))+.004
    b=T1 if i==12 else yr(dt(G[i+1][1]))-.004
    ks=[(a,ks[0][1])]+(ks if i<12 else [])+[(b,ks[-1][1])]
    kt+=[x for x,_ in ks];kv+=[v for _,v in ks]
kt=np.array(kt);kv=np.array(kv)
def pchip(x,y):
    h=np.diff(x);d=np.diff(y)/h;m=np.zeros(len(x))
    for i in range(1,len(x)-1):
        if d[i-1]*d[i]>0:
            a=2*h[i]+h[i-1];b=h[i]+2*h[i-1];m[i]=(a+b)/(a/d[i-1]+b/d[i])
    def f(t):
        t=np.clip(t,x[0],x[-1]);i=np.clip(np.searchsorted(x,t,'right')-1,0,len(h)-1);s=(t-x[i])/h[i]
        return y[i]*(2*s**3-3*s**2+1)+h[i]*m[i]*(s**3-2*s**2+s)+y[i+1]*(3*s**2-2*s**3)+h[i]*m[i+1]*(s**3-s**2)
    return f
F=[pchip(kt,kv[:,j]) for j in range(len(B))]
def vals(t):
    v=np.clip(np.stack([f(np.asarray(t,float)) for f in F],-1),0,1);return v/v.sum(-1,keepdims=True)
GS=[yr(dt(s)) for g,s in G]+[T1]
INFO=[('José Sarney', '1985–1990', 'sarney', '#PMDB# tem dois terços dos filiados.'),
('Fernando Collor', '1990–1992', 'collor', 'São de 3 a 9 filiados; *PFL* lidera.'),
('Itamar Franco', '1992–1994', 'itamar', '#Centro# lidera: 60%, em média.'),
('Fernando Henrique Cardoso', '1º mandato · 1995–1998', 'fhc', '#PSDB# é a maior sigla: 40%, em média.'),
('Fernando Henrique Cardoso', '2º mandato · 1999–2002', 'fhc', '#PSDB# passa de 60% após a saída do *PFL*, em 2002.'),
('Luiz Inácio Lula da Silva', '1º mandato · 2003–2006', 'lula1', '%PT% tem dois terços dos filiados.'),
('Luiz Inácio Lula da Silva', '2º mandato · 2007–2010', 'lula1', '#PMDB# cresce; %PT% fica com metade.'),
('Dilma Rousseff', '1º mandato · 2011–2014', 'dilma', '%Esquerda% sobe a 70%, em média.'),
('Dilma Rousseff', '2º mandato · 2015–2016', 'dilma', '%Esquerda% recua: 54%, em média.'),
('Michel Temer', '2016–2018', 'temer', '#Centro# e *direita* têm nove em cada dez filiados.'),
('Jair Bolsonaro', '2019–2022', 'bolsonaro', '*Direita* domina: 92%, em média.'),
('Luiz Inácio Lula da Silva', '3º mandato · 2023–2026', 'lula3', '%Esquerda% lidera: 72%, em média.'),
('Luiz Inácio Lula da Silva', '4º mandato', 'lula3', '%Esquerda% larga com 69%; *direita*, com 22%; #centro#, com 9%.')]
PC={'*':(30,84,196),'%':(200,36,34),'#':(172,114,6)}
RK='/System/Library/Fonts/Supplemental/Rockwell.ttc'
_n={ImageFont.truetype(RK,20,index=i).getname()[1]:i for i in range(4)}
RB,RR=_n['Bold'],_n['Regular']
# mulheres: titulares em exercício (todos, inclusive sem UF), no mesmo retrato semestral
_S=[(q[0],q[6],q[7] if isinstance(q[7],D.datetime) else END,q[3]) for q in _wb['Nomeações'].iter_rows(min_row=2,values_only=True) if q[0] and q[9]=='Sim']
def women(d):
    p={n:g for n,a,b,g in _S if a<=d<b};assert set(p.values())<={'Homem','Mulher'},p
    return sum(g=='Mulher' for g in p.values()),len(p)
_l4=[q[2] for q in _wb['Lula 4 (anunciados)'].iter_rows(min_row=2,values_only=True) if q[0]]
FEM=[(g,yr(d),*women(d)) for g,d,k in K[:-1]]+[('Lula 4',L4,_l4.count('Mulher'),len(_l4))]
def fem(i,t):
    ks=[f for f in FEM if f[0]==G[i][0]];p=[f for f in ks if f[1]<=t+1e-9]
    return (p[-1] if p else ks[0])[2:]
# sem filiação: sobre todos os titulares; 'Não localizado' é contado à parte
SEMF=[(g,yr(d),k['Sem partido'],sum(k.values()),k['Não localizado']) for g,d,k in KP]
def semf(i,t):
    ks=[f for f in SEMF if f[0]==G[i][0]];p=[f for f in ks if f[1]<=t+1e-9]
    return (p[-1] if p else ks[0])[2:]
ROXO=(122,62,158);CINZA=(84,87,97)
@functools.lru_cache(None)
def font(s,w=700):
    return ImageFont.truetype(RK,s,index=RB if w>=600 else RR)
# fotos 4:5, com corte pelo rosto (cx,topo,largura relativos)
PY=1072
CROP=dict(sarney=(.47,.0,.80),collor=(.48,.0,.80),itamar=(.48,.0,.86),fhc=(.50,.06,.72),lula1=(.47,.15,.66),dilma=(.48,.03,.74),temer=(.50,.03,.76),bolsonaro=(.52,.0,.86),lula3=(.50,.04,.76))
PW,PH=128,160
@functools.lru_cache(None)
def photo(n):
    im=Image.open(os.path.join(RAIZ,'fotos',f'{n}.jpg')).convert('RGB');w,h=im.size;c,t,r=CROP[n];cw=w*r;ch=cw*1.25
    if t*h+ch>h: ch=h*(1-t);cw=ch/1.25
    x=min(max(c*w-cw/2,0),w-cw);im=im.resize((PW,PH),Image.LANCZOS,box=(x,t*h,x+cw,t*h+ch))
    m=Image.new('L',(PW*4,PH*4),0);ImageDraw.Draw(m).rounded_rectangle((0,0,PW*4-1,PH*4-1),40,fill=255)
    return im,m.resize((PW,PH),Image.LANCZOS)
def mix(c,a,bg=BG): return tuple(int(round(b+(x-b)*a)) for x,b in zip(c,bg))
def ease(x): x=min(max(x,0),1);return x*x*(3-2*x)
def lay(txt,f,maxw):
    # retorna linhas de [(palavra,cor)]
    out=[];col=INK;ws=[]
    for w in txt.split(' '):
        segs=[];cur=''
        for ch in w:
            if ch in PC and not (ch=='%' and cur[-1:].isdigit()):
                if cur: segs.append((cur,col));cur=''
                col=INK if col==PC[ch] else PC[ch]
            else: cur+=ch
        if cur: segs.append((cur,col))
        ws.append(segs)
    sp=f.getlength(' ');ln=[];x=0
    for s in ws:
        l=sum(f.getlength(a) for a,_ in s)
        if ln and x+sp+l>maxw: out.append(ln);ln=[];x=0
        x+=(sp if ln else 0)+l;ln.append(s)
    out.append(ln);return out
def rich(d,x,y,txt,f,maxw,lh,a):
    ls=lay(txt,f,maxw)
    for ln in ls:
        cx=x
        for s in ln:
            for t,c in s: d.text((cx,y),t,font=f,fill=mix(c,a),anchor='ls');cx+=f.getlength(t)
            cx+=f.getlength(' ')
        y+=lh
    return y
# ---- roteiro (segundos)
TE=2.8;CO=.5;RUN=50.0;LT=2.2;HOLD=3.5;ZO=1.4;END_=9.0
S1=TE+CO;S2=S1+RUN;S3=S2+LT;S4=S3+HOLD;S5=S4+ZO;TOT=S5+END_;WIN=10.
CC=['%PT%: 59% dos filiados, maior fatia desde 2014.','Sem filiação: de 56% a 20%.']
def frontier(s):
    if s<S2: return T0+(L4-T0)*(s-S1)/RUN
    return L4+(T1-L4)*ease((s-S2)/LT)
FT=['Gráfico: só ministros com filiação partidária na posse, um retrato por semestre. Indicadores: todos os titulares em exercício.',
'Lula 4: anunciados até 30/12/2026. Espectro: média de Zucco e Power (2024) para 1990–2021; centro de -0,25 a +0,25. União Brasil',
'e Patriota: classificação própria. Fonte: base própria (Wikipédia e Wikidata). Fotos: Presidência da República, Agência Brasil',
'e EBC, via Wikimedia Commons (CC BY e CC BY-SA).']
def pill(im,x,y,w,h,c):
    m=Image.new('L',(int(w*4),h*4),0);ImageDraw.Draw(m).rounded_rectangle((0,0,m.width-1,m.height-1),h*2,fill=255)
    m=m.resize((max(1,round(w)),h),Image.LANCZOS);im.paste(c,(round(x),round(y)),m)
def frame(s):
    pale=np.zeros(len(B));la=1.;over=False;head=1
    if s<TE: top,win,fr,h=T0,T1-T0,T1,CH;over=True;la=ease((TE-s)/.4)
    elif s<S1:
        p=ease((s-TE)/CO);top,win,fr=T0,(T1-T0),T1;h=CH*(1-p);la=0;over=True
    elif s<S4:
        fr=frontier(s);el=max(fr-T0,1e-3);h=CH*ease(.02+(s-S1)/2.2);win=min(el,WIN);top=fr-win
    else:
        p=ease((s-S4)/ZO);fr=T1;h=CH;win=WIN+(T1-T0-WIN)*p;top=T1-win;over=True;la=1
        u=s-S5
        fade=ease(u/.5)*(1-ease((u-6)/.6));sp=1-ease((u-3)/.5)
        for j,b in enumerate(B):
            if b[0]=='PT': pale[j]=0
            else: pale[j]=.75*fade*sp
    img=np.empty((H,W,3),np.float32);img[:]=BG
    hh=int(round(h));spyr=h/win if s<S1 and s>=TE else CH/win if h>=CH-.5 else h/win
    if s>=TE and s<S1: spyr=CH/win;top=T1-h/spyr if False else top
    cols=[np.array(mix(b[2],1-pale[j]),np.float32) for j,b in enumerate(B)]
    if hh>0:
        ys=np.arange(hh)+.5;v=vals(top+ys/spyr);e=X0+np.cumsum(v,-1)*(X1-X0)
        xs=(np.arange(X0,X1)+.5).astype(np.float32);e=e.astype(np.float32);row=np.empty((hh,X1-X0,3),np.float32);row[:]=cols[0];ln=np.zeros((hh,X1-X0),np.float32)
        for j in range(len(B)-1):
            q=xs[None]-e[:,j:j+1];row+=np.clip(q+.5,0,1)[...,None]*(cols[j+1]-cols[j])
            sl=np.gradient(e[:,j]) if hh>2 else np.zeros(hh);hw=(1.6 if win<14 else 1.6-.7*min(1,(win-14)/20))*np.sqrt(1+np.minimum(sl**2,1e5))
            wd=np.clip(np.minimum(e[:,j]-(e[:,j-1] if j else X0),X1-e[:,j])/3,0,1)
            np.maximum(ln,np.clip(hw[:,None].astype(np.float32)-np.abs(q)+.5,0,1)*wd[:,None].astype(np.float32),out=ln)
        row+=(255-row)*ln[...,None]
        img[Y0:Y0+hh,X0:X1]=row
    im=Image.fromarray(np.clip(img+.5,0,255).astype(np.uint8));d=ImageDraw.Draw(im,'RGBA')
    yy=lambda t:Y0+(t-top)*spyr
    # anos
    step=1 if win<5 else 2 if win<13 else 5 if win<26 else 10
    for y in range(1985,2028):
        g=[st for st in (1,2,5,10) if y%st==0]
        ok=y%step==0 or (y==1985 and False)
        py=yy(y)
        if ok and Y0+1<py<Y0+hh-1:
            d.line((X0,py,X1,py),fill=(255,255,255,45),width=2)
            if py>Y0+10 : d.text((X0-12,py+3),str(y),font=font(22,600),fill=mix(GR,min(1,(py-Y0-8)/16,max(0,(Y0+hh-py)/14))),anchor='rm')
    # governos
    cur=max(i for i in range(13) if GS[i]<=fr-1e-9) if fr>T0 else 0
    if s<S1: cur=-1
    for i,(g,_) in enumerate(G):
        a=max(yy(GS[i]),Y0);b=min(yy(GS[i+1]),Y0+hh)
        if b-a<3: continue
        on=i==cur;fc=INK if on else ((232,233,237) if i%2 else (220,222,227))
        d.rectangle((SX0,round(a),SX1,round(b)-(2 if b<Y0+hh-1 else 0)),fill=fc)
        if yy(GS[i])>Y0+1 : d.line((X0,yy(GS[i]),SX0-1,yy(GS[i])),fill=(255,255,255,235),width=4)
        sz=20 if b-a>=30 else 18 if b-a>=22 else 16
        if b-a>=17: d.text(((SX0+SX1)/2,(a+b)/2),g,font=font(sz if g!='Bolsonaro' else min(sz,18),750),fill='white' if on else (84,86,94),anchor='mm')
    if hh>0: d.line((X0-4,Y0+hh+1,SX1+3,Y0+hh+1),fill=INK,width=4)
    # rótulos das faixas na fronteira
    if hh>6 and la>0:
        v=vals(fr);e=np.concatenate([[0],np.cumsum(v)])*(X1-X0)+X0;yb=Y0+hh
        # siglas
        for j,(k,bl,c) in enumerate(B[:8]):
            w=e[j+1]-e[j];a=la*min(1,max(0,(w-19)/3))*(1-pale[j]*.8)
            if a<=0: continue
            cc=mix(LC.get(k,c),a);p=f'{v[j]*100:.0f}%';n=nome(k,fr);cx=(e[j]+e[j+1])/2
            ps=int(np.clip(w*.42,13,22));ns=int(np.clip(w*.3,12,17))
            while font(ps,800).getlength(p)>w-2 and ps>11: ps-=1
            while font(ns,700).getlength(n)>w-4 and ns>11: ns-=1
            d.text((cx,yb+25),p,font=font(ps,800),fill=cc,anchor='ms')
            if font(ns,700).getlength(n)<=w-1: d.text((cx,yb+42),n,font=font(ns,700),fill=cc,anchor='ms')
        # blocos: total do espectro, com afastamento para não encostar
        it=[]
        for n,c in BL:
            js=[j for j,b in enumerate(B) if b[1]==n];t=v[js].sum();w=t*(X1-X0)
            if t<.004: continue
            q=n if n!='Não localizado' else 'Sem inform.';a=la*min(1,w/12)*(1-pale[js].max()*.8)
            f1,f2=(font(32,800),font(19,700)) if w>70 else (font(25,800),font(16,700))
            it.append([(e[js[0]]+e[js[-1]+1])/2,max(f1.getlength(f'{t*100:.0f}%'),f2.getlength(q))+12,q,t,mix(c,a),f1,f2,e[js[0]],e[js[-1]+1]])
        xs_=[i[0] for i in it]
        for _i in range(60):
            for i in range(len(it)-1):
                g=(it[i][1]+it[i+1][1])/2-(xs_[i+1]-xs_[i])
                if g>0: xs_[i]-=g/2;xs_[i+1]+=g/2
            for i in range(len(it)): xs_[i]=min(max(xs_[i],X0+it[i][1]/2-6),X1+6-it[i][1]/2)
        for x,i in zip(xs_,it):
            if i[8]-i[7]>8: d.line((i[7]+3,yb+52,i[8]-3,yb+52),fill=i[4],width=4)
            d.text((x,yb+85),f'{i[3]*100:.0f}%',font=i[5],fill=i[4],anchor='ms');d.text((x,yb+106),i[2],font=i[6],fill=i[4],anchor='ms')
        # base: quantos filiados há no retrato
        q,n,u=semf(max(cur,0) if s>=S1 else 12,fr);cx=(SX0+SX1)/2
        d.text((cx,yb+85),str(n-q-u),font=font(32,800),fill=mix(INK,la),anchor='ms');d.text((cx,yb+106),'filiados',font=font(19,700),fill=mix(INK,la),anchor='ms')
    # cabeçalho
    d.text((40,86),'O espectro político dos ministérios',font=font(52,800),fill=INK,anchor='ls')
    rich(d,41,136,'%Esquerda%, #centro# e *direita* entre ministros com partido, de 1985 a Lula 4',font(26,700),1010,30,1)
    # painel inferior
    if s<S1:
        rich(d,X0,1130,'Que forças políticas ocuparam 13 gabinetes?',font(44,800),940,56,min(1,(TE-s)/.4) if s<TE else 0)
    else:
        i=cur;g0=GS[i];tr=(s-S1)-(g0-T0)/(L4-T0)*RUN if i<12 else s-S2
        q=ease(tr/.35) if i else ease((s-S1)/.35)
        nm,per,ph,fa=INFO[i];pi=photo(ph)
        prev=INFO[i-1][2] if i else None
        if prev==ph: im.paste(pi[0],(X0,PY),pi[1])
        else:
            if prev: pp=photo(prev);im.paste(pp[0],(X0,PY),pp[1])
            im.paste(pi[0],(X0,PY),pi[1].point(lambda z:int(z*q)))
        tx=X0+PW+24;TW=694-tx;d=ImageDraw.Draw(im,'RGBA')
        out=ease((s-S4)/.4) if s>S4 else 0
        ylab=str(int(fr)) if fr<L4-1e-6 else 'jan. 2027'
        if out<1:
            fy=font(52,800);d.text((tx-2,PY+42),ylab,font=fy,fill=mix(INK,1-out),anchor='ls')
            d.text((tx+fy.getlength(ylab)+14,PY+42),per,font=font(20,500),fill=mix((98,100,108),q*(1-out)),anchor='ls')
            d.text((tx,PY+80),nm,font=font(29,800),fill=mix(INK,q*(1-out)),anchor='ls')
            rich(d,tx,PY+117,fa,font(25,700),TW,31,q*(1-out))
        if s>S4+.4:
            u=s-S5;z=ease((s-S4-.4)/.4)
            d.text((tx,PY+20),'Lula 4 · 41 nomes anunciados',font=font(21,500),fill=mix((98,100,108),z),anchor='ls')
            y=rich(d,tx,PY+58,CC[0],font(28,800),TW,34,ease(u/.4) if u>0 else 0)
            rich(d,tx,y+10,CC[1],font(28,800),TW,34,ease((u-3)/.4) if u>3 else 0)
        # indicadores sobre todos os ministros: sem filiação e mulheres
        ga=ease((s-S1)/.35);tot='ministros' if i<12 else 'anunciados'
        q,n,u=semf(i,fr);w,m=fem(i,fr);assert n==m
        for gx,gw,t,c,cl,x,l3 in((722,140,'Sem filiação',CINZA,(226,227,232),q,f'+{u} sem inform.' if u else tot),(904,144,'Mulheres',ROXO,(229,222,236),w,tot)):
            p=x/n
            d.line((gx-18,PY+4,gx-18,PY+PH-4),fill=(222,223,228,int(255*ga)),width=2)
            d.text((gx,PY+20),t,font=font(21,700),fill=mix(c,ga),anchor='ls')
            d.text((gx-1,PY+70),f'{p*100:.0f}%',font=font(48,800),fill=mix(c,ga),anchor='ls')
            pill(im,gx,PY+86,gw,12,mix(cl,ga))
            if x: pill(im,gx,PY+86,max(12,gw*p),12,mix(c,ga))
            d.text((gx,PY+124),f'{x} de {n}',font=font(19,500),fill=mix((98,100,108),ga),anchor='ls')
            d.text((gx,PY+147),l3,font=font(19,500),fill=mix((98,100,108),ga),anchor='ls')
    for y,t in zip((1268,1289,1310,1331),FT): d.text((X0,y),t,font=font(15,500),fill=(112,114,122),anchor='ls')
    return im
def codifica(a,b,o):
    import imageio_ffmpeg
    p=subprocess.Popen([imageio_ffmpeg.get_ffmpeg_exe(),'-y','-v','error','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-',
      '-vf','scale=out_color_matrix=bt709:out_range=tv','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709',
      '-c:v','libx264','-threads','1','-preset','medium','-crf','17','-pix_fmt','yuv420p',o],stdin=subprocess.PIPE)
    for i in range(a,b): p.stdin.write(frame(i/FPS).tobytes())
    p.stdin.close()
    if p.wait(): raise SystemExit('ffmpeg falhou')
if __name__=='__main__':
    if len(sys.argv)<2: raise SystemExit(__doc__)
    if sys.argv[1]=='quadro': frame(float(sys.argv[2])).save(sys.argv[3])
    else:
        import tempfile,imageio_ffmpeg
        from concurrent.futures import ProcessPoolExecutor
        n=int(sys.argv[2]) if len(sys.argv)>2 else 4;N=round(TOT*FPS)
        with tempfile.TemporaryDirectory() as t:
            seg=[os.path.join(t,f'{i}.mp4') for i in range(n)]
            with ProcessPoolExecutor(n) as ex: list(ex.map(codifica,[N*i//n for i in range(n)],[N*(i+1)//n for i in range(n)],seg))
            with open(os.path.join(t,'l.txt'),'w') as f: f.writelines(f"file '{s}'\n" for s in seg)
            subprocess.run([imageio_ffmpeg.get_ffmpeg_exe(),'-y','-v','error','-f','concat','-safe','0','-i',os.path.join(t,'l.txt'),'-c','copy','-movflags','+faststart',sys.argv[1]],check=True)
