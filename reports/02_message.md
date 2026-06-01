# Fase 2 — Composición del Mensaje

## Comparativa Exploratoria vs Aclaratoria

### Antes — Gráfica exploratoria (Seaborn estándar)

![Exploratoria](figures/phase2_before_exploratory.png)

Esta gráfica fue útil **para encontrar** el hallazgo: el ojo eventualmente
detecta las tres barras negativas en la parte superior. Pero no comunica
nada a la dirección por sí sola. La codificación por color responde a
una pregunta secundaria (¿a qué categoría pertenece cada sub-categoría?)
en vez de la pregunta de negocio (¿dónde está el problema?). La leyenda
ocupa el cuadrante superior derecho compitiendo con el dato. El título
describe el contenido, no la conclusión.

### Después — Gráfica aclaratoria

![Aclaratoria](figures/phase2_after_explanatory.png)

### Decisiones de diseño y justificación

| Decisión | Antes | Después | Por qué |
|---|---|---|---|
| **Título** | "Utilidad acumulada por sub-categoría (2014-2017)" — descriptivo | "Tables y Bookcases destruyen 21 mil USD de utilidad pese a vender 322 mil" — conclusión | El título es el primer (y a veces único) elemento leído. Debe transmitir el mensaje, no rotular el eje. |
| **Color** | 3 colores (Furniture, Office Supplies, Technology) compitiendo | 2 tonos de rojo para sub-categorías problemáticas + gris para el resto | Color selectivo (Cleveland & McGill, *pre-attentive attributes*). El gris reduce ruido; el rojo es semántica de pérdida. |
| **Leyenda** | Caja superior derecha | Eliminada; codificación implícita en el mensaje | La leyenda fuerza un *roundtrip* visual. Si la sub-categoría está nombrada en el eje Y, la categoría es información secundaria. |
| **Data-to-ink** | Grid completo, spines en los 4 lados, ticks | Eje X mínimo, sin grid, sin spines superiores, ni laterales | Tufte: maximizar tinta sobre dato. Cada elemento decorativo eliminado libera atención para el dato. |
| **Anotación** | Ninguna | Callout con el driver causal (descuentos ≥20% en región Central) | El lector no tiene por qué inferir el porqué. Lo integramos en la gráfica para que la lectura sea autocontenida. |
| **Rótulos de valor** | Ninguno | Solo en barras negativas, dentro de la barra en blanco | Cuantificación del problema sin sobrecargar las 14 barras irrelevantes. |
| **Orden** | Igual (ordenado por utilidad) | Mantiene el orden | El orden ya era informativo; no había razón para cambiarlo. |
| **Fuente** | Implícita | Footer pequeño con citación | Credibilidad y reproducibilidad. |

### Atributos pre-atentivos aplicados

- **Color (matiz):** rojo vs gris segrega instantáneamente las tres
  barras problemáticas del resto.
- **Saturación:** Tables y Bookcases en rojo intenso, Supplies en
  rojo pálido. Jerarquía dentro del grupo negativo: el ojo va primero
  a las dos prioritarias.
- **Posición:** las barras negativas en la parte inferior crean un
  bloque visual cohesivo que la anotación remata con la flecha.

### Storytelling integrado

La gráfica responde por sí sola a tres preguntas que el tomador de
decisiones haría en 30 segundos:

1. **¿Qué está mal?** Tables y Bookcases (rojo intenso).
2. **¿Cuánto?** −17.7K USD y −3.5K USD (rótulos en las barras).
3. **¿Por qué?** Descuentos ≥20% en Central (callout).

La acción es directa: **topar el descuento al 20% en Tables y
Bookcases**, prioritariamente en la región Central.
