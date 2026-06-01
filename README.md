# Laboratorio 02 — Diseño de Dashboard Analítico

**Curso:** SI6004 Visualización de Datos · Maestría en Ciencia de Datos y Analítica
**Evaluación:** 25% (Evaluación 2)
**Dataset:** Sample Superstore (Kaggle `vivek468/superstore-dataset-final`)

## Pregunta de negocio

> Las ventas de Superstore crecen año tras año, pero ¿qué partes del
> catálogo destruyen utilidad pese a generar volumen, y qué palanca
> (descuento, mix de categorías o región) es responsable?

## Hallazgo central

Los descuentos ≥20% en Furniture (Tables y Bookcases) destruyen
**41.969 USD de utilidad acumulada** entre 2014-2017, concentrados en
la región Central (descuento promedio 30%). Topar el descuento al 20%
en esas dos sub-categorías recupera ese margen sin afectar el motor
de crecimiento (Technology y Office Supplies con descuento ≤20%).

## Estructura del proyecto

```
lab_02/
├── data/
│   └── superstore.csv               # Dataset (descargar, ver más abajo)
├── notebooks/
│   ├── 01_exploration.ipynb         # Notebook ejecutado — Fase 1
│   └── 02_explanatory.ipynb         # Notebook ejecutado — Fase 2
├── reports/
│   ├── 01_findings.md               # Reporte de exploración y hallazgo
│   ├── 02_message.md                # Comparativa exploratoria vs aclaratoria
│   └── figures/
│       ├── exploratory_*.png        # 5 figuras Fase 1
│       └── phase2_*.png             # 2 figuras Fase 2 (antes / después)
├── dashboard/
│   └── app.py                       # Streamlit — Fase 3
├── statement/                       # Enunciado original
├── requirements.txt
└── README.md
```

## Instalación

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

## Descarga del dataset

Dos rutas equivalentes.

**A. Vía kagglehub (anónimo, sin credenciales):**
```python
import kagglehub, shutil
from pathlib import Path
path = kagglehub.dataset_download("vivek468/superstore-dataset-final")
shutil.copy(Path(path) / "Sample - Superstore.csv", "data/superstore.csv")
```

**B. Manual:** descargar `Sample - Superstore.csv` desde
https://www.kaggle.com/datasets/vivek468/superstore-dataset-final, renombrar
a `superstore.csv` y colocar en `data/`.

> El CSV viene en encoding `latin-1`. El código ya lo maneja.

## Ejecución

### Fase 1 — EDA
Abrir `notebooks/01_exploration.ipynb` en Jupyter o VS Code. El
notebook ya viene con outputs ejecutados; para re-ejecutar:
```powershell
$env:PYTHONIOENCODING="utf-8"
jupyter nbconvert --to notebook --execute --inplace notebooks/01_exploration.ipynb
```

### Fase 2 — Gráficas aclaratorias
Abrir `notebooks/02_explanatory.ipynb`. Re-ejecutar igual que Fase 1.
Salida: `reports/figures/phase2_before_exploratory.png` y
`reports/figures/phase2_after_explanatory.png`.

### Fase 3 — Dashboard interactivo
```powershell
streamlit run dashboard/app.py
```
Abrir `http://localhost:8501` (o el puerto que muestre Streamlit).

## Mapeo de entregables a la rúbrica

| Pilar | Peso | Entregable |
|---|---:|---|
| Análisis Exploratorio | 30% | `notebooks/01_exploration.ipynb`, `reports/01_findings.md`, `reports/figures/exploratory_*.png` |
| Storytelling y Aclaratorio | 35% | `notebooks/02_explanatory.ipynb`, `reports/02_message.md`, `reports/figures/phase2_before_*.png`, `reports/figures/phase2_after_*.png` |
| Desarrollo Dashboard | 35% | `dashboard/app.py` (Streamlit con 5 filtros, 5 KPIs, 4 gráficas Plotly y tabla de acción) |

## Decisión recomendada al negocio

Aplicar tope de descuento del 20% en Tables y Bookcases,
prioritariamente en la región Central. Recuperación esperada: ~42K USD
de utilidad acumulada según comportamiento histórico 2014-2017.
