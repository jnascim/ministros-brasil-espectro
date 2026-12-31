"""Exporta as abas da planilha e as séries usadas no vídeo para CSV."""
import csv,os,collections as C,datetime as D
from retratos import RAIZ,wb
from espectro import KP,SIGLA,FORA,BLS,ONDAS,bloco,media
from gerar_video import FEM
def grava(n,linhas):
    with open(os.path.join(RAIZ,'dados',n),'w',newline='',encoding='utf-8') as f: csv.writer(f,lineterminator='\n').writerows(linhas)
f=lambda c:'' if c is None else c.date().isoformat() if isinstance(c,D.datetime) else c
ABAS={'Síntese':'sintese','Lula 4 (anunciados)':'lula4_anunciados','UF por governo':'uf_por_governo','Partido por governo':'partido_por_governo','Nomeações':'nomeacoes','Pessoas':'pessoas','Método':'metodo'}
assert set(ABAS)==set(wb.sheetnames)
for a,n in ABAS.items():
    L=[[f(c) for c in r] for r in wb[a].iter_rows(values_only=True) if any(c is not None for c in r)]
    if a in('Síntese','UF por governo','Partido por governo'): L=L[2:]
    grava(n+'.csv',L)
cl=[['partido','bloco','linha_tabela_C1','media_1990_2021']+[f'onda_{o}' for o in ONDAS]]
for p in list(SIGLA)+list(FORA):
    l=SIGLA.get(p);cl.append([p,bloco(p),l or 'fora da tabela',round(media(p),3) if l else '']+(['' if v is None else v for v in BLS[l]] if l else ['']*9))
BL=['Esquerda','Centro','Direita','Sem partido','Não localizado']
es=[['governo','data','bloco','ministros','titulares','participacao']];pa=[['governo','data','partido','bloco','ministros','titulares','participacao']]
ge=[['governo','data','mulheres','titulares','participacao']]
for (g,d,k),(_,_,w,n) in zip(KP,FEM):
    q=sum(k.values());assert q==n
    c=C.Counter()
    for p,v in k.items(): c[bloco(p)]+=v
    es+=[[g,d.date(),b,c[b],q,round(c[b]/q,4)] for b in BL]
    pa+=[[g,d.date(),p,bloco(p),v,q,round(v/q,4)] for p,v in sorted(k.items(),key=lambda x:(-x[1],x[0]))]
    ge.append([g,d.date(),w,n,round(w/n,4)])
grava('classificacao_partidos.csv',cl);grava('serie_espectro_semestral.csv',es);grava('serie_partido_semestral.csv',pa);grava('serie_genero_semestral.csv',ge)
