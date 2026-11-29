# j8ehc918 — Working Capital Due Diligence

Guion para grabar la tarea **j8ehc918** en **Google Colab** (app principal), con **Firefox** como app de apoyo, en una sola toma.

> **Goal:** *I will perform a working capital due diligence assessment of a simulated acquisition target, reconciling accounts receivable, accounts payable, inventory, and historical operating balances to identify overstated assets, unrecorded liabilities, and unusual working capital fluctuations. I will quantify normalized net working capital, estimate a defensible working capital peg, and produce a reproducible financial analysis and an evidence-based report to support acquisition price negotiations.*

**Duración estimada: ~25:28, con 33% de tipeo** (tipeando a 135 car./min; ya cuenta los números leídos en palabras). Objetivo 20–25 min; límite absoluto 30:00. Si tipeás a 120 car./min da ~26:31 y 35%: practicá hasta tipear cada tramo en el tiempo indicado.

**Punto de partida al grabar:**

- El notebook **working_capital_due_diligence** tiene la **celda 1 ya escrita**.
- Los cinco CSV ya están subidos en el panel **Files** de Colab.
- La celda 1 es solo preparación: librerías, lectura de los CSV, la huella (hash) de cada archivo, el formato de los montos y la plantilla del PDF, `report()`.
- **Todo lo demás se tipea en vivo** (celdas 2 a 13).
- En el video se dice que la celda 1 estaba escrita y por qué.

**Reglas que cumple (iguales a las otras tareas):**

- **Ningún CSV de entrada se modifica.** La última celda lo demuestra comparando la huella de cada archivo con la del principio.
- La apertura sobre la descripción dura menos de 20 s y empieza con la frase exacta: *"I will be beginning my task soon. Here is the workflow I have in mind."*
- De la descripción se pasa a Colab **cambiando a la segunda pestaña** de Firefox (sin minimizar ni usar el Dock).
- Cada acción del mouse tiene su frase 🖱️ con qué, dónde y por qué.
- Nunca se habla y se tipea a la vez; ningún tramo de tipeo pasa de 45 s.
- Objetivo 20–25 min, máximo 30. Tipeo ≤35%.
- Los números se leen en palabras (entre paréntesis), y con "about" cuando están redondeados.

---

## Cronograma

| # | Bloque | Fase | Celda | TIME | Duración |
| - | ------ | ---- | ----- | ---- | -------- |
| 0 | Opening | — | — | 0:00–1:01 | 1:01 |
| 1 | Celda 1: carga y validación | 1. Data ingestion and validation | 1 | 1:01–2:53 | 1:53 |
| 2 | Phase 2: cuentas por cobrar vencidas | 2. Component assessment | 2 | 2:53–4:07 | 1:14 |
| 3 | Phase 2: previsión de cuentas por cobrar | 2. Component assessment | 3 | 4:07–5:51 | 1:44 |
| 4 | Phase 2: inventario al menor entre costo y valor neto de realización | 2. Component assessment | 4 | 5:51–8:08 | 2:17 |
| 5 | Phase 2: cuentas por pagar vencidas y registradas tarde | 2. Component assessment | 5 | 8:08–9:44 | 1:36 |
| 6 | Phase 2: gastos operativos sin devengar | 2. Component assessment | 6 | 9:44–11:01 | 1:17 |
| 7 | Phase 2: pasivos no registrados | 2. Component assessment | 7 | 11:01–12:50 | 1:50 |
| 8 | Phase 3: conciliación del detalle con el balance | 3. Reconciliation and normalization | 8 | 12:50–14:56 | 2:06 |
| 9 | Phase 3: capital de trabajo histórico | 3. Reconciliation and normalization | 9 | 14:56–16:33 | 1:36 |
| 10 | Phase 3: alternativas de peg | 3. Reconciliation and normalization | 10 | 16:33–19:01 | 2:28 |
| 11 | Phase 4: ajustes al capital de trabajo | 4. Peg, price and reporting | 11 | 19:01–20:49 | 1:48 |
| 12 | Phase 4: capital de trabajo normalizado y precio | 4. Peg, price and reporting | 12 | 20:49–22:47 | 1:58 |
| 13 | Phase 4: informe PDF y validación | 4. Peg, price and reporting | 13 | 22:47–24:22 | 1:35 |
| 14 | Epilogue | — | — | 24:22–25:28 | 1:07 |
| | **Total** | | | | **~25:28** |

*(Calculado con 130 palabras/min de narración, 135 caracteres/min de tipeo en silencio, todo sumado, más ~20 s de navegación y ejecución por bloque.)*

---

## Archivos

**Input files** (data room de Meridian Supply Co., distribuidora ficticia; fecha de referencia 31-dic-2025). Son sintéticos: los generó [scripts/generate_data.py](scripts/generate_data.py) (semilla fija) antes de grabar. En el video no se genera nada.

| Archivo | Filas | Qué tiene |
| ------- | ----- | --------- |
| `accounts_receivable.csv` | 28 | Facturas abiertas al 31-dic-2025: cliente, vencimiento, monto, días de atraso, estado (`open`, `slow_payer`, `disputed`, `insolvent`) y fecha del último pago del cliente |
| `accounts_payable.csv` | 29 | Facturas de proveedores: mes del servicio, fecha de registro (`entered`), vencimiento, monto, días de atraso y nota. Incluye las registradas en enero de 2026 |
| `inventory_valuation.csv` | 41 | SKU: cantidad, costo unitario, valor, unidades vendidas en 12 meses, última venta y precio neto de venta (`net_price`) |
| `monthly_balance_sheets.csv` | 24 | Balance mensual ene-2024 a dic-2025: caja, cuentas por cobrar (`ar`), inventario, prepagos, cuentas por pagar (`ap`), devengados (`accrued`) y deuda de corto plazo |
| `operating_expenses.csv` | 166 | Gastos operativos por mes y proveedor (7 proveedores × 24 meses, menos 2 que faltan en diciembre de 2025) |

**Output files:**

| Archivo | Cómo se genera |
| ------- | -------------- |
| `working_capital_due_diligence_report.pdf` | `report()` en la celda 13. Se descarga desde Files y se abre en Firefox |
| `working_capital_due_diligence.ipynb` | Cmd + S y File → Download → Download .ipynb, en el epílogo |

---

## Lo que tienen los datos (para vos)

Problemas plantados a propósito en el generador. Todos se encuentran en el video con código:

| # | Dónde | Qué es | Monto | Cómo se trata |
| - | ----- | ------ | ----- | ------------- |
| 1 | AR | Halvorsen Retail Group, insolvente, sin pagos desde el 30-jun-2025 | $212,150 | Previsión 100% (confirmado) |
| 2 | AR | Pinecrest Hospitality, factura en disputa | $74,300 | Previsión 50% = $37,150 (supuesto) |
| 3 | AR | State Transit Authority (104 y 95 días) y Dunmore Hardware (97 días): atrasados pero pagaron en diciembre | $237,230 | **Sin previsión**: demora normal, no pérdida |
| 4 | Inventario | LX-200 y gasket kit: sin ventas en 12 meses, precio neto bajo el costo | $59,245 | Baja a valor neto de realización (confirmado) |
| 5 | Inventario | Copper fitting 22mm: se vende, pero el precio bajó del costo | $2,850 | Baja a valor neto de realización (confirmado) |
| 6 | Inventario | SKU-4166 (lote cancelado): sin ventas y sin precio | $66,000 | **No se ajusta**: no hay evidencia; riesgo sin cuantificar |
| 7 | Inventario | M-90 spare motor: sin ventas, pero precio sobre el costo | $22,100 | **No se ajusta**: lento no es deteriorado |
| 8 | Inventario vs balance | El balance tiene más inventario que el detalle por SKU | $86,400 | Sobrevaluación confirmada |
| 9 | AP | Arden Steel (66 días, plazo extendido) y Kestrel (74 días, en disputa) | $190,200 | **No se suman**: ya están registradas (sería doble conteo) |
| 10 | AP | NorthFreight y Delta Maintenance: servicios de diciembre registrados en enero de 2026 | $85,650 | Pasivo no registrado (confirmado) |
| 11 | AP | Calder Electrical: servicio de enero de 2026 | $12,400 | **No se suma**: es costo de 2026 |
| 12 | Opex | Brightline Security ($14,200 fijos por mes) no tiene diciembre ni factura | $14,200 | Pasivo no registrado (estimado, supuesto) |
| 13 | Opex | NorthFreight tampoco tiene diciembre, pero su factura ya está en el punto 10 | — | Se cuenta **una sola vez** |
| 14 | Balance | Junio de 2025: salto de cuentas por cobrar por un pedido único, que no se repite en junio de 2024 | ~$960k sobre mayo/julio | Se excluye del peg |
| 15 | Balance | Picos de cuarto trimestre en los dos años | — | Estacionalidad recurrente: se mantiene en el peg |

---

## Los números que tenés que tener claros

| Concepto | Valor | Celda |
| -------- | ----- | ----- |
| Capital de trabajo neto (NWC) reportado al 31-dic-2025 | $3,267,814 | 10 |
| Previsión de cuentas por cobrar | $249,300 (212,150 + 37,150) | 3 |
| Baja de inventario a valor neto de realización | $62,095 | 4 |
| Inventario sin respaldo | $86,400 | 8 |
| Pasivos no registrados | $99,850 (38,750 + 46,900 + 14,200) | 7 |
| **Total de ajustes** | **$497,645** | 11 |
| **NWC normalizado** | **$2,770,169** | 12 |
| Peg: último mes / 24 meses / 12 meses (TTM) / **TTM sin junio** | $3,267,814 / $2,847,379 / $3,011,064 / **$2,939,906** | 10 |
| **Ajuste de precio** (NWC normalizado − peg) | **−$169,737** | 12 |
| Lo que pediría el vendedor con números reportados | +$327,908 | PDF |
| Sensibilidad: peg "like-for-like" (restando también los SKU obsoletos) | reducción de $110,492 | PDF |

NWC = cuentas por cobrar + inventario + prepagos − cuentas por pagar − devengados. **Sin caja ni deuda** (base cash-free, debt-free).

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
- **WHY:** el criterio profesional, para vos. **Ya está dentro de lo que decís**; no se lee aparte.
- **EXPECTED RESULT:** qué tiene que aparecer.
- **VERIFY BEFORE CONTINUING:** qué controlar antes de pasar al bloque siguiente.
- 📘 = qué hace cada línea, en inglés. Es para vos: **no se lee**.

---

## Estrategia de tiempo y tipeo

| | Cantidad | Tiempo |
| - | -------- | ------ |
| Tipeo en vivo (celdas 2 a 13) | 1.127 caracteres | ~8,3 min a 135 car./min (~9,4 a 120) |
| Narración | ~1.576 palabras | ~12,1 min |
| Navegación y ejecución | 15 bloques | ~5,0 min |
| **Total** | | **~25:28** (~26:31 si tipeás a 120 car./min) |

**Tipeo: ~33% del video a 135 car./min** (~35% a 120).

**Reglas de tipeo:**

1. **Nunca hablar y tipear al mismo tiempo.** Frase 🗣️⌨️ con las manos quietas → bloque en silencio.
2. **Ningún tramo pasa de 45 segundos.** Las líneas largas de las celdas 8, 10 y 11 se tipean en dos tramos, **sin Enter** entre ellos.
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
6. Las tablas de las celdas 4 y 5 son anchas y tienen barra de scroll horizontal debajo. Si una columna que nombrás no se ve, decí la frase comodín y movete.
7. Frases comodín:
   - *"I'm scrolling right inside the output of cell N, to see the last columns."*
   - *"I'm clicking at the end of line N in cell N, to fix a typo."*
   - *"I'm pressing Escape to close the suggestion box, because I type everything by hand."*
   - *"I'm waiting for cell N to finish; the spinner on its left is still running."*

---

## Guion de grabación

### Bloque 0. Opening

**TIME:** 0:00–1:01 (1:01)

**WHAT I DO:** hablar con la descripción de la tarea en pantalla (menos de 20 s) → pasar a la segunda pestaña (Colab) → abrir el panel Files.

**WHERE:** Firefox, pestaña 1 (descripción). Pestaña 2, arriba en la barra de pestañas de Firefox (Colab). Ícono de carpeta en la barra lateral izquierda de Colab.

**SAY:**

> 🟢 I will be beginning my task soon. Here is the workflow I have in mind. I'll test receivables, inventory and payables at the December close, rebuild two years of working capital, set a defensible peg, and deliver a notebook and a PDF.

> 🖱️ I'm clicking the second tab at the top of Firefox, to leave the task description and open my Colab notebook, working capital due diligence.

> 🖱️ I'm clicking the folder icon on Colab's left sidebar, to show the five input files: synthetic, generated with AI, and never modified.

**WHY:** la apertura sobre la descripción dura menos de 20 s (pedido explícito del prompt). El resto del bloque ya es Colab.

**EXPECTED RESULT:** el notebook con la celda 1 escrita (sin ejecutar) y el panel Files abierto con los cinco CSV.

**VERIFY BEFORE CONTINUING:** están los cinco archivos y no hay ningún PDF ni otro CSV en Files.

---

### Bloque 1. Celda 1: carga y validación

**TIME:** 1:01–2:53 (1:53)

**WHAT I DO:** señalar cada grupo de líneas de la celda 1 (ya escrita) → Run → señalar las salidas.

**WHERE:** celda 1, la única del notebook, a la derecha del panel Files. Botón Run (triángulo) a la izquierda de la celda.

**Celda 1 (ya escrita antes de grabar, no se tipea):**

```python
import pandas as pd
import numpy as np
import hashlib, textwrap
import matplotlib.pyplot as plt
from matplotlib.backends.backend_pdf import PdfPages

FILES = ["accounts_receivable.csv", "accounts_payable.csv", "inventory_valuation.csv", "monthly_balance_sheets.csv", "operating_expenses.csv"]
h = lambda: [hashlib.md5(open(f, "rb").read()).hexdigest() for f in FILES]
H = h()
r, p, i, b, o = [pd.read_csv(f) for f in FILES]
b = b.set_index("month")
pd.options.display.float_format = "{:,.2f}".format

def report(path="working_capital_due_diligence_report.pdf"):
    f = lambda v: f"-${-v:,.0f}" if v < 0 else f"${v:,.0f}"
    wr = lambda s: textwrap.fill(s, 104, initial_indent="  ", subsequent_indent="     ")
    rep, peg, gap = b.nwc.iloc[-1], P.iloc[-1], N - P.iloc[-1]
    hv = r[r.status.eq("insolvent")]
    ds = r[r.status.eq("disputed")]
    sp = r[r.days_overdue.gt(90) & r.status.isin(["slow_payer", "open"])]
    obs = i.wd[i.units_sold_12m.eq(0)].sum()
    unk = i[i.wd.isna()]
    slow = i[i.units_sold_12m.eq(0) & i.wd.eq(0)]
    od = p[p.days_overdue.gt(60)]
    est = s.loc["Brightline Security"].mean()
    jun = b.nwc["2025-06"] - b.nwc[["2025-05", "2025-07"]].mean()
    T = ["MERIDIAN SUPPLY CO. - WORKING CAPITAL DUE DILIGENCE REPORT",
         "Reference date 31-Dec-2025 | Sources: the five data room CSV files (balance sheets and expenses Jan-2024 to Dec-2025)", "",
         "1. EXECUTIVE SUMMARY",
         wr(f"Reported net working capital (NWC) at 31-Dec-2025 is {f(rep)}. Evidence-based adjustments of {f(A.sum())} reduce it to a normalized "
            f"{f(N)}. We recommend a peg of {f(peg)}: the trailing-twelve-month (TTM) average excluding June-2025, a spike treated as one-off. "
            f"On these figures closing NWC falls {f(-gap)} short of the peg, a dollar-for-dollar reduction of the purchase price. On reported "
            f"figures the seller would instead claim {f(rep - peg)} above the peg."), "",
         "2. SCOPE AND METHODOLOGY",
         wr("NWC = trade receivables + inventory + prepaids - trade payables - accrued liabilities. Cash and short-term debt are excluded "
            "(cash-free, debt-free basis). Detailed listings exist only at 31-Dec-2025, so they were reconciled to that month's balance sheet. "
            "Receivables were assessed by age, status and payment history; inventory at the lower of cost and net realizable value (NRV) where "
            "a net selling price exists; payables by searching for bills entered after year end for 2025 services and for recurring costs "
            "missing from December. The peg was selected by comparing four reference periods of the 24-month NWC history."), "",
         "3. KEY FINDINGS",
         "  Confirmed discrepancies",
         wr(f"- Inventory in the balance sheet exceeds the SKU valuation by {f(-D.inventory)} with no supporting detail."),
         wr(f"- {', '.join(hv.invoice)} ({hv.customer.iloc[0]}, {f(hv.amount.sum())}): customer insolvent, no payment since "
            f"{hv.last_payment.iloc[0]}. Full provision."),
         wr(f"- Liabilities not recorded at year end: {', '.join(u.supplier + ' ' + u.amount.map(f))} (December services, entered in January 2026)."),
         wr(f"- Inventory below cost: {f(i.wd.sum())} write-down to NRV on {i.wd.gt(0).sum()} SKUs, of which {f(obs)} on items with no sales in 12 months."),
         "  Potential risks",
         wr(f"- {ds.customer.iloc[0]} {f(ds.amount.sum())} disputed: provision of 50% ({f(ds.amount.sum() / 2)}) pending the outcome."),
         wr(f"- {unk.sku.iloc[0]} {unk.description.iloc[0]}: {f(unk.value.sum())} at cost, no sales and no NRV evidence; not adjusted."),
         wr(f"- {', '.join(slow.sku)}: {f(slow.value.sum())} with no sales in 12 months but a net price above cost; no write-down, monitor."),
         "  Analytical assumptions",
         wr(f"- Brightline Security December cost estimated at {f(est)}, the fixed monthly fee of prior months (no bill received)."),
         wr("- Disputed receivable provided at 50%; June-2025 receivable spike treated as one-off (not repeated in June-2024)."), "",
         "4. MATERIAL DISCREPANCIES AND FINANCIAL RISKS",
         wr(f"Detail vs balance sheet at 31-Dec-2025: receivables {f(D.ar)}, inventory {f(D.inventory)}, payables {f(D.ap)}."),
         wr(f"Receivables over 90 days total {f(r.amount[r.days_overdue.gt(90)].sum())}. Not every overdue balance is a loss: "
            f"{', '.join(sp.customer.unique())} ({f(sp.amount.sum())}) paid in December 2025, so they are payment delays and are not provided."),
         wr(f"Overdue payables ({', '.join(od.supplier + ' ' + od.amount.map(f))}) are already recorded: adding them would double count. "
            f"{od.supplier.iloc[-1]} is on hold for a damaged shipment; a credit note would reduce payables."),
         wr(f"NorthFreight December freight is both missing from operating expenses and billed in January: counted once ({f(u.amount.iloc[0])}). "
            f"Calder Electrical {f(p.amount[p.service_month.gt('2025-12')].sum())} is a January-2026 service: a 2026 cost, not a 2025 liability."),
         wr(f"June-2025 NWC is {f(jun)} above the average of May and July and has no equivalent in June-2024: an exceptional movement. "
            "The Q4 increase repeats in both years: a recurring seasonal pattern that the peg must keep."), "",
         "5. PROPOSED WORKING CAPITAL ADJUSTMENTS (reduce reported NWC)",
         *[f"  {k:<22}{f(v):>12}   {c}" for (k, v), c in zip(A.items(), ["confirmed (insolvent) + 50% of disputed (assumption)",
                                                                         "confirmed: lower of cost and NRV",
                                                                         "confirmed: no SKU support",
                                                                         "confirmed bills + Brightline estimate (assumption)"])],
         f"  {'Total':<22}{f(A.sum()):>12}", "",
         "6. NORMALIZED NET WORKING CAPITAL AT 31-DEC-2025",
         f"  Reported NWC {f(rep)} - adjustments {f(A.sum())} = normalized NWC {f(N)}", "",
         "7. RECOMMENDED WORKING CAPITAL PEG",
         *[f"  {k:<14}{f(v):>12}" for k, v in P.items()],
         wr("Selected: TTM excluding June-2025. The last month is a seasonal peak; the 24-month average understates a business that grew "
            "about 8.5%; the plain TTM includes a one-off receivable that would raise the peg without a recurring cause."), "",
         "8. PURCHASE PRICE IMPLICATIONS",
         wr(f"Normalized closing NWC {f(N)} - peg {f(peg)} = {f(gap)}: the price should fall by {f(-gap)}. Using reported figures the "
            f"seller would receive {f(rep - peg)} more; the {f(A.sum())} of adjustments explains the difference. Sensitivity: if the obsolete "
            f"SKUs ({f(obs)}) are also deducted from every TTM month (like-for-like peg), the reduction is {f(-(gap + obs))}."), "",
         "9. LIMITATIONS AND UNRESOLVED QUESTIONS",
         wr("Detailed AR, AP and inventory listings exist only at 31-Dec-2025; earlier months could not be restated. Accrued liabilities "
            "were not tested at item level."),
         wr(f"Open requests: physical count reconciling the {f(-D.inventory)} inventory gap; NRV evidence for {unk.sku.iloc[0]}; outcome of the "
            f"{ds.customer.iloc[0]} dispute; Kestrel credit note; Brightline December invoice; documentation of the June-2025 one-off order; "
            "January-2026 cash receipts from State Transit Authority.")]
    pages = [[]]
    for sec in "\n".join(T).split("\n\n"):
        if len(pages[-1]) + sec.count("\n") > 78:
            pages.append([])
        pages[-1] += sec.split("\n") + [""]
    with PdfPages(path) as pdf:
        for pg in pages:
            fig = plt.figure(figsize=(8.5, 11))
            fig.text(0.05, 0.96, "\n".join(pg), family="monospace", size=7, va="top", parse_math=False)
            pdf.savefig(fig)
            plt.close(fig)
    print("saved", path)

for n, d in zip(FILES, [r, p, i, b, o]):
    print(n, d.shape, "| nulls:", d.isna().sum().sum(), "| duplicate rows:", d.duplicated().sum())
print("balance sheets:", b.index[0], "to", b.index[-1], "| opex months:", o.month.nunique(), "| reference date: 2025-12-31")
b.iloc[-1]
```

**SAY:**

> 🖱️ I'm pointing at cell one. I wrote it before recording because it's only setup. That cuts my typing time, so I can spend more of this video explaining the analysis. Everything else, I type live.

> 🖱️ I'm pointing at the imports, the five read_csv files, and H: a fingerprint of each, to prove at the end the evidence never changed.

> 🖱️ I'm pointing at the display line, which shows amounts with thousands separators, and at the report function: the PDF template. It only formats the variables I calculate live.

> 🖱️ I'm pointing at the print lines at the bottom: the data checks I'll read after running.

> 🖱️ I'm clicking the Run button on the left of cell one.

> 🖱️ I'm pointing at the five lines under cell one: no duplicate rows, and the only nulls are 2 (two) in inventory.

> 🟢 One item has no price and no last sale. I don't fill it in: it's an evidence gap.

> 🖱️ I'm pointing at the period line: two full years, through December 2025 (twenty twenty-five).

> 🖱️ I'm pointing at the December balance sheet at the bottom: receivables about 3.9 (three point nine) million, inventory 2 (two), payables 2.4 (two point four).

> 🟢 That's my reference date. Cash and debt stay out: the deal is cash-free, debt-free.

**WHY:** la fase 1 del prompt (carga, dimensiones, nulos, duplicados y períodos) queda a la vista en una sola ejecución. Se define el perímetro del capital de trabajo (sin caja ni deuda) antes de calcular nada.

**EXPECTED RESULT:**

- `accounts_receivable.csv (28, 8)`, `accounts_payable.csv (29, 9)`, `inventory_valuation.csv (41, 9)` con `nulls: 2`, `monthly_balance_sheets.csv (24, 7)`, `operating_expenses.csv (166, 4)`. Todos con `duplicate rows: 0`.
- `balance sheets: 2024-01 to 2025-12 | opex months: 24 | reference date: 2025-12-31`.
- Diciembre 2025: `ar 3,937,750.00`, `inventory 1,962,592.66`, `prepaids 165,180.33`, `ap 2,397,140.00`, `accrued 400,568.71`.

**VERIFY BEFORE CONTINUING:** cinco líneas de archivos, la línea de períodos y la columna de diciembre de 2025.

📘 **What each line does** (para vos, no se lee):

- `import ...`: pandas, numpy, hashing, text wrapping and matplotlib's PDF writer (all preinstalled in Colab).
- `FILES = [...]` / `h = lambda: ...` / `H = h()`: MD5 fingerprint of each input file at load time.
- `r, p, i, b, o = [...]`: receivables, payables, inventory, balance sheets and operating expenses.
- `b = b.set_index("month")`: months as the row labels of the balance sheets.
- `pd.options.display.float_format = ...`: amounts shown with thousands separators and two decimals.
- `def report(): ...`: builds the PDF from `r`, `i`, `p`, `s`, `u`, `D`, `b`, `P`, `A` and `N`; runs only when cell 13 calls it.
- `for n, d in zip(...)`: shape, nulls and exact duplicate rows of each file.
- `print("balance sheets:" ...)`: first and last month, number of expense months, reference date.
- `b.iloc[-1]`: the December 2025 balance sheet.

---

### Bloque 2. Phase 2: cuentas por cobrar vencidas

**TIME:** 2:53–4:07 (1:14)

**WHAT I DO:** + Code → tipear 1 tramo → Run → señalar tres clientes.

**WHERE:** botón **+ Code** arriba a la izquierda; la celda 2 aparece debajo de la salida de la celda 1. Columnas `status` y `last_payment` a la derecha de la tabla.

**SAY:**

> 🖱️ I'm clicking plus Code at the top left, to add cell two below cell one.

> 🗣️⌨️ Phase two, the components. Cell two: receivables more than 90 (ninety) days overdue.

```python
r[r.days_overdue.gt(90)]
```
*(24 caracteres · ~11 s)*

> 🖱️ I'm clicking Run on cell two, and pointing at Halvorsen Retail: about 212 (two hundred twelve) thousand, insolvent, nothing paid since June.

> 🖱️ I'm pointing at State Transit Authority: about 215 (two hundred fifteen) thousand, but it paid on December 19 (nineteenth).

> 🟢 An agency that keeps paying is slow, not lost, and Dunmore paid in December too. Overdue isn't uncollectible.

> 🖱️ I'm pointing at Pinecrest Hospitality: 74,300 (seventy-four thousand three hundred), disputed.

**WHY:** se miran antigüedad, estado y último pago juntos. Así se separa el riesgo real de cobro (insolvencia, disputa) de la demora normal (clientes que siguen pagando).

**EXPECTED RESULT:** 6 filas: Halvorsen `148,200.00` (159 días) y `63,950.00` (128), Pinecrest `74,300.00` (112, `disputed`), State Transit `118,500.00` (104) y `96,250.00` (95), `slow_payer`, `2025-12-19`, Dunmore `22,480.00` (97, `open`, `2025-12-05`).

**VERIFY BEFORE CONTINUING:** son exactamente seis filas.

📘 **What each line does** (para vos, no se lee):

- `r[r.days_overdue.gt(90)]`: invoices more than 90 days past due, with status and last payment date.

---

### Bloque 3. Phase 2: previsión de cuentas por cobrar

**TIME:** 4:07–5:51 (1:44)

**WHAT I DO:** + Code → tipear 2 tramos → Run → señalar los totales por estado.

**WHERE:** **+ Code** arriba a la izquierda; la celda 3 aparece debajo de la celda 2.

**SAY:**

> 🖱️ I'm clicking plus Code at the top left, to add cell three.

> 🗣️⌨️ Cell three: a provision by status. All of the insolvent customer, half the dispute, nothing else.

```python
r["prov"] = r.amount * r.status.map({"insolvent": 1, "disputed": .5}).fillna(0)
```
*(79 caracteres · ~35 s)*

> 🗣️⌨️ Next line: the provision by status.

```python
r.groupby("status").prov.sum()
```
*(30 caracteres · ~13 s)*

> 🖱️ I'm clicking Run on cell three, and pointing at insolvent, about 212 (two hundred twelve) thousand, and disputed, about 37 (thirty-seven) thousand. The rest get zero.

> 🟢 The insolvency is confirmed. Half of Pinecrest is an assumption: it could settle anywhere from zero to the full amount.

**WHY:** juicio A. La previsión depende de la evidencia (insolvencia, disputa, pagos recientes), no solo de los días de atraso. El 50% se declara como supuesto, con su rango.

**EXPECTED RESULT:** `disputed 37,150.00`, `insolvent 212,150.00`, `open 0.00`, `slow_payer 0.00`.

**VERIFY BEFORE CONTINUING:** la suma da 249,300.

📘 **What each line does** (para vos, no se lee):

- `r["prov"] = r.amount * r.status.map({...}).fillna(0)`: provision rate by status (insolvent 100%, disputed 50%, the rest 0%) times the invoice amount; new column in memory only.
- `r.groupby("status").prov.sum()`: provision total per status.

---

### Bloque 4. Phase 2: inventario al menor entre costo y valor neto de realización

**TIME:** 5:51–8:08 (2:17)

**WHAT I DO:** + Code → tipear 2 tramos → Run → señalar cinco SKU (scroll a la derecha si no se ven `net_price` y `wd`).

**WHERE:** **+ Code** arriba a la izquierda; la celda 4 aparece debajo de la celda 3. Las columnas `net_price` y `wd` son las últimas.

**SAY:**

> 🖱️ I'm clicking plus Code at the top left, to add cell four.

> 🗣️⌨️ Cell four: inventory at the lower of cost and net realizable value. First line: cost minus net price, only if positive, times quantity.

```python
i["wd"] = (i.unit_cost - i.net_price).clip(lower=0) * i.qty
```
*(59 caracteres · ~26 s)*

> 🗣️⌨️ Next line: items with no sales in a year, or a write-down.

```python
i[i.units_sold_12m.eq(0) | i.wd.gt(0)]
```
*(38 caracteres · ~17 s)*

> 🖱️ I'm clicking Run on cell four, and pointing at the LX-200 (L X two hundred) controller: cost 145 (one hundred forty-five), net price 38 (thirty-eight), no sales since 2024 (twenty twenty-four). About 44 (forty-four) thousand.

> 🖱️ I'm pointing at the gasket kit, about 15 (fifteen) thousand, and the copper fitting: it sells, but below cost, so about 3 (three) thousand.

> 🟢 Three confirmed write-downs, about 62 (sixty-two) thousand.

> 🖱️ I'm pointing at SKU 4166 (forty-one sixty-six), the cancelled batch: 66,000 (sixty-six thousand), no sales, no price.

> 🟢 No evidence of its value, so no write-down: it's reported as an unquantified risk.

> 🖱️ I'm pointing at the M-90 (M ninety) motor: no sales in a year, but priced above cost.

> 🟢 Slow-moving isn't impaired: no write-down, just a flag.

**WHY:** juicio B. Se aplica el menor entre costo y valor neto de realización solo donde hay un precio que lo pruebe. Lo que no tiene evidencia (SKU-4166) se documenta como incertidumbre, y lo lento con precio sobre el costo no se ajusta.

**EXPECTED RESULT:** 5 filas: SKU-4120 `wd 43,870.00`, SKU-4137 `15,375.00`, SKU-4151 `2,850.00`, SKU-4166 `NaN` (valor `66,000.00`), SKU-4178 `0.00`.

**VERIFY BEFORE CONTINUING:** SKU-4166 tiene `NaN` en `net_price` y en `wd`.

📘 **What each line does** (para vos, no se lee):

- `i["wd"] = (i.unit_cost - i.net_price).clip(lower=0) * i.qty`: write-down to net realizable value per SKU; zero when the price is above cost, NaN when there is no price.
- `i[i.units_sold_12m.eq(0) | i.wd.gt(0)]`: SKUs with no sales in 12 months or with a write-down.

---

### Bloque 5. Phase 2: cuentas por pagar vencidas y registradas tarde

**TIME:** 8:08–9:44 (1:36)

**WHAT I DO:** + Code → tipear 1 tramo → Run → señalar las cinco facturas (scroll a la derecha para ver `note`).

**WHERE:** **+ Code** arriba a la izquierda; la celda 5 aparece debajo de la celda 4. Columnas `entered` (al medio) y `note` (la última).

**SAY:**

> 🖱️ I'm clicking plus Code at the top left, to add cell five.

> 🗣️⌨️ Cell five: payables. Bills over 60 (sixty) days overdue, or entered after year end.

```python
p[p.days_overdue.gt(60) | p.entered.gt("2025-12-31")]
```
*(53 caracteres · ~24 s)*

> 🖱️ I'm clicking Run on cell five, and pointing at Arden Steel: about 128 (one hundred twenty-eight) thousand, 66 (sixty-six) days, extended terms agreed.

> 🟢 Normal timing, and already in payables: adding it would double count.

> 🖱️ I'm pointing at Kestrel Packaging: 61,800 (sixty-one thousand eight hundred), on hold for a damaged shipment.

> 🟢 A credit note would lower payables. I note it, without adjusting.

> 🖱️ I'm pointing at the entered column: NorthFreight and Delta, December services entered in January.

> 🟢 December costs missing from December's balance sheet. Calder is a January service: a 2026 (twenty twenty-six) cost.

**WHY:** juicio C. Los vencidos ya registrados no son pasivos omitidos. Lo omitido es lo que corresponde a 2025 y entró en 2026. El mes del servicio decide, no la fecha de registro.

**EXPECTED RESULT:** 5 filas: Arden Steel `128,400.00` (66 días), Kestrel `61,800.00` (74), NorthFreight `38,750.00` y Delta `46,900.00` (`2025-12`, registradas en enero de 2026), Calder `12,400.00` (`2026-01`).

**VERIFY BEFORE CONTINUING:** son exactamente cinco filas.

📘 **What each line does** (para vos, no se lee):

- `p[p.days_overdue.gt(60) | p.entered.gt("2025-12-31")]`: bills over 60 days late or entered after year end (ISO dates compare as text).

---

### Bloque 6. Phase 2: gastos operativos sin devengar

**TIME:** 9:44–11:01 (1:17)

**WHAT I DO:** + Code → tipear 1 tramo → Run → señalar los dos NaN de diciembre.

**WHERE:** **+ Code** arriba a la izquierda; la celda 6 aparece debajo de la celda 5. La columna `2025-12` es la última.

**SAY:**

> 🖱️ I'm clicking plus Code at the top left, to add cell six.

> 🗣️⌨️ Cell six: operating expenses by vendor, last three months.

```python
s = o.pivot_table("amount", "vendor", "month").iloc[:, -3:]
s
```
*(61 caracteres · ~27 s)*

> 🖱️ I'm clicking Run on cell six, and pointing at the December column: two NaN, Brightline Security and NorthFreight.

> 🟢 Brightline charges a fixed 14,200 (fourteen thousand two hundred) a month, with no December bill: an unaccrued cost. NorthFreight's December bill is already in cell five.

**WHY:** un gasto recurrente que falta en el último mes es un pasivo devengado omitido. Se cruza con la celda 5 para no contar dos veces el mismo flete.

**EXPECTED RESULT:** 7 proveedores × 3 meses (`2025-10`, `2025-11`, `2025-12`). `NaN` en diciembre solo en Brightline Security (`14,200.00` en octubre y noviembre) y NorthFreight Logistics.

**VERIFY BEFORE CONTINUING:** hay exactamente dos `NaN`.

📘 **What each line does** (para vos, no se lee):

- `s = o.pivot_table("amount", "vendor", "month").iloc[:, -3:]`: vendors in rows, months in columns, last three months only.
- `s`: shows the table.

---

### Bloque 7. Phase 2: pasivos no registrados

**TIME:** 11:01–12:50 (1:50)

**WHAT I DO:** + Code → tipear 2 tramos → Run → señalar el total.

**WHERE:** **+ Code** arriba a la izquierda; la celda 7 aparece debajo de la celda 6.

**SAY:**

> 🖱️ I'm clicking plus Code at the top left, to add cell seven.

> 🗣️⌨️ First line of cell seven: u, bills entered after year end for 2025 (twenty twenty-five) services.

```python
u = p[p.entered.gt("2025-12-31") & p.service_month.le("2025-12")]
```
*(65 caracteres · ~29 s)*

> 🗣️⌨️ Next line: their total plus Brightline's monthly fee. NorthFreight counts only once.

```python
L = u.amount.sum() + s.loc["Brightline Security"].mean()
print(L)
```
*(65 caracteres · ~29 s)*

> 🖱️ I'm clicking Run on cell seven, and pointing at the total: 99,850 (ninety-nine thousand eight hundred fifty).

> 🟢 About 86 (eighty-six) thousand of confirmed bills, plus Brightline's estimate: an assumption until it bills.

**WHY:** cuantifica los pasivos omitidos sin doble conteo: el flete de NorthFreight sale de la factura (celda 5) y no se vuelve a sumar desde los gastos (celda 6).

**EXPECTED RESULT:** `99850.0`.

**VERIFY BEFORE CONTINUING:** da 99,850 (si da 112,250, faltó `p.service_month.le("2025-12")` y se coló Calder).

📘 **What each line does** (para vos, no se lee):

- `u = p[p.entered.gt("2025-12-31") & p.service_month.le("2025-12")]`: bills for 2025 services entered in 2026.
- `L = u.amount.sum() + s.loc["Brightline Security"].mean()`: those bills plus Brightline's December fee, estimated as the average of the months shown (NaN is skipped).
- `print(L)`: shows the total.

---

### Bloque 8. Phase 3: conciliación del detalle con el balance

**TIME:** 12:50–14:56 (2:06)

**WHAT I DO:** + Code → tipear 3 tramos → Run → señalar las tres diferencias.

**WHERE:** **+ Code** arriba a la izquierda; la celda 8 aparece debajo de la celda 7.

**SAY:**

> 🖱️ I'm clicking plus Code at the top left, to add cell eight.

> 🗣️⌨️ Phase three, reconciliation. First line of cell eight: the detailed totals. Receivables, inventory at cost...

```python
k = pd.Series([r.amount.sum(), i.value.sum(), 
```
*(46 caracteres · ~20 s)*

> 🗣️⌨️ Same line, continuing: the payables booked by year end, and the names.

*(sigue en la misma línea, sin Enter)*

```python
p.amount[p.entered.le("2025-12-31")].sum()], ["ar", "inventory", "ap"])
```
*(71 caracteres · ~32 s)*

> 🗣️⌨️ Next line: detail minus the December balance sheet.

```python
D = k - b.iloc[-1][k.index]
D
```
*(29 caracteres · ~13 s)*

> 🖱️ I'm clicking Run on cell eight, and pointing at ar and ap: zero. Both tie.

> 🖱️ I'm pointing at inventory: minus 86,400 (eighty-six thousand four hundred).

> 🟢 The balance sheet carries inventory with no SKU behind it: a confirmed overstatement until a count proves otherwise.

**WHY:** fase 3 del prompt. Antes de usar el balance histórico, se prueba que el detalle lo respalda. Encuentra un activo sobrevaluado que no aparecía en ningún listado.

**EXPECTED RESULT:** `ar 0.00`, `inventory -86,400.00`, `ap 0.00`.

**VERIFY BEFORE CONTINUING:** solo inventario tiene diferencia.

📘 **What each line does** (para vos, no se lee):

- `k = pd.Series([...], ["ar", "inventory", "ap"])`: totals of the AR listing, the SKU valuation and the bills entered by 31-Dec-2025.
- `D = k - b.iloc[-1][k.index]`: detail minus the December 2025 balance sheet, same three lines.
- `D`: shows the differences.

---

### Bloque 9. Phase 3: capital de trabajo histórico

**TIME:** 14:56–16:33 (1:36)

**WHAT I DO:** + Code → tipear 1 tramo → Run → señalar en el gráfico los picos de fin de año y el salto de junio de 2025.

**WHERE:** **+ Code** arriba a la izquierda; la celda 9 aparece debajo de la celda 8. El gráfico tiene los meses abajo: 2024-01, 2024-06, 2024-11, 2025-04 y 2025-09.

**SAY:**

> 🖱️ I'm clicking plus Code at the top left, to add cell nine.

> 🗣️⌨️ Cell nine: monthly net working capital. Receivables, inventory and prepaids, minus payables and accruals. Then a chart.

```python
b["nwc"] = b.eval("ar + inventory + prepaids - ap - accrued")
b.nwc.plot();
```
*(75 caracteres · ~33 s)*

> 🖱️ I'm clicking Run on cell nine, and pointing at the peaks in late 2024 (twenty twenty-four) and late 2025 (twenty twenty-five), each followed by a January drop.

> 🟢 A recurring season: the peg must keep it.

> 🖱️ I'm pointing at the spike in June 2025 (twenty twenty-five): about 3.8 (three point eight) million, almost a million above its neighbors.

> 🟢 June 2024 (twenty twenty-four) has nothing like it: exceptional, not a pattern.

**WHY:** juicio D, primera parte. Separa lo recurrente (estacionalidad de fin de año, en los dos años) de lo excepcional (junio de 2025, que no se repite).

**EXPECTED RESULT:** una línea azul de 24 meses entre ~2.2 y ~3.8 millones (eje `1e6`). Picos en nov-2024 y nov-2025, pozos en feb-2024 y feb-2025, y un pico aislado en jun-2025 (~3.79 millones).

**VERIFY BEFORE CONTINUING:** el pico de junio de 2025 es el punto más alto del gráfico.

📘 **What each line does** (para vos, no se lee):

- `b["nwc"] = b.eval("ar + inventory + prepaids - ap - accrued")`: monthly net working capital, without cash and debt.
- `b.nwc.plot();`: line chart by month (the `;` hides the text Colab prints above the chart).

---

### Bloque 10. Phase 3: alternativas de peg

**TIME:** 16:33–19:01 (2:28)

**WHAT I DO:** + Code → tipear 3 tramos → Run → señalar las cuatro alternativas.

**WHERE:** **+ Code** arriba a la izquierda; la celda 10 aparece debajo del gráfico.

**SAY:**

> 🖱️ I'm clicking plus Code at the top left, to add cell ten.

> 🗣️⌨️ First line of cell ten: n, the last 12 (twelve) months.

```python
n = b.nwc.tail(12)
```
*(18 caracteres · ~8 s)*

> 🗣️⌨️ Next line: four candidate pegs. The last month, the 24-month average...

```python
P = pd.Series([b.nwc.iloc[-1], b.nwc.mean(), 
```
*(45 caracteres · ~20 s)*

> 🗣️⌨️ Same line, continuing: the 12-month average, the same without June, and their names.

*(sigue en la misma línea, sin Enter)*

```python
n.mean(), n.drop("2025-06").mean()], ["last month", "24 months", "TTM", "TTM ex June"])
P
```
*(89 caracteres · ~40 s)*

> 🖱️ I'm clicking Run on cell ten, and pointing at last month: about 3.27 (three point two seven) million.

> 🟢 A seasonal high: as a peg, it's unfair to the seller.

> 🖱️ I'm pointing at the 24-month average: about 2.85 (two point eight five) million.

> 🟢 It includes a smaller business from 2024 (twenty twenty-four): unfair to the buyer.

> 🖱️ I'm pointing at the 12-month average, about 3.01 (three point zero one) million, and without June, 2.94 (two point nine four).

> 🟢 I pick 2.94 (two point nine four): a full season at today's size, without the one-off.

**WHY:** juicio D, segunda parte. Se comparan cuatro períodos de referencia y se elige el más defendible: TTM completo para la estacionalidad, al tamaño actual, sin el movimiento excepcional.

**EXPECTED RESULT:** `last month 3,267,814.28`, `24 months 2,847,379.49`, `TTM 3,011,063.81`, `TTM ex June 2,939,906.28`.

**VERIFY BEFORE CONTINUING:** cuatro filas, y la última es la más chica después de la de 24 meses.

📘 **What each line does** (para vos, no se lee):

- `n = b.nwc.tail(12)`: the last twelve months (Jan–Dec 2025).
- `P = pd.Series([...], [...])`: December 2025, 24-month average, 12-month average, and 12-month average without June 2025.
- `P`: shows the four alternatives.

---

### Bloque 11. Phase 4: ajustes al capital de trabajo

**TIME:** 19:01–20:49 (1:48)

**WHAT I DO:** + Code → tipear 2 tramos → Run → señalar los cuatro ajustes.

**WHERE:** **+ Code** arriba a la izquierda; la celda 11 aparece debajo de la celda 10.

**SAY:**

> 🖱️ I'm clicking plus Code at the top left, to add cell eleven.

> 🗣️⌨️ Phase four. Cell eleven: the four adjustments, each from an earlier cell...

```python
A = pd.Series([r.prov.sum(), i.wd.sum(), -D.inventory, L], 
```
*(59 caracteres · ~26 s)*

> 🗣️⌨️ Same line, continuing: their names. Then show them.

*(sigue en la misma línea, sin Enter)*

```python
["AR provision", "inventory NRV", "unsupported stock", "unrecorded"])
A
```
*(71 caracteres · ~32 s)*

> 🖱️ I'm clicking Run on cell eleven, and pointing at the four amounts: about 249 (two hundred forty-nine), 62 (sixty-two), 86 (eighty-six) and 100 (one hundred) thousand.

> 🟢 About 498 (four hundred ninety-eight) thousand, no overlap: each hits a different balance.

**WHY:** cada ajuste sale de una variable calculada antes (nada se tipea a mano). Se suman porque reducen saldos distintos del mismo balance.

**EXPECTED RESULT:** `AR provision 249,300.00`, `inventory NRV 62,095.00`, `unsupported stock 86,400.00`, `unrecorded 99,850.00`.

**VERIFY BEFORE CONTINUING:** cuatro filas con esos montos.

📘 **What each line does** (para vos, no se lee):

- `A = pd.Series([...], [...])`: AR provision (cell 3), NRV write-down (cell 4; NaN is skipped), unsupported inventory (cell 8, sign flipped), unrecorded liabilities (cell 7).
- `A`: shows them.

---

### Bloque 12. Phase 4: capital de trabajo normalizado y precio

**TIME:** 20:49–22:47 (1:58)

**WHAT I DO:** + Code → tipear 2 tramos → Run → señalar las tres líneas.

**WHERE:** **+ Code** arriba a la izquierda; la celda 12 aparece debajo de la celda 11.

**SAY:**

> 🖱️ I'm clicking plus Code at the top left, to add cell twelve.

> 🗣️⌨️ First line of cell twelve: N, December's working capital minus adjustments.

```python
N = b.nwc.iloc[-1] - A.sum()
```
*(28 caracteres · ~12 s)*

> 🗣️⌨️ Next line: compare it with the selected peg.

```python
pd.Series([N, P.iloc[-1], N - P.iloc[-1]], ["normalized NWC", "peg", "price adjustment"])
```
*(89 caracteres · ~40 s)*

> 🖱️ I'm clicking Run on cell twelve, and pointing at normalized working capital, about 2.77 (two point seven seven) million, and the peg, about 2.94 (two point nine four).

> 🖱️ I'm pointing at the price adjustment: minus 169,737 (one hundred sixty-nine thousand seven hundred thirty-seven).

> 🟢 Closing is short of the peg, so the price falls about 170 (one hundred seventy) thousand. On reported numbers, the seller would ask about 328 (three hundred twenty-eight) thousand more.

**WHY:** traduce el análisis a dinero: el ajuste de precio es dólar por dólar entre el capital de trabajo normalizado al cierre y el peg.

**EXPECTED RESULT:** `normalized NWC 2,770,169.28`, `peg 2,939,906.28`, `price adjustment -169,737.00`.

**VERIFY BEFORE CONTINUING:** el ajuste es negativo.

📘 **What each line does** (para vos, no se lee):

- `N = b.nwc.iloc[-1] - A.sum()`: normalized NWC at 31-Dec-2025.
- `pd.Series([...], [...])`: normalized NWC, selected peg (TTM ex June) and the difference (negative = price reduction).

---

### Bloque 13. Phase 4: informe PDF y validación

**TIME:** 22:47–24:22 (1:35)

**WHAT I DO:** + Code → tipear 1 tramo → Run → señalar la salida → Files: refrescar, descargar el PDF → abrirlo en Firefox y recorrerlo → volver a la pestaña de Colab.

**WHERE:** **+ Code** arriba a la izquierda. Panel Files a la izquierda: botón de refrescar (flecha circular) arriba; tres puntos a la derecha del nombre del PDF. Panel de descargas de Firefox: flecha arriba a la derecha.

**SAY:**

> 🖱️ I'm clicking plus Code at the top left, to add cell thirteen.

> 🗣️⌨️ Cell thirteen: build the PDF, print total adjustments, and check the inputs are unchanged.

```python
report()
print(A.sum(), h() == H)
```
*(33 caracteres · ~15 s)*

> 🖱️ I'm clicking Run on cell thirteen, and pointing at the output: saved, about 498 (four hundred ninety-eight) thousand, and True: the inputs match their fingerprints.

> 🖱️ I'm clicking refresh at the top of the Files panel, then the three dots next to the PDF, and Download.

> 🖱️ I'm clicking the PDF in Firefox's downloads panel, top right, to open it.

> 🖱️ I'm pointing at the executive summary: the same numbers as cell twelve.

> 🖱️ I'm scrolling through the findings, split into confirmed, risks and assumptions, then the peg, the price and the limitations.

> 🖱️ I'm clicking the Colab tab at the top of Firefox, to go back to the notebook.

**WHY:** cierra la fase 4: el PDF sale de las mismas variables del notebook, así que los dos entregables son consistentes. La huella prueba que no se tocaron las entradas.

**EXPECTED RESULT:** `saved working_capital_due_diligence_report.pdf` y `497645.0 True`. El PDF tiene dos páginas, con las secciones 1 a 9.

**VERIFY BEFORE CONTINUING:** el último valor es `True`. Si Firefox guarda el PDF sin mostrar el panel de descargas: 🖱️ *"I'm clicking the downloads arrow at the top right of Firefox, to open the PDF."*

📘 **What each line does** (para vos, no se lee):

- `report()`: writes `working_capital_due_diligence_report.pdf` from the notebook variables (function from cell 1).
- `print(A.sum(), h() == H)`: total adjustments, and True if the five input files are byte-identical to the start.

---

### Bloque 14. Epilogue

**TIME:** 24:22–25:28 (1:07)

**WHAT I DO:** Cmd + S → File → Download → Download .ipynb → scroll lento hacia arriba, sin tipear. Recién **después** abrís TaskRecorder para detener la grabación.

**WHERE:** menú **File** arriba a la izquierda de Colab. Notebook, desde la celda 13 hasta la celda 1.

**SAY:**

> 🖱️ I'm pressing Command S to save, then choosing File, Download, Download .ipynb.

> 🖱️ I'm scrolling up slowly from cell thirteen to cell one, to recap.

> 🟢 Reported working capital is about 3.27 (three point two seven) million; the evidence supports about 2.77 (two point seven seven). Against a 2.94 (two point nine four) peg, the price falls about 170 (one hundred seventy) thousand.

> 🟢 The hardest calls were what not to adjust: the slow-paying agency, the slow motors, the unpriced batch, and overdue bills already booked.

> 🟢 Before signing, I'd request an inventory count, the Pinecrest outcome, Brightline's invoice, and proof the June order was one-off. Thanks for watching!

**WHY:** es el resumen ejecutivo: número normalizado, peg, impacto en el precio, las decisiones más difíciles y los pedidos de información antes de cerrar.

---

## Si algo sale mal

| Error | Qué decís y hacés |
| ----- | ----------------- |
| Un nombre mal escrito | 🖱️ *"There's a typo in cell N. I'm clicking on that line to fix it, and running the cell again."* |
| `NameError` | 🖱️ *"An earlier cell didn't run. I'm opening the Runtime menu at the top and choosing Run before."* |
| `NameError` dentro de `report()` | Falta correr alguna celda de la 3 a la 12: `report()` usa sus variables. Runtime → Run before. |
| La celda 7 da 112,250 | Falta `& p.service_month.le("2025-12")`: se coló la factura de enero de Calder. |
| La celda 8 da `KeyError` | Revisá los nombres entre comillas: `"ar"`, `"inventory"`, `"ap"`, en minúscula. |
| La celda 10 da `KeyError: '2025-06'` | El mes va entre comillas y con guion: `"2025-06"`. |
| El gráfico muestra texto arriba | Falta el `;` al final de `b.nwc.plot();`. No es un error: seguí. |
| `h() == H` da False | Algún CSV se modificó después de correr la celda 1. No sigas: volvé a subir los cinco CSV y Runtime → Run all. |
| El PDF no se abre en Firefox | Firefox lo abre con su visor propio. Si lo guarda sin abrir: flecha de descargas arriba a la derecha → clic en el archivo. |
| Hay que volver a correr todo | Los CSV nunca se modifican: alcanza con Runtime → Run all. |

---

## Checklist de archivos y preparación previa

- [ ] Practicá dos veces con cronómetro. [working_capital_due_diligence.ipynb](working_capital_due_diligence.ipynb) tiene el código completo para comparar. No lo abras en la grabación.
- [ ] En Colab, creá el notebook **working_capital_due_diligence** con **la celda 1 escrita** (copiala del bloque 1) y nada más. **No ejecutes nada.**
- [ ] En **Files**, subí los cinco CSV de [inputs/](inputs/). Revisá que los nombres no tengan `(1)` y que no quede ningún PDF de una prueba anterior.
- [ ] Cerrá el panel Files antes de empezar: se abre en el bloque 0.
- [ ] **Tools → Settings → AI assistance**: ocultá las funciones de IA.
- [ ] **Tools → Settings → Editor**: si está la opción, desactivá las sugerencias automáticas de código.
- [ ] Firefox: que los PDF se abran en Firefox (Settings → Applications → PDF → Open in Firefox) y que se vea el panel de descargas. Vaciá la lista de descargas.
- [ ] Zoom (`Cmd + +`). Firefox con la pestaña 1 en la descripción de la tarea y la pestaña 2 en Colab, en la misma ventana.

## Checklist de resultados que deben quedar generados

- [ ] Cinco líneas de archivos, `2024-01 to 2025-12` y el balance de diciembre (celda 1).
- [ ] Seis facturas de más de 90 días (celda 2) y previsión 212,150 + 37,150 (celda 3).
- [ ] Cinco SKU, con SKU-4166 en `NaN` (celda 4).
- [ ] Cinco facturas de proveedores (celda 5) y dos `NaN` en diciembre (celda 6).
- [ ] `99850.0` (celda 7) y `inventory -86,400.00` (celda 8).
- [ ] Gráfico con picos de fin de año y el salto de junio de 2025 (celda 9).
- [ ] `TTM ex June 2,939,906.28` (celda 10) y los cuatro ajustes (celda 11).
- [ ] `price adjustment -169,737.00` (celda 12) y `497645.0 True` (celda 13).
- [ ] Descargados: `working_capital_due_diligence_report.pdf` y `working_capital_due_diligence.ipynb`. Armá **Deliverables.zip** con los dos y los cinco CSV de entrada. Marcá en Studio la opción de archivos generados con IA.

## Checklist de decisiones que debo explicar

- [ ] **Perímetro**: el capital de trabajo no incluye caja ni deuda (cash-free, debt-free).
- [ ] **Cuentas por cobrar**: insolvente 100% (confirmado), disputa 50% (supuesto), atrasados que pagan en diciembre = demora normal.
- [ ] **Inventario**: menor entre costo y valor neto de realización solo con precio; SKU-4166 sin evidencia, no se inventa; lento con precio sobre costo, no se ajusta.
- [ ] **Cuentas por pagar**: los vencidos ya registrados no se suman (doble conteo); el mes del servicio decide; Calder es de 2026.
- [ ] **NorthFreight una sola vez**: falta en gastos y está en cuentas por pagar.
- [ ] **Inventario sin respaldo**: $86,400 del balance sin SKU.
- [ ] **Peg**: TTM sin junio de 2025, contra último mes (pico estacional), 24 meses (empresa más chica) y TTM con junio (excepcional).
- [ ] **Precio**: −$169,737; con números reportados el vendedor pediría +$327,908.
- [ ] **Limitaciones**: el detalle existe solo a diciembre de 2025; sensibilidad del peg "like-for-like" en el PDF.
- [ ] **Entradas intactas**: `h() == H`.
