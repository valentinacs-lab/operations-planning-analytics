-- SQLite. Tablas: tasks (data/tasks.csv), weekly (data/weekly_progress.csv)
-- 1) Desviación de costo, horas y retraso por área
SELECT area, COUNT(*) tasks, ROUND(SUM(planned_cost)) planned_cost, ROUND(SUM(actual_cost)) actual_cost,
 ROUND((SUM(actual_cost)*1.0/SUM(planned_cost)-1)*100,1) cost_var_pct,
 ROUND((SUM(actual_hours)*1.0/SUM(planned_hours)-1)*100,1) hours_var_pct,
 ROUND(AVG(julianday(actual_end)-julianday(planned_end)),1) avg_delay_days,
 ROUND(AVG(rework_rate)*100,1) rework_pct
FROM tasks GROUP BY area ORDER BY cost_var_pct DESC;
-- 2) Tareas con mayor retraso
SELECT task_id, area, ROUND(julianday(actual_end)-julianday(planned_end)) delay_days, ROUND(actual_cost-planned_cost) cost_overrun
FROM tasks ORDER BY delay_days DESC LIMIT 10;
-- 3) Indicadores de valor ganado a la fecha de corte
SELECT week, planned_value pv, earned_value ev, actual_cost ac, ROUND(earned_value/planned_value,3) spi, ROUND(earned_value/actual_cost,3) cpi
FROM weekly WHERE earned_value IS NOT NULL ORDER BY week DESC LIMIT 1;
