"""Dashboard v2 (diseño ejecutivo). Datos FICTICIOS (Proyecto Horno Demo). Ejecutar desde la raíz del repo."""
import json, sys, pandas as pd, numpy as np, matplotlib.dates as md; sys.path.insert(0,"dashboard"); from style import *
k=json.load(open("analysis/kpis.json")); g=pd.read_csv("analysis/area_summary.csv").sort_values("cost_var_pct"); w=pd.read_csv("data/weekly_progress.csv",parse_dates=["week"])
fig,bg=new()
header(bg,"03 · Operations & Planning Analytics",f"El cronograma va al día (SPI {k['SPI']:.2f}), pero cada \\$1 de avance cuesta \\${1/k['CPI']:.2f}".replace(".",","),
 f"Proyecto Horno Demo (ficticio) · montaje industrial · corte {k['cut_date']} · datos sintéticos, ver README")
kpis(bg,[("Presupuesto (BAC)",f"\\${k['BAC']/1e3:.0f}K","línea base del proyecto",BLUE),("SPI · cronograma",f"{k['SPI']:.2f}","en plan",TEAL),
 ("CPI · costo",f"{k['CPI']:.2f}","▼ 11% menos eficiente de lo planeado",RED),("Proyección de cierre",f"\\${k['EAC']/1e3:.0f}K",f"▲ {-k['VAC_pct']:.0f}% sobre el presupuesto",RED)])
ax=panel(fig,bg,60,370,1060,530,"Curva S: planificado, ganado y costo real (miles USD)","El costo real se separa del valor ganado desde mayo; el cronograma no lo muestra")
cut=pd.Timestamp(k["cut_date"]); ax.plot(w.week,w.planned_value/1e3,color=MUT,lw=2.4,ls="--",label="Planificado (PV)"); ax.plot(w.week,w.earned_value/1e3,color=TEAL,lw=3.2,label="Ganado (EV)"); ax.plot(w.week,w.actual_cost/1e3,color=RED,lw=3.2,label="Costo real (AC)")
ax.axvline(cut,color=AMB,lw=1.2,ls=":"); grid(ax); ax.xaxis.set_major_formatter(md.DateFormatter("%b")); ax.xaxis.set_major_locator(md.MonthLocator()); ax.legend(frameon=False,labelcolor=MUT,loc="upper left",fontsize=11.5)
note(ax,(cut,k["AC"]/1e3),(cut+pd.Timedelta(days=-20),k["AC"]/1e3*0.30),f"Al corte: AC \\${k['AC']/1e3:.0f}K vs EV \\${k['EV']/1e3:.0f}K\nbrecha de \\${(k['AC']-k['EV'])/1e3:.0f}K",RED)
ax=panel(fig,bg,1144,370,716,530,"Desviación de costo por área vs plan (%)","Refractario concentra casi la mitad del sobrecosto total",pad=(170,86,50,34))
ax.barh(g.area,g.cost_var_pct,color=[RED if v>15 else (AMB if v>8 else BLUE) for v in g.cost_var_pct],height=.58)
for i,(v,d) in enumerate(zip(g.cost_var_pct,g.avg_delay)): ax.text(v+.6,i,f"+{v:.0f}%  ·  {d:.0f} d".replace(".",","),va="center",color=TXT,fontsize=12,fontweight="bold")
ax.set_xlim(0,45); ax.set_xticks([]); ax.tick_params(labelsize=12.5,colors=TXT)
strip(bg,"Qué haría",f"1) Auditar la causa raíz de horas y retrabajo en Refractario ({k['ref_share_of_overrun']:.0f}% del sobrecosto).   2) Alerta si CPI < 0,95.   3) Reportar costo, no solo fechas.")
footer(bg,"Datos sintéticos generados con data/generate_data.py (semilla fija). Etiquetas de barras: desviación de costo · retraso medio en días.")
fig.savefig("dashboard/operations_dashboard.png",dpi=100,facecolor=BG)
