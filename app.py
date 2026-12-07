import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go

st.set_page_config(
    page_title="Autolux - Control de Stock y Posventa",
    layout="wide",
    page_icon="📦"
)

# Encabezado principal
st.title("📦 Autolux S.A. - Tablero de Control de Stock y Posventa")
st.caption(
    "Cierre Oficial Noviembre 2026 (Consolidado SIAC & Control de Gestión Grupo Cenoa)"
)

# --- NAVEGACIÓN POR PESTAÑAS ---
tabs = st.tabs([
    "📊 Consolidado General",
    "🔄 Comparativo Mes Pasado (Nov vs Oct)",
    "🔴 Lux Salta",
    "🟢 Lux Jujuy",
    "🟡 Lux Las Lajitas",
    "🔵 Lux Tartagal",
    "🎯 Plan Táctico VDOM"
])

# ==========================================
# DATOS MAESTROS NOVIEMBRE Y OCTUBRE 2026
# ==========================================
# Consolidado Noviembre (Costo de Reposición en $M)
stock_tot_nov = 3239.87
items_tot_nov = 9054
vivo_nov = 1940.81
dur_obs_nov = 314.48
muerto_nov = 984.57

# Consolidado Octubre (Costo de Reposición en $M)
stock_tot_oct = 2955.33
items_tot_oct = 8324
vivo_oct = 1802.46
dur_obs_oct = 305.26
muerto_oct = 847.61

# Detalle por Sucursales Noviembre
df_sucursales = pd.DataFrame([
    {
        "Sucursal": "Lux Salta",
        "Stock_Total": 1659.37,
        "Items": 3688,
        "Vivo": 1034.04,
        "Durmiente": 76.22,
        "Obsoleto": 110.53,
        "Muerto": 438.58,
        "Vta_Repuestos": 492.86,
        "Vta_ManoObra": 234.40,
        "Vta_Lubricantes": 91.37,
        "Margen_Cto": 36.5
    },
    {
        "Sucursal": "Lux Jujuy",
        "Stock_Total": 1029.56,
        "Items": 3443,
        "Vivo": 596.29,
        "Durmiente": 73.94,
        "Obsoleto": 25.10,
        "Muerto": 334.23,
        "Vta_Repuestos": 437.86,
        "Vta_ManoObra": 130.97,
        "Vta_Lubricantes": 48.62,
        "Margen_Cto": 36.4
    },
    {
        "Sucursal": "Lux Tartagal",
        "Stock_Total": 347.82,
        "Items": 1238,
        "Vivo": 178.38,
        "Durmiente": 12.27,
        "Obsoleto": 7.72,
        "Muerto": 149.44,
        "Vta_Repuestos": 49.87,
        "Vta_ManoObra": 40.66,
        "Vta_Lubricantes": 16.32,
        "Margen_Cto": 49.2
    },
    {
        "Sucursal": "Lux Las Lajitas",
        "Stock_Total": 203.12,
        "Items": 685,
        "Vivo": 132.10,
        "Durmiente": 3.72,
        "Obsoleto": 4.98,
        "Muerto": 62.32,
        "Vta_Repuestos": 97.65,
        "Vta_ManoObra": 53.25,
        "Vta_Lubricantes": 17.58,
        "Margen_Cto": 32.8
    }
])

# Detalle Comparativo Intermensual por Sucursal (Noviembre vs Octubre)
df_comp_sucursales = pd.DataFrame([
    {
        "Sucursal": "Lux Salta",
        "Stock_Oct": 1651.41,
        "Stock_Nov": 1659.37,
        "Diff_Stock": 7.96,
        "Vivo_Oct": 1036.28,
        "Vivo_Nov": 1034.04,
        "Diff_Vivo": -2.24,
        "Muerto_Oct": 424.73,
        "Muerto_Nov": 438.58,
        "Diff_Muerto": 13.85,
        "Items_Oct": 3640,
        "Items_Nov": 3688,
        "Diff_Items": 48,
        "Diagnostico": "Inventario estable (+0,5%); Stock Vivo firme en 62,3% ($1.034,0 M)."
    },
    {
        "Sucursal": "Lux Jujuy",
        "Stock_Oct": 948.88,
        "Stock_Nov": 1029.56,
        "Diff_Stock": 80.68,
        "Vivo_Oct": 532.41,
        "Vivo_Nov": 596.29,
        "Diff_Vivo": 63.88,
        "Muerto_Oct": 325.51,
        "Muerto_Nov": 334.23,
        "Diff_Muerto": 8.72,
        "Items_Oct": 3380,
        "Items_Nov": 3443,
        "Diff_Items": 63,
        "Diagnostico": "Fuerte reposición activa: +$63,9 M en Stock Vivo (sube de 56,1% a 57,9%)."
    },
    {
        "Sucursal": "Lux Tartagal",
        "Stock_Oct": 119.00,
        "Stock_Nov": 347.82,
        "Diff_Stock": 228.82,
        "Vivo_Oct": 72.49,
        "Vivo_Nov": 178.38,
        "Diff_Vivo": 105.89,
        "Muerto_Oct": 34.30,
        "Muerto_Nov": 149.44,
        "Diff_Muerto": 115.14,
        "Items_Oct": 621,
        "Items_Nov": 1238,
        "Diff_Items": 617,
        "Diagnostico": "Relevamiento completo VDOM ($347,8 M | 1.238 ítems); 43,0% Muerto a redistribuir."
    },
    {
        "Sucursal": "Lux Las Lajitas",
        "Stock_Oct": 236.04,
        "Stock_Nov": 203.12,
        "Diff_Stock": -32.92,
        "Vivo_Oct": 161.28,
        "Vivo_Nov": 132.10,
        "Diff_Vivo": -29.18,
        "Muerto_Oct": 63.07,
        "Muerto_Nov": 62.32,
        "Diff_Muerto": -0.75,
        "Items_Oct": 683,
        "Items_Nov": 685,
        "Diff_Items": 2,
        "Diagnostico": "Alta rotación y desagote (-$32,9 M total); líder en salud con 65,0% Vivo."
    }
])

# ==========================================
# 1. CONSOLIDADO GENERAL (NOVIEMBRE 2026)
# ==========================================
with tabs[0]:
    st.subheader("Visión Consolidada de las 4 Sucursales - Noviembre 2026")

    col1, col2, col3, col4 = st.columns(4)
    col1.metric(
        "Stock Total Reposición",
        f"${stock_tot_nov:,.2f} M",
        f"↑ {items_tot_nov:,} ítems"
    )
    col2.metric(
        "Stock Vivo (Saludable)",
        f"${vivo_nov:,.2f} M",
        f"↑ {(vivo_nov/stock_tot_nov)*100:.1f}%"
    )
    col3.metric(
        "Stock Durmiente / Obsoleto",
        f"${dur_obs_nov:,.2f} M",
        f"↓ {(dur_obs_nov/stock_tot_nov)*100:.1f}%"
    )
    col4.metric(
        "Stock Muerto (Inmovilizado)",
        f"${muerto_nov:,.2f} M",
        f"↑ {(muerto_nov/stock_tot_nov)*100:.1f}%",
        delta_color="inverse"
    )

    st.markdown("---")

    cg1, cg2 = st.columns(2)
    with cg1:
        st.write("#### Stock Total por Sucursal ($ Millones)")
        fig_suc = px.bar(
            df_sucursales,
            x="Sucursal",
            y="Stock_Total",
            text="Stock_Total",
            color="Sucursal",
            color_discrete_sequence=["#e63946", "#2a9d8f", "#1d3557", "#e9c46a"]
        )
        fig_suc.update_traces(
            texttemplate="$%{text:,.2f} M",
            textposition="inside",
            textfont=dict(size=13, color="white", family="Arial Black")
        )
        fig_suc.update_layout(showlegend=False, yaxis_title="Millones de Pesos")
        st.plotly_chart(fig_suc, use_container_width=True)

    with cg2:
        st.write("#### Composición VDOM por Sucursal ($ Millones)")
        df_vdom_bar = pd.DataFrame([
            {
                "Sucursal": r["Sucursal"],
                "Categoría": "Vivo",
                "Monto": r["Vivo"]
            }
            for _, r in df_sucursales.iterrows()
        ] + [
            {
                "Sucursal": r["Sucursal"],
                "Categoría": "Durmiente/Obs.",
                "Monto": r["Durmiente"] + r["Obsoleto"]
            }
            for _, r in df_sucursales.iterrows()
        ] + [
            {
                "Sucursal": r["Sucursal"],
                "Categoría": "Muerto",
                "Monto": r["Muerto"]
            }
            for _, r in df_sucursales.iterrows()
        ])
        fig_comp = px.bar(
            df_vdom_bar,
            x="Sucursal",
            y="Monto",
            color="Categoría",
            barmode="stack",
            color_discrete_map={
                "Vivo": "#2ecc71",
                "Durmiente/Obs.": "#f1c40f",
                "Muerto": "#e74c3c"
            }
        )
        fig_comp.update_layout(yaxis_title="Millones de Pesos")
        st.plotly_chart(fig_comp, use_container_width=True)

    st.write("#### Detalle Consolidado por Sucursal")
    st.dataframe(
        df_sucursales[[
            "Sucursal", "Stock_Total", "Items",
            "Vivo", "Durmiente", "Obsoleto", "Muerto"
        ]].style.format({
            "Stock_Total": "${:,.2f} M",
            "Items": "{:,}",
            "Vivo": "${:,.2f} M",
            "Durmiente": "${:,.2f} M",
            "Obsoleto": "${:,.2f} M",
            "Muerto": "${:,.2f} M",
        }),
        use_container_width=True
    )

# ==========================================
# 2. COMPARATIVO MES PASADO (NOV VS OCT)
# ==========================================
with tabs[1]:
    st.subheader("🔄 Comparativo de Gestión: Noviembre vs. Octubre 2026")
    st.caption(
        "Evolución intermensual del capital inmovilizado y rotación VDOM consolidada y por sucursal."
    )

    diff_total = stock_tot_nov - stock_tot_oct
    diff_vivo = vivo_nov - vivo_oct
    diff_dur_obs = dur_obs_nov - dur_obs_oct
    diff_muerto = muerto_nov - muerto_oct

    cm1, cm2, cm3, cm4 = st.columns(4)
    cm1.metric(
        "Stock Total Reposición",
        f"${stock_tot_nov:,.2f} M",
        f"{diff_total:+,.2f} M (+{(diff_total/stock_tot_oct)*100:.1f}%)",
        delta_color="off"
    )
    cm2.metric(
        "Stock Vivo (Saludable)",
        f"${vivo_nov:,.2f} M",
        f"{diff_vivo:+,.2f} M (-1,1 p.p.)",
        delta_color="normal"
    )
    cm3.metric(
        "Stock Durmiente / Obsoleto",
        f"${dur_obs_nov:,.2f} M",
        f"{diff_dur_obs:+,.2f} M (-0,6 p.p.)",
        delta_color="normal"
    )
    cm4.metric(
        "Stock Muerto (Inmovilizado)",
        f"${muerto_nov:,.2f} M",
        f"{diff_muerto:+,.2f} M (+1,7 p.p.)",
        delta_color="inverse"
    )

    st.markdown("---")

    st.write("### 1. Nivel Consolidado General")
    col_cmp1, col_cmp2 = st.columns(2)
    with col_cmp1:
        st.write("#### Variación del Stock por Categoría VDOM ($ Millones)")
        df_comp_vdom = pd.DataFrame([
            {"Categoría": "Stock Vivo", "Octubre": vivo_oct, "Noviembre": vivo_nov},
            {"Categoría": "Durmiente / Obsoleto", "Octubre": dur_obs_oct, "Noviembre": dur_obs_nov},
            {"Categoría": "Stock Muerto", "Octubre": muerto_oct, "Noviembre": muerto_nov}
        ])
        df_comp_melt = df_comp_vdom.melt(
            id_vars=["Categoría"],
            value_vars=["Octubre", "Noviembre"],
            var_name="Mes",
            value_name="Monto"
        )
        fig_comp_bar = px.bar(
            df_comp_melt,
            x="Categoría",
            y="Monto",
            color="Mes",
            barmode="group",
            text="Monto",
            color_discrete_map={"Octubre": "#95a5a6", "Noviembre": "#3498db"}
        )
        fig_comp_bar.update_traces(texttemplate="$%{text:,.1f} M", textposition="inside")
        fig_comp_bar.update_layout(yaxis_title="Millones de Pesos")
        st.plotly_chart(fig_comp_bar, use_container_width=True)

    with col_cmp2:
        st.write("#### Variación Neta de Capital en Noviembre ($ Millones)")
        fig_wat = go.Figure(go.Waterfall(
            name="Variación Capital",
            orientation="v",
            measure=["absolute", "relative", "relative", "relative", "total"],
            x=["Octubre Base", "Stock Vivo", "Durmiente/Obs.", "Stock Muerto", "Noviembre Cierre"],
            textposition="outside",
            text=[
                f"${stock_tot_oct:,.1f} M",
                f"{diff_vivo:+,.1f} M",
                f"{diff_dur_obs:+,.1f} M",
                f"{diff_muerto:+,.1f} M",
                f"${stock_tot_nov:,.1f} M"
            ],
            y=[stock_tot_oct, diff_vivo, diff_dur_obs, diff_muerto, 0],
            connector={"line": {"color": "#7f8c8d"}},
            decreasing={"marker": {"color": "#2ecc71"}},
            increasing={"marker": {"color": "#3498db"}},
            totals={"marker": {"color": "#2c3e50"}}
        ))
        fig_wat.update_layout(yaxis_title="Millones de Pesos")
        st.plotly_chart(fig_wat, use_container_width=True)

    st.markdown("---")

    st.write("### 2. Comparativo Específico por Sucursal (Octubre vs. Noviembre)")
    st.caption(
        "Evolución del volumen total, salud del stock y comportamiento de inmovilizados por boca de venta."
    )

    col_suc_cmp1, col_suc_cmp2 = st.columns(2)
    with col_suc_cmp1:
        st.write("####
