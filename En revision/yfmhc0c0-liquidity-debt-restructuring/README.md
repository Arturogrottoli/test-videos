# yfmhc0c0 — 13-Week Liquidity Assessment

Guion para grabar la tarea **yfmhc0c0** en **Google Colab** (app principal), con **Firefox** como app de apoyo, en una sola toma.

> **Goal:** *Reconstruct and stress-test the 13-week liquidity position of a simulated mid-sized company facing tightening cash availability, customer payment delays, and upcoming debt obligations. Deliver an auditable weekly liquidity model, scenario comparisons, and a justified financing action plan that maintains minimum cash requirements while respecting contractual borrowing limits.*

**Duración estimada: ~29:29, con 34% de tipeo** (tipeando a 135 car./min; ya cuenta los números leídos en palabras). Límite absoluto: 30:00. Si tipeás a 120 car./min da ~30:43 y 36%: practicá hasta tipear cada tramo en el tiempo indicado.

**Punto de partida al grabar:** el notebook **liquidity_assessment** tiene la **celda 1 ya escrita** y los cinco CSV ya están subidos en el panel **Files** de Colab. La celda 1 es solo preparación: librerías, lectura de los CSV, la fecha de la semana 1, la fila del revolver, cinco fórmulas auxiliares (semana, caja de cierre, AR elegible con tope por cliente, base de préstamo y faltante hasta el mínimo) y las funciones `export()` y `summary()`. **Todo lo demás se tipea en vivo** (celdas 2 a 8). En el video se dice que la celda 1 estaba escrita y por qué.

**Reglas que cumple (iguales a las otras tareas):**

- **Ningún CSV de entrada se sobrescribe.** Los cinco entregables tienen nombres nuevos.
- Cada acción del mouse tiene su frase 🖱️ con qué, dónde y por qué.
- Nunca se habla y se tipea a la vez; ningún tramo de tipeo pasa de 45 s.
- Máximo 30 min y tipeo ≤35%.

---

## Cronograma

| # | Bloque | Fase | Celda | TIME | Duración |
| - | ------ | ---- | ----- | ---- | -------- |
| 0 | Opening | — | — | 0:00–1:33 | 1:33 |
| 1 | Celda 1: carga y contratos | 1. Data reconstruction | 1 | 1:33–4:10 | 2:37 |
| 2 | Phase 1: caja libre real | 1. Data reconstruction | 2 | 4:10–6:42 | 2:32 |
| 3 | Phase 2: confiabilidad de los cobros | 2. Cash flow reliability | 3 | 6:42–9:17 | 2:35 |
| 4 | Phase 3: forecast de 13 semanas | 3. 13-week forecast | 4 | 9:17–14:41 | 5:24 |
| 5 | Phase 4: capacidad real de endeudamiento | 4. Financing alternatives | 5 | 14:41–18:41 | 3:59 |
| 6 | Phase 4–5: estrategias y estrés | 4–5. Strategies and stress | 6 | 18:41–23:44 | 5:03 |
| 7 | Phase 5: faltante bajo estrés y ajuste | 5. Mitigation and validation | 7 | 23:44–25:38 | 1:54 |
| 8 | Phase 5: resumen, validación y archivos | 5. Validation | 8 | 25:38–28:21 | 2:43 |
| 9 | Epilogue | — | — | 28:21–29:29 | 1:08 |
| | **Total** | | | | **~29:29** |

*(Calculado con 130 palabras/min de narración, 135 caracteres/min de tipeo en silencio, todo sumado, más ~20 s de navegación y ejecución por bloque.)*

---

## Archivos

**Input files** (sintéticos, generados con IA antes de grabar; fecha de corte viernes 2026-11-20, semana 1 = lunes 2026-11-23):

| Archivo | Filas | Columnas clave | Qué tiene |
| ------- | ----- | -------------- | --------- |
| `bank_transactions.csv` | 163 | `txn_id, date, account_id, account_type, description, reference, amount, status` | 5 filas duplicadas ($202,453 de caja inflada); 3 cheques emitidos sin compensar (−$64,150); una cuenta restringida (reserva de deuda, $381,900) |
| `accounts_receivable.csv` | 456 | `invoice_id, customer, invoice_date, due_date, amount, status, paid_date` | Historial pagado desde marzo, 69 facturas abiertas ($2,025,511) y 2 en disputa ($47,767). Northwind es el 46% de lo abierto y paga con 26,5 días de mora |
| `accounts_payable.csv` | 46 | `bill_id, vendor, category, bill_date, due_date, amount, critical, max_extension_days` | El 62% es con proveedores críticos (0 días de extensión); el resto acepta 21 o 28 días |
| `debt_facilities.csv` | 3 | `facility_id, commitment, drawn, interest_rate, …, advance_rate, reserve, min_unrestricted_cash, max_leverage, ltm_ebitda` | Revolver de $1,200,000 (usado $750,000), term loan y préstamo de equipos. Caja mínima $500,000, apalancamiento máximo 3.5x |
| `operating_forecast.csv` | 65 | `week, week_start, category, customer, amount, discretionary` | La gerencia proyecta los cobros de ventas nuevas sin mora; $179,000 de gasto discrecional; servicio de deuda de las tres líneas |

**Output files** (los genera `export()`, que llama `summary()` en la celda 8):

| Archivo | Qué contiene | Se calcula en |
| ------- | ------------ | ------------- |
| `reconciled_cash_position.csv` | Caja por tipo de cuenta y estado, sin duplicados | Celda 2 |
| `13_week_liquidity_forecast.csv` | Por semana: salidas, entradas y caja de cierre | Celda 4 |
| `borrowing_base_analysis.csv` | AR elegible, base de préstamo, margen del compromiso y del covenant, y base de préstamo bajo estrés | Celda 5 |
| `scenario_comparison.csv` | Caja de cierre semanal de los seis escenarios y del ajustado | Celdas 6 y 7 |
| `liquidity_risk_report.csv` | Giro y apalancamiento; primera semana bajo el mínimo; disponibilidad, margen de préstamo y de covenant bajo estrés; caja mínima y semana bajo estrés; faltante; diferimiento del TL-01; y cinco supuestos a monitorear | Celda 8 |

Y el notebook: **`liquidity_assessment.ipynb`**, con el resumen ejecutivo y los controles que imprime `summary()` en la celda 8.

**Dónde está cada restricción del Goal:** todas en la fila `RCF-01` de `debt_facilities.csv`: `min_unrestricted_cash` (500,000), `commitment` (1,200,000), `max_leverage` (3.5) con `ltm_ebitda`, y `advance_rate`, `reserve` y `drawn` para la base de préstamo.

**Supuesto documentado:** el archivo no trae límite de concentración. Northwind es el 46% del AR abierto, así que se aplica un **tope de 25% por cliente**, un criterio estándar de los préstamos respaldados por cuentas a cobrar. Se dice en voz alta. En el caso normal no cambia la capacidad, porque manda el covenant ($235,000).

**Revisión (pedido del revisor):** antes, `credit` y `credit_stress` usaban la misma capacidad de $235,000. Ahora el estrés también ajusta el crédito: si Northwind se atrasa, el banco **baja el límite de concentración de 25% a 10%**. La base de préstamo cae a **$136,858**, que pasa a ser el límite que manda. Solo el 61% del giro de $225,000 queda disponible. Con eso, el plan estresado baja a **$430,767 en la semana 11** (faltan $69,233). El ajuste: acordar ya con First Harbor Bank diferir **$75,000 de la cuota de $168,000 del TL-01** de la semana 8. Así el mínimo estresado queda en **$505,767**, sin deuda nueva. El apalancamiento bajo estrés queda en 3.41x (margen de covenant: $98,142).

**Cómo cubre cada fase del prompt:**

| Fase | Celdas | Qué produce |
| ---- | ------ | ----------- |
| 1. Financial data reconstruction | 1, 2 | Duplicados detectados; caja libre de $525,938 (sin duplicados, con cheques pendientes, sin la cuenta restringida) |
| 2. Cash flow reliability | 3 | Mora mediana de los últimos 90 días por cliente: Northwind 26,5 días |
| 3. 13-week forecast | 4 | Entradas, salidas y cierre por semana. Debajo del mínimo desde la semana 1; piso de $301,347 en la semana 9 (déficit de $198,653) |
| 4. Financing alternatives | 5, 6 | Capacidad real $235,000 (manda el covenant); bajo estrés, $136,858 (manda la base de préstamo). Seis escenarios comparados |
| 5. Mitigation and validation | 6, 7, 8 | Plan combinado: postergar, estirar y girar $225,000. Mínimo $710,707; apalancamiento 3.49x. Con estrés, $430,767 → diferir $75,000 del TL-01 → $505,767. Resumen ejecutivo, controles y los cinco CSV exportados |

**Los números que tenés que tener claros:**

| Escenario | Caja mínima en 13 semanas | ¿Cumple $500k? | Decisión |
| --------- | ------------------------- | -------------- | -------- |
| `base` (no hacer nada) | $301,347 | No | Hay que actuar |
| `credit` (girar toda la capacidad, $235k) | $536,347 | Sí | Rechazado: no aguanta el estrés |
| `credit_stress` (Northwind 2 semanas más tarde y capacidad de $136,858) | $250,306 | No | Prueba del rechazo |
| `levers` (postergar discrecional + estirar proveedores no críticos) | $485,707 | No | Rechazado: no alcanza solo |
| `combined` (palancas + giro de $225k) | $710,707 | Sí | **Elegido** |
| `stress` (combinado con Northwind 2 semanas más tarde; solo se pueden girar $136,858) | $430,767 (semana 11) | No | Falta $69,233 |
| `adjusted` (stress + diferir $75,000 del TL-01 de la semana 8) | $505,767 | Sí | **El plan aguanta con el ajuste** |

---

## Cómo leer este guion

Cada bloque tiene:

- **TIME:** inicio, fin y duración.
- **WHAT I DO:** la acción, en orden.
- **WHERE:** dónde está en pantalla.
- **SAY:** lo que decís, en inglés, intercalado con el código:
  - 🖱️ = lo decís **mientras hacés** la acción con el mouse: qué, dónde y por qué.
  - 🗣️⌨️ = lo decís **con las manos fuera del teclado**, y **después** tipeás el bloque de abajo **en silencio**.
  - 🟢 = lo decís con el mouse quieto: qué muestra el resultado y qué decidís.
- **WHY:** el criterio técnico, para vos. **Ya está dentro de lo que decís**; no se lee aparte.
- **EXPECTED RESULT:** qué tiene que aparecer.
- **VERIFY BEFORE CONTINUING:** qué controlar antes de pasar al bloque siguiente.
- 📘 = qué hace cada línea, en inglés. Es para vos: **no se lee**.

---

## Estrategia de tiempo y tipeo

| | Cantidad | Tiempo |
| - | -------- | ------ |
| Tipeo en vivo (celdas 2 a 8) | 1.336 caracteres | ~9,9 min a 135 car./min (~11,1 a 120) |
| Narración | ~2.113 palabras | ~16,3 min |
| Navegación y ejecución | 10 bloques | ~3,3 min |
| **Total** | | **~29:29** (~30:43 si tipeás a 120 car./min) |

**Tipeo: ~34% del video a 135 car./min** (~36% a 120).

**Reglas de tipeo:**

1. **Nunca hablar y tipear al mismo tiempo.** Frase 🗣️⌨️ con las manos quietas → bloque en silencio.
2. **Ningún tramo pasa de 45 segundos.** Las líneas largas de las celdas 4, 5 y 6 se tipean en dos tramos, **sin Enter** entre ellos.
3. **Nada de tipeo extra:** ni comentarios ni `print` de prueba.
4. **Sin autocompletado.** Si aparece una caja de sugerencias, Escape.
5. **Comillas y corchetes:** si Colab cierra solo `"`, `(`, `[` o `{`, seguí tipeando igual: al escribir el de cierre, Colab lo salta.

---

## La regla del mouse y del teclado

1. El mouse **solo se mueve con una frase 🖱️**. Mientras tipeás, soltalo.
2. Al terminar una acción, el cursor queda **quieto en el margen derecho**.
3. **Primero la frase, después el movimiento o el tipeo.**
4. **Repetí el número de celda al menos una vez por minuto.** Las frases ya lo hacen.
5. Para agregar una celda: **+ Code**, arriba a la izquierda de la barra de Colab, debajo del menú.
6. Frases comodín:
   - *"I'm scrolling down inside the output of cell N, to see the last rows."*
   - *"I'm clicking at the end of line N in cell N, to fix a typo."*
   - *"I'm pressing Escape to close the suggestion box, because I type everything by hand."*
   - *"I'm waiting for cell N to finish; the spinner on its left is still running."*

---

## Guion de grabación

### Bloque 0. Opening

**TIME:** 0:00–1:33 (1:33)

**WHAT I DO:** hablar con la descripción de la tarea en pantalla → pasar a la segunda pestaña (Colab) → abrir el panel Files.

**WHERE:** Firefox, pestaña 1 (descripción). Pestaña 2, arriba en la barra de pestañas de Firefox (Colab). Ícono de carpeta en la barra lateral izquierda de Colab.

**SAY:**

> 🟢 I will be beginning my task soon. A mid-sized company is running short of cash: customers pay late, and debt payments are coming. I'm building its 13-week (thirteen-week) liquidity forecast, and a financing plan that keeps 500 (five hundred) thousand dollars of free cash without breaking its loan limits.

> 🟢 The constraints: a 1.2 (one point two) million dollar revolver, but only what the borrowing base and a 3.5 (three point five) times leverage covenant allow. I'll deliver five CSV files: cash position, forecast, borrowing base, scenarios, and a risk report.

> 🖱️ I'm clicking the second tab at the top of Firefox, to leave the task description and open my Colab notebook, liquidity assessment.

> 🖱️ I'm clicking the folder icon in Colab's left sidebar, to open the Files panel and show my inputs.

> 🖱️ I'm pointing at the five CSV files in the Files panel: bank transactions, receivables, payables, debt facilities and the operating forecast. They're synthetic, generated with AI, and I never overwrite them.

**WHY:** en menos de un minuto y medio el revisor ve el objetivo, las restricciones del contrato, los cinco inputs y los cinco entregables.

**EXPECTED RESULT:** el notebook con la celda 1 escrita (sin ejecutar) y el panel Files abierto con los cinco CSV.

**VERIFY BEFORE CONTINUING:** están los cinco archivos y no hay ningún otro CSV en Files.

---

### Bloque 1. Celda 1: carga y contratos

**TIME:** 1:33–4:10 (2:37)

**WHAT I DO:** señalar cada grupo de líneas de la celda 1 (ya escrita) → Run → señalar la salida.

**WHERE:** celda 1, la única del notebook, a la derecha del panel Files. Botón Run (triángulo) a la izquierda de la celda.

**Celda 1 (ya escrita antes de grabar, no se tipea):**

```python
import pandas as pd
import numpy as np
b = pd.read_csv("bank_transactions.csv", parse_dates=["date"])
ar = pd.read_csv("accounts_receivable.csv", parse_dates=["invoice_date", "due_date", "paid_date"])
ap = pd.read_csv("accounts_payable.csv", parse_dates=["bill_date", "due_date"])
debt = pd.read_csv("debt_facilities.csv")
op = pd.read_csv("operating_forecast.csv")
W1 = pd.Timestamp("2026-11-23")
r = debt.iloc[0]
W = lambda s: (s - W1).dt.days.clip(0) // 7 + 1
c = lambda x: cash0 + x.groupby("week").amount.sum().loc[:13].cumsum()
E = lambda lim: o.groupby("customer").amount.sum().clip(upper=o.amount.sum() * lim).sum()
B = lambda e: round(r.advance_rate * e - r.reserve - r.drawn, 2)
G = lambda s: np.ceil((500000 - s.min()) / 25000) * 25000

def export():
    pos.round(2).to_csv("reconciled_cash_position.csv")
    fc.rename(int).round(2).to_csv("13_week_liquidity_forecast.csv")
    bba.round(2).rename("amount").to_csv("borrowing_base_analysis.csv")
    t.rename(int).round(2).to_csv("scenario_comparison.csv")
    pd.concat([k.round(4), K.round(4), pd.Series(MONITOR)]).rename("value").to_csv("liquidity_risk_report.csv")

MONITOR = {"monitor_northwind": "Northwind Retail collections: 46% of open receivables and the slowest payer",
           "monitor_borrowing_base": "Lender concentration limit and advance rate on the revolver borrowing base",
           "monitor_covenant": "LTM EBITDA used in the 3.5x leverage covenant",
           "monitor_tl01": "Agreement with First Harbor Bank to defer part of the week 8 TL-01 payment",
           "monitor_suppliers": "Extended payment terms with non-critical suppliers"}

def summary():
    global K
    d0 = min(x, a)
    tl = debt.set_index("facility_id").scheduled_payment["TL-01"]
    K = pd.Series({"base_first_week_below_min": int((t.base < 500000).idxmax()),
                   "revised_availability": a,
                   "draw_accessible": d0,
                   "draw_accessible_share": d0 / x,
                   "borrowing_headroom_base_plan": cap - x,
                   "borrowing_headroom_stress": a - d0,
                   "stress_min_cash": t.stress.min(),
                   "stress_min_week": int(t.stress.idxmin()),
                   "stress_shortfall": max(0, 500000 - t.stress.min()),
                   "stress_leverage": (debt.drawn.sum() + d0) / r.ltm_ebitda,
                   "covenant_headroom_stress": r.max_leverage * r.ltm_ebitda - debt.drawn.sum() - d0,
                   "tl01_deferral": y,
                   "adjusted_min_cash": t.adjusted.min()})
    f0 = "${:,.0f}".format
    print("EXECUTIVE SUMMARY")
    print(f"- Base case: below the $500,000 minimum from week {int(K.base_first_week_below_min)}; low point {f0(t.base.min())} in week {int(t.base.idxmin())}.")
    print(f"- Plan: defer discretionary spend, stretch non-critical suppliers, draw {f0(x)} on RCF-01; leverage {k.leverage:.2f}x; low point {f0(t.combined.min())}.")
    print(f"- Stress: lender cuts the concentration limit from 25% to 10%; availability falls from {f0(cap)} to {f0(a)}: {K.draw_accessible_share:.0%} of the draw.")
    print(f"- Stressed low point {f0(K.stress_min_cash)} in week {int(K.stress_min_week)}: shortfall {f0(K.stress_shortfall)}; leverage {K.stress_leverage:.2f}x vs 3.5x.")
    print(f"- Recommendation: keep the plan and agree now with First Harbor Bank to defer {f0(y)} of the {f0(tl)} TL-01 payment due in week 8;")
    print(f"  with it, the stressed low point is {f0(K.adjusted_min_cash)}. Monitor Northwind, the borrowing base terms and covenant EBITDA.")
    print("CHECKS:", all([K.adjusted_min_cash >= 500000, t.combined.min() >= 500000, k.leverage <= r.max_leverage,
                         K.stress_leverage <= r.max_leverage, x <= cap, a <= x, y <= tl, len(t) == 13]))
    export()

for n, d in {"bank": b, "ar": ar, "ap": ap, "debt": debt, "op": op}.items():
    print(n, d.shape, "| duplicate rows:", d.duplicated().sum())
debt.set_index("facility_id").T
```

**SAY:**

> 🖱️ I'm pointing at cell one. I wrote it before recording because it's only setup: libraries, the five files, and small helpers. That cuts my typing time, so I can spend more of this video explaining the analysis. Every financial decision after it I type live.

> 🖱️ I'm pointing at the five read_csv lines, at W1 (W one), the Monday of week one, and at r, the revolver's row.

> 🖱️ I'm pointing at the five helpers: formulas I reuse, so I write them once. W turns a date into a forecast week. c turns flows into weekly closing cash. E caps each customer's receivables, and B applies the revolver's borrowing base terms; I use both in cell five. G is the gap to the 500 (five hundred) thousand minimum, rounded up to 25 (twenty-five) thousand; I use it in cells six and seven.

> 🖱️ I'm pointing at export, the monitoring list and summary at the bottom. They gather the results from the cells I type live into the risk report, print an executive summary with validation checks, and write my five files with new names.

> 🖱️ I'm clicking the Run button on the left of cell one.

> 🖱️ I'm pointing at the bank line under cell one: 5 (five) duplicate rows. The other four files have none.

> 🖱️ I'm pointing at the RCF-01 (R C F zero one) column of the debt table, below the counts.

> 🟢 The revolver has a 1.2 (one point two) million commitment, 750 (seven hundred fifty) thousand already drawn, an 80 (eighty) percent advance rate and a 150 (one hundred fifty) thousand reserve. The covenant is 3.5 (three point five) times leverage on 1.07 (one point zero seven) million of EBITDA, and the minimum cash is 500 (five hundred) thousand.

> 🖱️ I'm pointing at the term loan column: a 168 (one hundred sixty-eight) thousand payment in January, week 8 (eight) of my forecast.

**WHY:** el revisor ve de dónde sale cada restricción: todas están en `debt_facilities.csv`, no inventadas.

**EXPECTED RESULT:**

- `bank (163, 8) | duplicate rows: 5`; los otros cuatro con `duplicate rows: 0`.
- La tabla de deuda: `RCF-01` con `commitment 1200000`, `drawn 750000`, `advance_rate 0.8`, `reserve 150000.0`, `min_unrestricted_cash 500000.0`, `max_leverage 3.5`, `ltm_ebitda 1070000.0`. `TL-01` con `scheduled_payment 168000` y `next_payment_date 2027-01-15`.

**VERIFY BEFORE CONTINUING:** los cinco archivos cargaron (cinco líneas impresas) y aparece la tabla de deuda.

📘 **What each line does** (para vos, no se lee):

- `import pandas as pd` / `import numpy as np`: libraries.
- `b = ...`, `ar = ...`, `ap = ...`, `debt = ...`, `op = ...`: the five inputs, with dates parsed.
- `W1 = pd.Timestamp("2026-11-23")`: Monday of forecast week 1.
- `r = debt.iloc[0]`: the revolver row (RCF-01).
- `W = lambda s: (s - W1).dt.days.clip(0) // 7 + 1`: date → week number; anything already due lands in week 1.
- `c = lambda x: cash0 + x.groupby("week").amount.sum().loc[:13].cumsum()`: weekly closing cash for weeks 1–13 from opening cash `cash0` (defined in cell 2).
- `E = lambda lim: ...`: eligible receivables: open AR per customer capped at `lim` of the total (`o` is defined in cell 4).
- `B = lambda e: round(r.advance_rate * e - r.reserve - r.drawn, 2)`: revolver borrowing base availability for eligible AR `e`.
- `G = lambda s: np.ceil((500000 - s.min()) / 25000) * 25000`: gap between the lowest weekly cash and the 500,000 minimum, rounded up to 25,000.
- `def export(): ...`: writes the five deliverables; `summary()` calls it in cell 8.
- `MONITOR = {...}`: the five treasury assumptions to monitor, added to the risk report.
- `def summary(): ...`: builds the stress metrics `K`, prints the executive summary and the validation checks, then exports; runs in cell 8.
- `for n, d in {...}.items(): print(...)`: shape and exact duplicate rows of each file.
- `debt.set_index("facility_id").T`: debt facilities, one column per facility.

---

### Bloque 2. Phase 1: caja libre real

**TIME:** 4:10–6:42 (2:32)

**WHAT I DO:** + Code → tipear 2 tramos → Run → señalar las tres filas.

**WHERE:** botón **+ Code** arriba a la izquierda; la celda 2 aparece debajo de la salida de la celda 1.

**SAY:**

> 🖱️ I'm clicking plus Code at the top left, to add cell two below the output of cell one.

> 🗣️⌨️ First line of cell two: the reconciled cash position. I drop the duplicated transaction IDs, then add up by account type and status.

```python
pos = b.drop_duplicates("txn_id").groupby(["account_type", "status"]).amount.sum()
```
*(82 caracteres · ~36 s)*

> 🗣️⌨️ Next lines of cell two: opening cash is the operating accounts only, cleared and pending. Then I show the position.

```python
cash0 = pos["operating"].sum()
pos
```
*(34 caracteres · ~15 s)*

> 🖱️ I'm clicking the Run button on the left of cell two.

> 🖱️ I'm pointing at operating cleared under cell two: about 590 (five hundred ninety) thousand dollars.

> 🟢 The raw bank file says about 793 (seven hundred ninety-three) thousand. The about 202 (two hundred two) thousand difference was the duplicated transactions.

> 🖱️ I'm pointing at operating pending: minus about 64 (sixty-four) thousand.

> 🟢 Those are checks I already issued. The money is gone even if the bank hasn't cleared them, so I subtract them. Free cash is about 526 (five hundred twenty-six) thousand dollars.

> 🖱️ I'm pointing at restricted: about 382 (three hundred eighty-two) thousand.

> 🟢 That's the debt service reserve. The lender controls it, so it doesn't count toward the 500 (five hundred) thousand minimum.

**WHY:** tres decisiones de tesorería en una tabla: duplicados fuera, cheques pendientes restados (criterio conservador) y caja restringida excluida.

**EXPECTED RESULT:** `operating cleared 590088.2`, `operating pending -64150.0`, `restricted cleared 381900.0`.

**VERIFY BEFORE CONTINUING:** tres filas. `cash0` vale 525,938.20 (590,088.20 − 64,150).

📘 **What each line does** (para vos, no se lee):

- `pos = b.drop_duplicates("txn_id").groupby(["account_type", "status"]).amount.sum()`: bank balance by account type and status, each transaction counted once.
- `cash0 = pos["operating"].sum()`: opening unrestricted cash, cleared plus pending.
- `pos`: shows the reconciled position.

---

### Bloque 3. Phase 2: confiabilidad de los cobros

**TIME:** 6:42–9:17 (2:35)

**WHAT I DO:** + Code → tipear 2 tramos → Run → señalar tres clientes.

**WHERE:** **+ Code** arriba a la izquierda; la celda 3 aparece debajo de la salida de la celda 2.

**SAY:**

> 🖱️ I'm clicking plus Code at the top left, to add cell three below cell two.

> 🗣️⌨️ First line of cell three: days late for every paid invoice, paid date minus due date.

```python
ar["late"] = (ar.paid_date - ar.due_date).dt.days
```
*(49 caracteres · ~22 s)*

> 🗣️⌨️ Next lines of cell three: the median delay per customer, only for payments in the last 90 (ninety) days. The median ignores one-off outliers, and recent behavior predicts the next weeks better than all of history.

```python
d = ar[ar.paid_date > "2026-08-22"].groupby("customer").late.median()
d
```
*(71 caracteres · ~32 s)*

> 🖱️ I'm clicking the Run button on the left of cell three.

> 🖱️ I'm pointing at Northwind Retail at the bottom of the list under cell three: 26.5 (twenty-six point five) days late.

> 🟢 Northwind is 46 (forty-six) percent of what customers owe us. A delay that big, on that much money, is the biggest risk in this forecast.

> 🖱️ I'm pointing at Harbor Cafe Group and Keystone Office: 17 (seventeen) days each.

> 🖱️ I'm pointing at Lakeside Clinics: half a day. Most customers pay on time.

> 🟢 Management's forecast assumes everyone pays on the due date. I'll replace that with each customer's real delay. And there's no evidence anyone pays early, so I reject accelerating collections as a lever.

**WHY:** el forecast de la gerencia supone cobro en plazo; la evidencia del archivo dice otra cosa. Ajustar con la mora real es el cambio que más mueve la caja.

**EXPECTED RESULT:** 12 clientes; `Northwind Retail 26.5`, `Harbor Cafe Group 17.0`, `Keystone Office 17.0`, `Lakeside Clinics 0.5`.

**VERIFY BEFORE CONTINUING:** Northwind tiene el número más alto.

📘 **What each line does** (para vos, no se lee):

- `ar["late"] = (ar.paid_date - ar.due_date).dt.days`: days late per invoice (in memory only; the file isn't touched).
- `d = ar[ar.paid_date > "2026-08-22"].groupby("customer").late.median()`: median delay per customer over the last 90 days.
- `d`: shows it.

---

### Bloque 4. Phase 3: forecast de 13 semanas

**TIME:** 9:17–14:41 (5:24)

**WHAT I DO:** + Code → tipear 6 tramos → Run → recorrer la tabla.

**WHERE:** **+ Code** arriba a la izquierda; la celda 4 aparece debajo de la salida de la celda 3.

**SAY:**

> 🖱️ I'm clicking plus Code at the top left, to add cell four below cell three.

> 🗣️⌨️ First line of cell four: o is the open invoices, not the disputed ones. Each one goes in the week of its due date plus that customer's delay.

```python
o = ar[ar.status.eq("open")].assign(week=W(ar.due_date + 
```
*(57 caracteres · ~25 s)*

> 🗣️⌨️ Same line, continuing: the delay in days, from cell three.

*(sigue en la misma línea, sin Enter)*

```python
pd.to_timedelta(ar.customer.map(d), "D")))
```
*(42 caracteres · ~19 s)*

> 🗣️⌨️ Next line of cell four: f is every cash flow. The receivables, plus the payables as negative amounts in the week they're due.

```python
f = pd.concat([o, ap.assign(week=W(ap.due_date), amount=-ap.amount), 
```
*(69 caracteres · ~31 s)*

> 🗣️⌨️ Same line, continuing: plus the operating forecast, with new-sales collections pushed back by the same customer delay, in weeks.

*(sigue en la misma línea, sin Enter)*

```python
op.assign(week=op.week + op.customer.map(d).fillna(0) // 7)])
```
*(61 caracteres · ~27 s)*

> 🗣️⌨️ Next line of cell four: the forecast table. Outflows and inflows per week.

```python
fc = f.groupby(["week", f.amount > 0]).amount.sum().unstack()
```
*(61 caracteres · ~27 s)*

> 🗣️⌨️ Same line, continuing: name the two columns, keep weeks one to thirteen, and add the closing cash. Then show it.

*(sigue en la misma línea, sin Enter)*

```python
.set_axis(["outflow", "inflow"], axis=1).loc[:13].assign(close=c(f))
fc
```
*(71 caracteres · ~32 s)*

> 🖱️ I'm clicking the Run button on the left of cell four.

> 🖱️ I'm pointing at week 1 (one) under cell four: about 502 (five hundred two) thousand going out and closing cash of about 371 (three hundred seventy-one) thousand.

> 🟢 We're below the 500 (five hundred) thousand minimum in the very first week, because overdue bills and payroll all land at once.

> 🖱️ I'm pointing at week 5 (five) in the inflow column: about 453 (four hundred fifty-three) thousand, the best collection week, which is why cash briefly recovers.

> 🖱️ I'm pointing at week 9 (nine) in the close column: about 301 (three hundred one) thousand, the lowest point.

> 🟢 That's a deficit of about 199 (one hundred ninety-nine) thousand dollars. Cash only gets back above the minimum in weeks 4 (four) to 6 (six) and week 12 (twelve).

> 🖱️ I'm pointing at week 8 (eight) in the outflow column: 376 (three hundred seventy-six) thousand, which includes the 168 (one hundred sixty-eight) thousand term loan payment from the debt file.

> 🖱️ I'm pointing at week 13 (thirteen) at the bottom: about 498 (four hundred ninety-eight) thousand.

> 🟢 Even at the end we're still short. So this isn't just timing that fixes itself: it's a funding gap that needs action.

**WHY:** la tabla muestra la primera semana bajo el mínimo (semana 1), el déficit (piso de la semana 9) y que el problema no se cierra solo (semana 13 todavía abajo): es estructural, no solo de timing.

**EXPECTED RESULT:** 13 filas. Semana 1: `-501612.21 346698.69 371024.68`. Semana 9: `close 301347.18`. Semana 13: `close 497982.59`.

**VERIFY BEFORE CONTINUING:** la columna `close` de la semana 9 es 301,347.18.

📘 **What each line does** (para vos, no se lee):

- `o = ar[ar.status.eq("open")].assign(week=W(ar.due_date + pd.to_timedelta(ar.customer.map(d), "D")))`: open invoices in the week of their expected payment.
- `f = pd.concat([o, ap.assign(...), op.assign(...)])`: all flows: receivables (+), payables (−) and the operating forecast with customer delays.
- `fc = f.groupby(["week", f.amount > 0]).amount.sum().unstack().set_axis(["outflow", "inflow"], axis=1).loc[:13].assign(close=c(f))`: weekly outflows, inflows and closing cash.
- `fc`: shows the forecast.

---

### Bloque 5. Phase 4: capacidad real de endeudamiento

**TIME:** 14:41–18:41 (3:59)

**WHAT I DO:** + Code → tipear 5 tramos → Run → señalar las cinco filas.

**WHERE:** **+ Code** arriba a la izquierda; la celda 5 aparece debajo de la salida de la celda 4.

**SAY:**

> 🖱️ I'm clicking plus Code at the top left, to add cell five below cell four.

> 🟢 The revolver says 1.2 (one point two) million, but that's never what you can really draw. Cell five calculates the real number.

> 🗣️⌨️ First line of cell five: eligible receivables, with each customer capped at 25 (twenty-five) percent. The file has no concentration limit, so that cap is my documented assumption.

```python
e = E(.25)
```
*(10 caracteres · ~4 s)*

> 🗣️⌨️ Next line of cell five: the borrowing base, 80 (eighty) percent of eligible, minus the reserve and what's drawn. Then the room under the commitment.

```python
bba = pd.Series({"eligible": e, "base": B(e), "commitment": r.commitment - r.drawn, 
```
*(84 caracteres · ~37 s)*

> 🗣️⌨️ Same line, continuing: room left under the leverage covenant, 3.5 (three point five) times EBITDA minus all the debt.

*(sigue en la misma línea, sin Enter)*

```python
"leverage": r.max_leverage * r.ltm_ebitda - debt.drawn.sum(), 
```
*(62 caracteres · ~28 s)*

> 🗣️⌨️ Same line, continuing: the stress test for credit. If Northwind slows down, the bank tightens the concentration limit, so I cut it to 10 (ten) percent.

*(sigue en la misma línea, sin Enter)*

```python
"stress": B(E(.1))})
```
*(20 caracteres · ~9 s)*

> 🗣️⌨️ Last lines of cell five: cap, the real capacity, is the smallest of the three limits. a is the capacity under stress.

```python
cap = bba.iloc[1:4].min()
a = min(cap, bba.stress)
bba
```
*(54 caracteres · ~24 s)*

> 🖱️ I'm clicking the Run button on the left of cell five.

> 🖱️ I'm pointing at eligible under cell five: about 1.6 (one point six) million, after capping Northwind.

> 🖱️ I'm pointing at base and commitment: about 380 (three hundred eighty) and 450 (four hundred fifty) thousand.

> 🖱️ I'm pointing at leverage: 235 (two hundred thirty-five) thousand, the smallest.

> 🟢 The covenant is the binding limit. Of the 1.2 (one point two) million revolver, I can really draw 235 (two hundred thirty-five) thousand.

> 🖱️ I'm pointing at stress at the bottom: about 137 (one hundred thirty-seven) thousand.

> 🟢 Under stress, the borrowing base becomes the binding limit, and my capacity drops by more than 40 (forty) percent.

**WHY:** la capacidad es el mínimo de tres límites: en el caso normal manda el covenant ($235,000). La revisión agrega el estrés del crédito: el banco baja el límite de concentración de 25% a 10% y la base de préstamo cae a $136,858, que pasa a mandar.

**EXPECTED RESULT:** `eligible 1599898.56`, `base 379918.85`, `commitment 450000.00`, `leverage 235000.00`, `stress 136857.56`.

**VERIFY BEFORE CONTINUING:** `leverage` es el menor de las filas 2 a 4; `cap` = 235,000 y `a` = 136,857.56.

📘 **What each line does** (para vos, no se lee):

- `e = E(.25)`: open AR per customer, capped at 25% of total open AR, then summed (helper from cell 1).
- `bba = pd.Series({...})`: eligible AR; borrowing base `B(e)` (advance rate × eligible − reserve − drawn); room under the commitment; room under the leverage covenant; borrowing base with a 10% concentration limit.
- `cap = bba.iloc[1:4].min()`: real availability, the lowest of the three limits (rows 2 to 4).
- `a = min(cap, bba.stress)`: availability under the stressed borrowing base.
- `bba`: shows the analysis.

---

### Bloque 6. Phase 4–5: estrategias y estrés

**TIME:** 18:41–23:44 (5:03)

**WHAT I DO:** + Code → tipear 7 tramos → Run → señalar el gráfico.

**WHERE:** **+ Code** arriba a la izquierda; la celda 6 aparece debajo de la salida de la celda 5.

**SAY:**

> 🖱️ I'm clicking plus Code at the top left, to add cell six below cell five.

> 🗣️⌨️ First line of cell six: the first lever, defer the discretionary spending, marketing and capex, beyond the 13 (thirteen) weeks.

```python
p = f[f.discretionary.ne("Y")]
```
*(30 caracteres · ~13 s)*

> 🗣️⌨️ Next line of cell six: the second lever, pay suppliers later, but only by the days each one accepts. Critical suppliers accept zero.

```python
q = p.assign(week=p.week + p.max_extension_days.fillna(0) // 7)
```
*(63 caracteres · ~28 s)*

> 🗣️⌨️ Next line: the downside. N pushes Northwind, the slowest payer, two more weeks.

```python
N = lambda x: x.assign(week=x.week + 2 * x.customer.eq(d.idxmax()))
```
*(67 caracteres · ~30 s)*

> 🗣️⌨️ Next line of cell six: x, the draw I need so the stressed plan stays above the minimum. That's G of the stressed levers.

```python
x = G(c(N(q)))
```
*(14 caracteres · ~6 s)*

> 🗣️⌨️ Next line: the scenario table. Base, credit only, and credit under stress, with the stressed capacity a.

```python
t = pd.DataFrame({"base": c(f), "credit": c(f) + cap, "credit_stress": c(N(f)) + a, 
```
*(84 caracteres · ~37 s)*

> 🗣️⌨️ Same line, continuing: levers only, the combined plan, and the combined plan under stress, where I can only draw up to a.

*(sigue en la misma línea, sin Enter)*

```python
"levers": c(q), "combined": c(q) + x, "stress": c(N(q)) + a})
```
*(61 caracteres · ~27 s)*

> 🗣️⌨️ Last line of cell six: a chart of all six, with the 500 (five hundred) thousand minimum as a black line.

```python
t.plot().axhline(500000, color="k");
```
*(36 caracteres · ~16 s)*

> 🖱️ I'm clicking the Run button on the left of cell six.

> 🖱️ I'm pointing at the black line: the minimum. The blue line, base, is below it in 9 (nine) of the 13 (thirteen) weeks.

> 🖱️ I'm pointing at the orange line, credit only: above. The green one, credit under stress, is below almost every week.

> 🟢 Credit alone only works if nothing goes wrong. I reject it.

> 🖱️ I'm pointing at the red line, levers: it dips under the minimum. Cutting costs alone isn't enough.

> 🖱️ I'm pointing at the purple line, combined: above every week. And the brown one, stress: below from week 8 (eight) to week 11 (eleven).

> 🟢 With the tighter borrowing base, the plan has a gap under stress. Cell seven sizes the fix.

**WHY:** el giro `x` se dimensiona sobre el caso estresado. La revisión hace que los escenarios estresados solo puedan girar la capacidad estresada `a`: así el estrés afecta a los cobros **y** al crédito, que era lo que faltaba.

**EXPECTED RESULT:** un gráfico con seis líneas y una horizontal negra en 500,000. Colores: `base` azul, `credit` naranja, `credit_stress` verde, `levers` rojo, `combined` violeta (la de más arriba), `stress` marrón. Debajo del mínimo: `base` en 9 semanas, `credit_stress` en 12 (todas menos la 5), `levers` en las semanas 1 y 9, `stress` en las semanas 8 a 11; `credit` y `combined` nunca.

**VERIFY BEFORE CONTINUING:** aparece el gráfico sin error. Si aparece una línea de texto tipo `<matplotlib.lines.Line2D…>`, falta el `;` al final.

📘 **What each line does** (para vos, no se lee):

- `p = f[f.discretionary.ne("Y")]`: flows without discretionary spending (deferred beyond week 13).
- `q = p.assign(week=p.week + p.max_extension_days.fillna(0) // 7)`: payables moved by their allowed extension, in whole weeks; critical suppliers have 0.
- `N = lambda x: x.assign(week=x.week + 2 * x.customer.eq(d.idxmax()))`: stress: the slowest payer's collections two weeks later.
- `x = G(c(N(q)))`: draw needed to keep the stressed plan at the minimum, rounded up to 25,000 (helper `G` from cell 1).
- `t = pd.DataFrame({...})`: weekly closing cash for six scenarios; the two stressed ones can only draw the stressed capacity `a`.
- `t.plot().axhline(500000, color="k");`: chart with the minimum cash line in black.

---

### Bloque 7. Phase 5: faltante bajo estrés y ajuste

**TIME:** 23:44–25:38 (1:54)

**WHAT I DO:** + Code → tipear 2 tramos → Run → señalar los mínimos.

**WHERE:** **+ Code** arriba a la izquierda; la celda 7 aparece debajo del gráfico.

**SAY:**

> 🖱️ I'm clicking plus Code at the top left, to add cell seven below the chart.

> 🗣️⌨️ First line of cell seven: y, the gap of the stressed plan, with the same G.

```python
y = G(t.stress)
```
*(15 caracteres · ~7 s)*

> 🗣️⌨️ Next lines: the fix. The term loan payment falls in week 8 (eight), so I defer y of it: cash from week 8 (eight) on is y higher. Then the lowest cash of every scenario.

```python
t["adjusted"] = t.stress + y * (t.index >= 8)
t.min()
```
*(53 caracteres · ~24 s)*

> 🖱️ I'm clicking Run on cell seven, and pointing at stress: about 431 (four hundred thirty-one) thousand, so about 69 (sixty-nine) thousand short.

> 🖱️ I'm pointing at adjusted, the last row: about 506 (five hundred six) thousand, above the minimum.

> 🟢 Deferring 75 (seventy-five) of the 168 (one hundred sixty-eight) thousand, agreed now with the same bank, closes the gap without new debt.

> 🖱️ I'm pointing at base, credit_stress and levers: all below 500 (five hundred) thousand, rejected. Combined: about 711 (seven hundred eleven) thousand.

**WHY:** cuantifica el faltante del plan cuando también se ajusta el crédito, y lo cubre con una medida práctica: diferir parte de la cuota del TL-01 de la semana 8 con el mismo banco. Es menos que la cuota ($75,000 de $168,000) y no agrega deuda.

**EXPECTED RESULT:** `base 301347.18`, `credit 536347.18`, `credit_stress 250306.08`, `levers 485706.85`, `combined 710706.85`, `stress 430766.74`, `adjusted 505766.74`.

**VERIFY BEFORE CONTINUING:** `adjusted` es mayor que 500,000.

📘 **What each line does** (para vos, no se lee):

- `y = G(t.stress)`: stressed shortfall, rounded up to 25,000 (75,000).
- `t["adjusted"] = t.stress + y * (t.index >= 8)`: stressed plan with y of the week 8 TL-01 payment deferred beyond week 13.
- `t.min()`: lowest weekly cash per scenario.

---

### Bloque 8. Phase 5: resumen, validación y archivos

**TIME:** 25:38–28:21 (2:43)

**WHAT I DO:** + Code → tipear 2 tramos → Run → señalar el resumen → Files: refrescar, señalar los cinco entregables y abrir el reporte de riesgo → cerrar el visor.

**WHERE:** **+ Code** arriba a la izquierda; la celda 8 aparece debajo de la salida de la celda 7. Panel Files a la izquierda: botón de refrescar (flecha circular) arriba del panel.

**SAY:**

> 🖱️ I'm clicking plus Code at the top left, to add cell eight.

> 🗣️⌨️ First line of cell eight: the risk report. The draw, and leverage after it: all debt plus the draw, over EBITDA.

```python
k = pd.Series({"draw": x, "leverage": (debt.drawn.sum() + x) / r.ltm_ebitda})
```
*(77 caracteres · ~34 s)*

> 🗣️⌨️ Last line of cell eight: the summary function prints the executive summary with its checks, and exports the five files.

```python
summary()
```
*(9 caracteres · ~4 s)*

> 🖱️ I'm clicking the Run button on the left of cell eight.

> 🖱️ I'm pointing at the plan line of the summary: 225 (two hundred twenty-five) thousand drawn, leverage 3.49 (three point four nine) times.

> 🟢 Legal, but tight: almost no covenant room left.

> 🖱️ I'm pointing at the stress lines: only 61 (sixty-one) percent of the draw available, and leverage 3.41 (three point four one) times.

> 🖱️ I'm pointing at the recommendation and at CHECKS: True.

> 🟢 My recommendation: defer 179 (one hundred seventy-nine) thousand of discretionary spend, stretch only non-critical suppliers, draw 225 (two hundred twenty-five) thousand, and agree the term loan deferral now, before it's needed.

> 🖱️ I'm clicking the refresh button at the top of the Files panel, to see the five new files next to the untouched inputs.

> 🖱️ I'm double-clicking liquidity_risk_report.csv (liquidity risk report) in the Files panel, to open it on the right.

> 🖱️ I'm pointing at its rows: the first week below the minimum, availability and headroom under stress, and the five assumptions to monitor.

> 🖱️ I'm closing the file viewer with the X on its tab, to go back to the notebook.

**WHY:** el resumen ejecutivo sale de las variables del notebook. Los controles verifican caja mínima (combinado y ajustado ≥ 500,000), límites de giro (225,000 ≤ 235,000; 75,000 ≤ 168,000) y covenant (3.49x y 3.41x ≤ 3.5x).

**EXPECTED RESULT:**

- `EXECUTIVE SUMMARY` con cinco puntos: semana 1 y $301,347 en la semana 9; giro $225,000 y 3.49x; disponibilidad $136,858 (61%); $430,767 en la semana 11, faltante $69,233 y 3.41x; diferir $75,000 de $168,000 → $505,767.
- `CHECKS: True`.
- En Files: los cinco CSV de entrada y los cinco nuevos. El reporte de riesgo tiene 15 filas numéricas y 5 de monitoreo.

**VERIFY BEFORE CONTINUING:** `CHECKS: True` y los cinco archivos nuevos en Files. Si el doble clic no abre el visor, no insistas: 🖱️ *"The viewer didn't open, so I'm pointing at the file in the Files panel instead."* y seguí.

📘 **What each line does** (para vos, no se lee):

- `k = pd.Series({"draw": x, "leverage": (debt.drawn.sum() + x) / r.ltm_ebitda})`: recommended draw and resulting leverage.
- `summary()`: builds the stress metrics `K`, prints the executive summary and the validation checks, then calls `export()`, which writes the five deliverables (the risk report joins `k`, `K` and the monitoring items).

---

### Bloque 9. Epilogue

**TIME:** 28:21–29:29 (1:08)

**WHAT I DO:** Cmd + S → scroll lento hacia arriba, sin tipear. Recién **después** abrís TaskRecorder para detener la grabación.

**WHERE:** Colab, desde la celda 8 hasta la celda 1.

**SAY:**

> 🖱️ I'm pressing Command and S to save, and scrolling up slowly from cell eight to cell one, to recap.

> 🟢 My approach: rebuild free cash from the bank, replace management's on-time assumption with real customer delays, then size the financing against the real limits, not the headline commitment.

> 🟢 The hardest part was Northwind: almost half of receivables, paying a month late. If it slips, collections and borrowing capacity fall together, so I stressed both.

> 🟢 Remaining risks: leverage at 3.49 (three point four nine) times, the bank's borrowing base terms, and supplier goodwill. Before the stress hits, I'd sign the term loan deferral. Thanks for watching!

**WHY:** es el resumen ejecutivo: enfoque, desafío, recomendación y riesgos que quedan.

---

## Si algo sale mal

| Error | Qué decís y hacés |
| ----- | ----------------- |
| Un nombre mal escrito | 🖱️ *"There's a typo in cell N. I'm clicking on that line to fix it, and running the cell again."* |
| `NameError` | 🖱️ *"An earlier cell didn't run. I'm opening the Runtime menu at the top and choosing Run before."* |
| `NameError: cash0` en la celda 4 | La celda 2 no corrió: `c` usa `cash0`. Corré la celda 2 y después la 4. |
| La celda 4 no da 301,347 en la semana 9 | Revisá `"2026-08-22"` en la celda 3 y el `// 7` de la celda 4. |
| La celda 5 no da 235,000 en `leverage` | Revisá `debt.drawn.sum()` (suma las tres líneas de deuda, no solo el revolver). |
| La celda 5 no da 136,857.56 en `stress` | Revisá `B(E(.1))`: es punto uno, el 10%. |
| `NameError: K` o `t.adjusted` en la celda 8 | La celda 7 no corrió. Runtime → Run before. |
| `CHECKS: False` | Alguna celda se tipeó distinto. Compará los mínimos de la celda 7 con el EXPECTED RESULT. |
| El gráfico muestra texto debajo | Falta el `;` al final de `t.plot().axhline(500000, color="k");`. No es un error: seguí. |
| Hay que volver a correr todo | Los CSV de entrada nunca se reescriben: alcanza con Runtime → Run all. |

---

## Checklist de archivos y preparación previa

- [ ] Practicá dos veces con cronómetro. [liquidity_assessment.ipynb](liquidity_assessment.ipynb) tiene el código completo para comparar. No lo abras en la grabación.
- [ ] En Colab, creá el notebook **liquidity_assessment** con **la celda 1 escrita** (copiala del bloque 1) y nada más. **No ejecutes nada.**
- [ ] En **Files**, subí los cinco CSV de esta carpeta. Revisá que los nombres no tengan `(1)`.
- [ ] Cerrá el panel Files antes de empezar: se abre en el bloque 0.
- [ ] **Tools → Settings → AI assistance**: ocultá las funciones de IA.
- [ ] **Tools → Settings → Editor**: si está la opción, desactivá las sugerencias automáticas de código.
- [ ] Zoom (`Cmd + +`). Firefox con la pestaña 1 en la descripción de la tarea y la pestaña 2 en Colab, en la misma ventana.

## Checklist de resultados que deben quedar generados

- [ ] `bank (163, 8) | duplicate rows: 5` y la tabla de deuda (celda 1).
- [ ] `590088.2 / -64150.0 / 381900.0` (celda 2).
- [ ] Northwind 26.5 (celda 3).
- [ ] Semana 9 = 301,347.18 (celda 4).
- [ ] `leverage 235000.00` como mínimo y `stress 136857.56` (celda 5).
- [ ] El gráfico con seis líneas y la línea de 500,000; `stress` debajo en las semanas 8 a 11 (celda 6).
- [ ] `stress 430766.74` y `adjusted 505766.74` (celda 7).
- [ ] Resumen ejecutivo y `CHECKS: True` (celda 8).
- [ ] En Files: `reconciled_cash_position.csv`, `13_week_liquidity_forecast.csv`, `borrowing_base_analysis.csv`, `scenario_comparison.csv` y `liquidity_risk_report.csv`.
- [ ] Después: descargá `liquidity_assessment.ipynb` y los cinco CSV generados. Armá **deliverables.zip** con eso y los cinco CSV de entrada sin tocar (ya hay uno armado en esta carpeta, generado con el mismo código: reemplazalo por el tuyo). Marcá en Studio la opción de archivos generados con IA.

## Checklist de decisiones que debo explicar

- [ ] **Duplicados del banco** fuera ($202,453).
- [ ] **Cheques pendientes** restan; **caja restringida** no cuenta.
- [ ] **Mora mediana de 90 días** en vez del supuesto de cobro en plazo; no se aceleran cobranzas (no hay evidencia).
- [ ] **AR elegible:** sin disputadas y con tope de 25% por cliente (supuesto documentado).
- [ ] **Capacidad real** = mínimo de tres límites; manda el covenant ($235,000).
- [ ] **Estrés del crédito (revisión):** límite de concentración de 25% → 10%; la capacidad cae a $136,858 (61% del giro) y manda la base de préstamo.
- [ ] **Faltante bajo estrés:** $69,233 en la semana 11 → diferir $75,000 de la cuota de $168,000 del TL-01 (semana 8) → $505,767, sin deuda nueva.
- [ ] **Proveedores críticos** nunca se estiran.
- [ ] **El giro se dimensiona con estrés**, no con el caso base.
- [ ] **Alternativas rechazadas** con su número: base, solo crédito, solo palancas.
- [ ] **Riesgos que quedan:** covenant al límite (3.49x; 3.41x bajo estrés), Northwind, términos de la base de préstamo, relación con proveedores.
