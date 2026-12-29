"""Datos FICTICIOS de un proyecto industrial de montaje de un horno ('Proyecto Horno Demo'). No corresponde a ningún proyecto real.
Genera: tareas (WBS) con plan vs real y avance semanal. Semilla fija."""
import numpy as np, pandas as pd
rng=np.random.default_rng(11)
areas={"Obra civil":(14,28000,0.0),"Montaje mecánico":(26,41000,0.12),"Refractario":(18,36000,0.22),"Eléctrico":(20,22000,0.08),"Instrumentación":(16,18000,0.10),"Puesta en marcha":(10,15000,0.05)}
start0=pd.Timestamp("2025-02-03"); rows=[]; tid=1
offset={"Obra civil":0,"Montaje mecánico":28,"Refractario":84,"Eléctrico":70,"Instrumentación":126,"Puesta en marcha":196}
for a,(n,budget,delay_bias) in areas.items():
    for i in range(n):
        ps=start0+pd.Timedelta(days=int(offset[a]+i*rng.integers(3,9))); dur=int(rng.integers(5,18)); pe=ps+pd.Timedelta(days=dur)
        pc=round(budget/n*rng.uniform(.6,1.4),2); ph=int(dur*rng.integers(18,40))
        slip=rng.normal(delay_bias*dur*2.2,2.0); cost_over=rng.normal(1+delay_bias*.9,.07)
        if a=="Refractario" and i<6: slip+=8; cost_over+=.18          # curado/material tardío
        if a=="Montaje mecánico" and 8<=i<=14: slip+=5               # proveedor de equipos
        as_=ps+pd.Timedelta(days=int(max(0,rng.normal(slip*.4,1.5)))); ae=pe+pd.Timedelta(days=int(round(slip)))
        if ae<=as_: ae=as_+pd.Timedelta(days=dur)
        rework=float(np.clip(rng.normal(0.03+delay_bias*.35,0.015),0,.4))
        rows.append((f"T{tid:03d}",a,f"{a} - actividad {i+1}",ps.date(),pe.date(),as_.date(),ae.date(),pc,round(pc*cost_over,2),ph,int(ph*(1+delay_bias*1.2+rng.normal(0,.05))),round(rework,3)))
        tid+=1
t=pd.DataFrame(rows,columns=["task_id","area","task","planned_start","planned_end","actual_start","actual_end","planned_cost","actual_cost","planned_hours","actual_hours","rework_rate"])
t.to_csv("data/tasks.csv",index=False)
# Avance semanal (valor planificado vs ganado vs costo real) hasta el corte
cut=pd.Timestamp("2025-08-25"); weeks=pd.date_range(start0,t.planned_end.max()+pd.Timedelta(days=7),freq="7D"); w=[]
for d in weeks:
    pv=ev=ac=0.0
    for r in t.itertuples():
        ps,pe,as_,ae=map(pd.Timestamp,(r.planned_start,r.planned_end,r.actual_start,r.actual_end))
        pv+=r.planned_cost*np.clip((d-ps)/(pe-ps),0,1)
        prog=np.clip((d-as_)/(ae-as_),0,1) if d>=as_ else 0
        ev+=r.planned_cost*prog; ac+=r.actual_cost*prog
    w.append((d.date(),round(pv,2),round(ev,2) if d<=cut else None,round(ac,2) if d<=cut else None))
pd.DataFrame(w,columns=["week","planned_value","earned_value","actual_cost"]).to_csv("data/weekly_progress.csv",index=False)
print(len(t),"tareas | presupuesto",round(t.planned_cost.sum()),"| costo real",round(t.actual_cost.sum()))
