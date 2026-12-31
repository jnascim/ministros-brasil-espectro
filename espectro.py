"""Classificação dos partidos por espectro e retratos semestrais por partido.

Posições: Zucco e Power (2024), "The Ideology of Brazilian Parties and Presidents:
A Research Note on Coalitional Presidentialism Under Stress", apêndice C, tabela C1
(escala de cerca de -1, esquerda, a +1, direita). Centro: de -0,25 a +0,25, critério dos autores.
Usa-se a média das ondas de 1990 a 2021, para que cada partido tenha posição fixa.
"""
import collections as C,datetime as D
from retratos import wb,K,END
ONDAS=[1990,1993,1997,2001,2005,2009,2013,2017,2021]
_=None
BLS={'CID':[-.830,-.597,-.609,-.399,-.407,-.191,-.217,-.129,-.014],'DEM':[.716,.671,.789,.717,.666,.635,.793,.739,.431],
'MDB':[-.069,-.022,.063,.151,.116,.054,.179,.385,.137],'NOVO':[_]*8+[.711],'PCDOB':[-.995,-.946,-.966,-.898,-.743,-.732,-.744,-.737,-.822],
'PDT':[-.542,-.447,-.541,-.490,-.353,-.374,-.336,-.405,-.356],'PL':[.574,.643,.627,.422,.416,.328,.409,.434,.493],'PODE':[_]*7+[.269,.386],
'PP':[.881,.734,.853,.789,.674,.528,.610,.577,.510],'PP_ANTIGO':[_,.339]+[_]*7,'PROS':[_]*7+[.020,.032],
'PSB':[-.757,-.746,-.662,-.631,-.537,-.490,-.428,-.171,-.427],'PSC':[_]*7+[.541,.596],'PSD':[_]*6+[.373,.399,.296],
'PSDB':[-.309,-.225,.162,.179,.141,.087,.219,.477,.157],'PSL':[_]*8+[.803],'PSOL':[_]*5+[-.958,-.968,-.898,-.874],
'PT':[-.931,-.830,-.881,-.793,-.525,-.534,-.532,-.668,-.691],'PTB':[.487,.482,.572,.459,.375,.276,.323,.198,.455],
'PV':[_]*5+[-.267,-.230,-.069,_],'REDE':[_]*7+[-.555,_],'REP':[_]*7+[.425,.550]}
# siglas da base -> linha da tabela C1 (mudanças de nome e sucessões)
SIGLA={'PT':'PT','PSB':'PSB','PDT':'PDT','PCdoB':'PCDOB','PSOL':'PSOL','REDE':'REDE','PPS':'CID','PMDB':'MDB','MDB':'MDB','PSDB':'PSDB','PV':'PV','PROS':'PROS',
'PFL':'DEM','DEM':'DEM','PDS':'PP','PPB':'PP','PP':'PP','PTB':'PTB','PL':'PL','PR':'PL','PSD':'PSD','PSL':'PSL','PRB':'REP','Republicanos':'REP','NOVO':'NOVO','PODE':'PODE','PSC':'PSC','PTR':'PP_ANTIGO'}
# fora da tabela: União Brasil (fusão de DEM e PSL, ambos à direita) e Patriota (direita em Bolognesi, Ribeiro e Codato, 2023)
FORA={'União Brasil':'Direita','Patriota':'Direita'}
def corte(x): return 'Esquerda' if x<-.25 else 'Direita' if x>.25 else 'Centro'
def media(p):
    v=[x for x in BLS[SIGLA[p]] if x is not None];return sum(v)/len(v)
def bloco(p):
    if p in('Sem partido','Não localizado'): return p
    return FORA.get(p) or corte(media(p))
def bloco_onda(p,d):
    """Alternativa: usa a onda da legislatura em curso (só para teste de sensibilidade)."""
    if p in('Sem partido','Não localizado') or p in FORA: return bloco(p)
    i=min(8,max(0,(d.year-1987)//4));v=BLS[SIGLA[p]]
    j=min((j for j in range(9) if v[j] is not None),key=lambda j:abs(j-i));return corte(v[j])
_S=[(r[0],r[6],r[7] if isinstance(r[7],D.datetime) else END,r[5]) for r in wb['Nomeações'].iter_rows(min_row=2,values_only=True) if r[0] and r[9]=='Sim']
def partidos(d): return C.Counter({n:p for n,a,b,p in _S if a<=d<b}.values())
_L=C.Counter(r[5] for r in wb['Lula 4 (anunciados)'].iter_rows(min_row=2,values_only=True) if r[0])
KP=[(g,d,partidos(d)) for g,d,k in K[:-1]]+[('Lula 4',END,_L)]
