import sqlite3, json, pandas as pd
t=pd.read_csv("data/tasks.csv",parse_dates=["planned_start","planned_end","actual_start","actual_end"]); w=pd.read_csv("data/weekly_progress.csv",parse_dates=["week"])
con=sqlite3.connect(":memory:"); t.assign(**{c:t[c].dt.strftime("%Y-%m-%d") for c in ["planned_start","planned_end","actual_start","actual_end"]}).to_sql("tasks",con,index=False); w.assign(week=w.week.dt.strftime("%Y-%m-%d")).to_sql("weekly",con,index=False)
t["delay"]=(t.actual_end-t.planned_end).dt.days
g=t.groupby("area").agg(tasks=("task_id","count"),planned_cost=("planned_cost","sum"),actual_cost=("actual_cost","sum"),planned_hours=("planned_hours","sum"),actual_hours=("actual_hours","sum"),avg_delay=("delay","mean"),rework=("rework_rate","mean"))
g["cost_var_pct"]=(g.actual_cost/g.planned_cost-1)*100; g["hours_var_pct"]=(g.actual_hours/g.planned_hours-1)*100; g["rework"]*=100
g=g.sort_values("cost_var_pct",ascending=False); g.to_csv("analysis/area_summary.csv")
l=w.dropna().iloc[-1]; bac=t.planned_cost.sum(); spi=l.earned_value/l.planned_value; cpi=l.earned_value/l.actual_cost
eac=bac/cpi
ref=g.loc["Refractario"]
k={"BAC":bac,"PV":l.planned_value,"EV":l.earned_value,"AC":l.actual_cost,"SPI":spi,"CPI":cpi,"EAC":eac,"VAC":bac-eac,"VAC_pct":(bac-eac)/bac*100,
   "cut_date":str(l.week.date()),"refractario_cost_var":ref.cost_var_pct,"refractario_hours_var":ref.hours_var_pct,"refractario_delay":ref.avg_delay,"refractario_rework":ref.rework,
   "ref_share_of_overrun":float((ref.actual_cost-ref.planned_cost)/(g.actual_cost-g.planned_cost).sum()*100),
   "tasks_late_pct":float((t.delay>0).mean()*100),"rework_avg":float(t.rework_rate.mean()*100),"overrun_total":float(t.actual_cost.sum()-bac)}
json.dump(k,open("analysis/kpis.json","w"),indent=2,default=float); print(json.dumps(k,indent=1,default=float)); print(g.round(1))
sq=pd.read_sql("SELECT ROUND(earned_value/actual_cost,3) cpi FROM weekly WHERE earned_value IS NOT NULL ORDER BY week DESC LIMIT 1",con).cpi[0]; assert abs(sq-round(cpi,3))<1e-9; print("OK SQL==pandas")
