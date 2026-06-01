"""
Dashboard interactivo — Fase 3
Lab 02 · SI6004 Visualización de Datos

Ejecutar:
    streamlit run dashboard/app.py
"""
from pathlib import Path
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import streamlit as st

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data" / "superstore.csv"

st.set_page_config(
    page_title="Superstore · Diagnóstico de Rentabilidad",
    layout="wide",
    page_icon="📊",
)

# ---------- estilo ----------
st.markdown("""
<style>
.block-container { padding-top: 1.2rem; }
[data-testid="stMetricValue"] { font-size: 1.5rem; }
[data-testid="stMetricLabel"] { font-size: 0.85rem; color: #566573; }
</style>
""", unsafe_allow_html=True)

# ---------- datos ----------
@st.cache_data
def load() -> pd.DataFrame:
    df = pd.read_csv(DATA, encoding="latin-1", parse_dates=["Order Date", "Ship Date"])
    df["year"] = df["Order Date"].dt.year
    df["month"] = df["Order Date"].dt.to_period("M").dt.to_timestamp()
    df["discount_bucket"] = pd.cut(
        df["Discount"],
        bins=[-0.001, 0.0, 0.10, 0.20, 0.30, 1.0],
        labels=["0%", "1-10%", "11-20%", "21-30%", ">30%"],
    )
    return df

df = load()

# ---------- header ----------
st.title("Diagnóstico de Rentabilidad — Superstore")
st.markdown(
    "**Pregunta de negocio:** ¿qué partes del catálogo destruyen utilidad "
    "pese a generar volumen, y qué palanca (descuento, mix de categorías "
    "o región) es responsable?"
)

# ---------- filtros ----------
with st.sidebar:
    st.header("Filtros")
    years = sorted(df["year"].unique())
    sel_years = st.slider("Año", min_value=int(min(years)), max_value=int(max(years)),
                          value=(int(min(years)), int(max(years))))
    sel_region = st.multiselect("Región", sorted(df["Region"].unique()),
                                default=sorted(df["Region"].unique()))
    sel_segment = st.multiselect("Segmento", sorted(df["Segment"].unique()),
                                 default=sorted(df["Segment"].unique()))
    sel_category = st.multiselect("Categoría", sorted(df["Category"].unique()),
                                  default=sorted(df["Category"].unique()))
    desc_min, desc_max = st.slider("Rango de descuento", 0.0, 1.0, (0.0, 1.0), 0.05)
    st.divider()
    st.caption("Sample Superstore · Kaggle. Lab 02 SI6004.")

mask = (
    df["year"].between(*sel_years)
    & df["Region"].isin(sel_region)
    & df["Segment"].isin(sel_segment)
    & df["Category"].isin(sel_category)
    & df["Discount"].between(desc_min, desc_max)
)
f = df[mask].copy()

if f.empty:
    st.warning("Los filtros no devuelven datos. Ajusta selección.")
    st.stop()

# ---------- KPIs ----------
ventas = f["Sales"].sum()
utilidad = f["Profit"].sum()
margen = utilidad / ventas if ventas else 0
ordenes = f["Order ID"].nunique()
perdidas = (f["Profit"] < 0).mean()

c1, c2, c3, c4, c5 = st.columns(5)
c1.metric("Ventas", f"${ventas/1e3:,.1f}K")
c2.metric("Utilidad", f"${utilidad/1e3:,.1f}K",
          delta=f"{margen*100:.1f}% margen",
          delta_color="normal" if margen >= 0 else "inverse")
c3.metric("Órdenes", f"{ordenes:,}")
c4.metric("% transacciones en pérdida", f"{perdidas*100:.1f}%")
c5.metric("Descuento promedio", f"{f['Discount'].mean()*100:.1f}%")

st.divider()

# ---------- fila 1: utilidad por sub-categoría + serie temporal ----------
col_a, col_b = st.columns([1.2, 1])

with col_a:
    st.subheader("Utilidad por sub-categoría")
    sub = (f.groupby(["Category", "Sub-Category"])
             .agg(utilidad=("Profit", "sum"), ventas=("Sales", "sum"))
             .reset_index()
             .sort_values("utilidad"))
    sub["color"] = sub["utilidad"].apply(lambda x: "#c0392b" if x < 0 else "#5d6d7e")
    fig = go.Figure(go.Bar(
        x=sub["utilidad"], y=sub["Sub-Category"], orientation="h",
        marker_color=sub["color"],
        customdata=sub[["Category", "ventas"]],
        hovertemplate="<b>%{y}</b><br>Categoría: %{customdata[0]}<br>"
                      "Utilidad: $%{x:,.0f}<br>Ventas: $%{customdata[1]:,.0f}<extra></extra>",
    ))
    fig.add_vline(x=0, line_color="black", line_width=1)
    fig.update_layout(
        height=440, margin=dict(l=10, r=10, t=20, b=10),
        xaxis_title="Utilidad USD", yaxis_title="",
        plot_bgcolor="white",
    )
    st.plotly_chart(fig, use_container_width=True)

with col_b:
    st.subheader("Evolución mensual ventas vs utilidad")
    mensual = f.groupby("month").agg(ventas=("Sales", "sum"),
                                     utilidad=("Profit", "sum")).reset_index()
    fig = go.Figure()
    fig.add_trace(go.Scatter(x=mensual["month"], y=mensual["ventas"],
                             name="Ventas", line=dict(color="#5d6d7e", width=1.5)))
    fig.add_trace(go.Scatter(x=mensual["month"], y=mensual["utilidad"],
                             name="Utilidad", line=dict(color="#c0392b", width=2)))
    fig.update_layout(
        height=440, margin=dict(l=10, r=10, t=20, b=10),
        plot_bgcolor="white", yaxis_title="USD",
        legend=dict(orientation="h", y=1.05, x=0),
    )
    st.plotly_chart(fig, use_container_width=True)

# ---------- fila 2: heatmap + descuento vs profit ----------
col_c, col_d = st.columns([1.1, 1])

with col_c:
    st.subheader("Utilidad por sub-categoría × descuento")
    pivot = (f.groupby(["Sub-Category", "discount_bucket"], observed=True)
              .agg(utilidad=("Profit", "sum")).reset_index()
              .pivot(index="Sub-Category", columns="discount_bucket", values="utilidad"))
    orden_sub = (f.groupby("Sub-Category")["Profit"].sum()
                  .sort_values().index.tolist())
    pivot = pivot.reindex(orden_sub)
    fig = px.imshow(
        pivot.fillna(0) / 1e3,
        color_continuous_scale="RdYlGn", color_continuous_midpoint=0,
        aspect="auto", labels=dict(color="Utilidad (miles USD)"),
    )
    fig.update_layout(height=460, margin=dict(l=10, r=10, t=20, b=10),
                      xaxis_title="Bucket de descuento", yaxis_title="")
    st.plotly_chart(fig, use_container_width=True)

with col_d:
    st.subheader("Descuento vs utilidad por transacción")
    if len(f) > 3000:
        muestra = f.sample(3000, random_state=7)
    else:
        muestra = f
    fig = px.scatter(
        muestra, x="Discount", y="Profit", color="Category",
        opacity=0.55,
        color_discrete_map={
            "Furniture": "#c0392b", "Office Supplies": "#f39c12", "Technology": "#2874a6"
        },
        hover_data=["Sub-Category", "Sales"],
    )
    fig.add_hline(y=0, line_color="black", line_width=1)
    fig.add_vline(x=0.20, line_dash="dot", line_color="#c0392b",
                  annotation_text="Umbral 20%", annotation_position="top right")
    fig.update_layout(height=460, margin=dict(l=10, r=10, t=20, b=10),
                      plot_bgcolor="white",
                      legend=dict(orientation="h", y=1.05, x=0))
    st.plotly_chart(fig, use_container_width=True)

# ---------- fila 3: tabla de acción ----------
st.divider()
st.subheader("Punto de acción: transacciones de alto riesgo")

riesgo = (f[(f["Discount"] >= 0.20) & (f["Profit"] < 0)]
            .groupby(["Region", "Category", "Sub-Category"])
            .agg(transacciones=("Order ID", "count"),
                 ventas=("Sales", "sum"),
                 utilidad=("Profit", "sum"),
                 descuento_prom=("Discount", "mean"))
            .reset_index()
            .sort_values("utilidad"))

if riesgo.empty:
    st.info("No hay transacciones con descuento ≥20% y utilidad negativa "
            "en la selección actual.")
else:
    st.dataframe(
        riesgo.style.format({
            "ventas": "${:,.0f}",
            "utilidad": "${:,.0f}",
            "descuento_prom": "{:.1%}",
        }).background_gradient(subset=["utilidad"], cmap="Reds_r"),
        use_container_width=True, hide_index=True,
    )
    st.caption(
        f"**{len(riesgo)} combinaciones** Región × Sub-categoría acumulan "
        f"**${-riesgo['utilidad'].sum()/1e3:,.1f}K USD de pérdida**. "
        "Topar el descuento al 20% en estas combinaciones recupera ese margen."
    )

# ---------- footer ----------
st.divider()
st.caption(
    "Decisión recomendada: aplicar tope de descuento del 20% en Tables y "
    "Bookcases, prioritariamente en región Central. Recuperación esperada: "
    "~42K USD de utilidad acumulada según histórico 2014-2017."
)
