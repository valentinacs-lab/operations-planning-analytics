# 03 · Operations & Planning Analytics

> **Datos ficticios.** El "Proyecto Horno Demo" es un caso inventado y los datos son sintéticos (`data/generate_data.py`, semilla fija). No corresponde a ningún proyecto, empresa o cliente real.

![Dashboard](dashboard/operations_dashboard.png)

## Problema de negocio
Un proyecto industrial de montaje (obra civil, montaje mecánico, refractario, eléctrico, instrumentación y puesta en marcha) reporta avance físico "en línea". La gerencia pregunta: **¿vamos a cerrar dentro del presupuesto y qué área explica las desviaciones?**

## Datos
| Archivo | Contenido |
|---|---|
| `data/tasks.csv` | 104 actividades: fechas planificadas y reales, costo y horas planificados y reales, tasa de retrabajo (resultado simulado del proyecto completo) |
| `data/weekly_progress.csv` | Valor planificado (PV) semanal; valor ganado (EV) y costo real (AC) hasta el corte del 25-ago-2025 |

Origen: sintético, con patrones incluidos a propósito (curado y suministro tardío en Refractario, proveedor de equipos en Montaje mecánico).

## Herramientas y metodología
Python, SQL (SQLite) y DAX. Se aplicó **gestión del valor ganado (EVM)**: SPI, CPI, EAC (= BAC / CPI) y VAC; más desviación de costo y horas, retraso y retrabajo por área. Validación SQL vs pandas en `analysis/analysis.py`.

## Hallazgos
1. **El cronograma no alertó:** SPI ≈ 1,00 al corte, pero **CPI 0,89** (cada $1 de avance cuesta $1,12).
2. **Proyección de cierre $183K vs presupuesto $163K (+12%).** El costo final simulado del proyecto fue $181,8K: la proyección al corte ya anticipaba el sobrecosto.
3. **Refractario concentra 49% del sobrecosto:** costo +26%, horas +29%, retraso medio 8,4 días y retrabajo de 10% (el más alto).
4. Montaje mecánico e Instrumentación: sobrecosto de ~12% con retrasos menores.

## Recomendaciones
- Auditar la causa raíz del retrabajo en Refractario (curado, material, mano de obra).
- Fijar un umbral de alerta (CPI < 0,95 → escalamiento) y reprogramar con holgura de costo.
- Reportar CPI y retrabajo semanalmente, no solo avance físico.

## Reproducir
```bash
pip install -r requirements.txt
python data/generate_data.py && python analysis/analysis.py && python dashboard/build_dashboard.py
```

## Limitaciones
Los resultados son sintéticos; el valor ganado se calcula con avance lineal por actividad. Es un ejercicio para mostrar proceso y criterio analítico, no una evaluación de un proyecto real.
