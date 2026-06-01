# Fase 1 — Análisis Exploratorio y Hallazgos

**Curso:** SI6004 Visualización de Datos · Laboratorio 02
**Dataset:** Sample Superstore (Kaggle `vivek468/superstore-dataset-final`)
**Periodo:** 2014-01-03 a 2017-12-30 · 9.994 transacciones · 0 nulos

## 1. Pregunta de negocio

> Las ventas crecen año tras año en Superstore, pero la dirección
> necesita saber **qué partes del catálogo destruyen utilidad pese a
> generar volumen, y qué palanca (descuento, mix de categorías o
> región) es responsable**. El objetivo es identificar dónde recortar
> promociones o renegociar costos sin afectar el crecimiento.

## 2. Proceso iterativo

El análisis avanzó por cinco preguntas encadenadas. Cada respuesta
abrió la siguiente.

### 2.1 ¿La utilidad sigue el crecimiento de las ventas?

![Ventas vs utilidad anual](figures/exploratory_01_ventas_vs_utilidad_anual.png)

Las ventas crecen 51% (484K → 733K USD) entre 2014 y 2017. La utilidad
crece más rápido en términos relativos (89%), pero parte de una base
modesta. La pregunta sigue abierta: **¿qué frena el margen agregado?**

### 2.2 ¿Qué sub-categorías están drenando utilidad?

![Utilidad por sub-categoría](figures/exploratory_02_utilidad_subcategoria.png)

Tres sub-categorías acumulan utilidad negativa en 4 años:

| Sub-categoría | Ventas (USD) | Utilidad (USD) | Categoría |
|---|---:|---:|---|
| **Tables** | 206.966 | **−17.725** | Furniture |
| **Bookcases** | 114.880 | **−3.473** | Furniture |
| **Supplies** | 46.674 | **−1.189** | Office Supplies |

Tables vende 207K USD en 4 años y deja pérdida. No es ruido: 319
órdenes lo confirman. Furniture concentra el problema.

### 2.3 ¿Por qué pierden? Cruce con descuento

![Heatmap utilidad sub-categoría x descuento](figures/exploratory_03_heatmap_descuento.png)

El heatmap muestra que **a partir del bucket 21–30% de descuento la
matriz se vuelve roja en la mayoría del catálogo**. En Furniture el
patrón es agudo: Tables pierde 8.7K USD en el bucket >30%, Bookcases
3.7K USD. Office Supplies y Technology con descuentos ≤20% mantienen
margen positivo.

### 2.4 ¿Existe un punto de quiebre?

![Scatter descuento vs utilidad](figures/exploratory_04_scatter_descuento.png)

| Bucket descuento | Tasa de transacciones en pérdida |
|---|---:|
| 0% | 0% |
| 1–10% | 4.3% |
| 11–20% | 14.0% |
| **21–30%** | **91.6%** |
| **>30%** | **97.8%** |

El umbral del 20% es nítido. Por debajo, el sistema funciona; por
encima, casi cada transacción pierde dinero.

### 2.5 ¿Dónde se concentra el problema?

![Utilidad región × categoría](figures/exploratory_05_region_categoria.png)

| Región | Categoría | Utilidad (USD) | Descuento prom. |
|---|---|---:|---:|
| **Central** | **Furniture** | **−2.871** | **29.7%** |
| East | Furniture | 3.046 | 15.4% |
| South | Furniture | 6.771 | 12.2% |
| West | Furniture | 11.505 | 13.1% |

Central duplica el descuento promedio del resto en Furniture y es la
única región con pérdida en la categoría.

## 3. Hallazgo central

> **Los descuentos ≥20% en Furniture (Tables y Bookcases) destruyen
> 41.969 USD de utilidad acumulada entre 2014-2017**, sobre 363
> transacciones que mueven 191K USD en ventas. El problema se
> concentra en la región Central, que mantiene descuentos promedio
> del 30% en Furniture frente al 13-15% del resto. Topar el descuento
> al 20% en estas dos sub-categorías recupera ~42K USD de margen sin
> afectar el motor de crecimiento (Technology y Office Supplies con
> descuento ≤20%).

Este hallazgo es el eje del mensaje aclaratorio (Fase 2) y del
dashboard interactivo (Fase 3).
