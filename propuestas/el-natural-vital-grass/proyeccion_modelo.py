import json
SC={
 'conservador':dict(pauta=400000,cpl=3000,org0=40,orgstep=25,shots=200,capt=.25,conv=.08,subs=.20,churn=.15),
 'base':dict(pauta=600000,cpl=2200,org0=60,orgstep=40,shots=300,capt=.30,conv=.12,subs=.25,churn=.12),
 'optimista':dict(pauta=900000,cpl=1600,org0=80,orgstep=60,shots=450,capt=.35,conv=.16,subs=.30,churn=.10),
}
TICKET=30000; SUB=48000; SHOTCOST=1200
FEES=[550000,900000]+[1400000]*10
out={}
for k,p in SC.items():
  subs=0; rows=[]; T=dict(leads=0,clientes=0,fact=0,inv=0,pauta=0,fees=0,sampling=0)
  for m in range(1,13):
    pauta=p['pauta'] if m>=3 else 0
    lp=pauta/p['cpl']
    lo=0 if m==1 else p['org0']+p['orgstep']*(m-2)
    shots=p['shots'] if m>=3 else 0
    le=shots*p['capt']
    leads=lp+lo+le
    cli=leads*p['conv']
    subs=subs*(1-p['churn'])+cli*p['subs']
    fact=cli*TICKET+subs*SUB
    inv=FEES[m-1]+pauta+shots*SHOTCOST
    rows.append(dict(mes=m,leads=round(leads),clientes=round(cli),subs=round(subs),fact=round(fact),inv=round(inv)))
    T['leads']+=leads;T['clientes']+=cli;T['fact']+=fact;T['inv']+=inv;T['pauta']+=pauta;T['fees']+=FEES[m-1];T['sampling']+=shots*SHOTCOST
  T['subs12']=subs; T['com']=T['fact']*.10; T['lead100k']=100000/p['cpl']
  out[k]=dict(rows=rows,T={a:round(b) for a,b in T.items()})
  print(k,{a:round(b) for a,b in T.items()}); print([ (r['mes'],r['leads'],r['clientes'],r['subs'],r['fact']) for r in rows])
json.dump(out,open('/tmp/claude-0/s/006567560541/scratchpad/proy.json','w'))
