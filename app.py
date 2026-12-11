import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go

st.set_page_config(
    page_title="Autolux - Control de Stock y Posventa",
    layout="wide",
    page_icon="📦"
)

st.title("📦 Autolux S.A. - Tablero de Control de Stock y Posventa")
st.caption(
    "Cierre Oficial Noviembre 2026 (Consolidado SIAC & Control de Gestión Grupo Cenoa)"
)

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
# (Ambos meses consolidados a Costo de Reposición oficial SIAC)
# ==========================================
stock_tot_nov = 3239.87
items_tot_nov = 9054
vivo_nov = 1940.81
dur_obs_nov = 314.48
muerto_nov = 984.57

stock_tot_oct = 3144.70
items_tot_oct = 8945
vivo_oct = 1878.38
dur_obs_oct = 307.98
muerto_oct = 958.33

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
        "Stock_Oct": 308.37,
        "Stock_Nov": 347.82,
        "Diff_Stock": 39.45,
        "Vivo_Oct": 148.42,
        "Vivo_Nov": 178.38,
        "Diff_Vivo": 29.96,
        "Muerto_Oct": 145.02,
        "Muerto_Nov": 149.44,
        "Diff_Muerto": 4.42,
        "Items_Oct": 1242,
        "Items_Nov": 1238,
        "Diff_Items": -4,
        "Diagnostico": "Mejora de mezcla VDOM: Stock Vivo sube de 48,1% a 51,3% (+$30,0 M) y baja peso del Muerto (de 47,0% a 43,0%)."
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
        f"↓ {(muerto_nov/stock_tot_nov)*100:.1f}%",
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
            {"Sucursal": r["Sucursal"], "Categoría": "Vivo", "Monto": r["Vivo"]}
            for _, r in df_sucursales.iterrows()
        ] + [
            {"Sucursal": r["Sucursal"], "Categoría": "Durmiente/Obs.", "Monto": r["Durmiente"] + r["Obsoleto"]}
            for _, r in df_sucursales.iterrows()
        ] + [
            {"Sucursal": r["Sucursal"], "Categoría": "Muerto", "Monto": r["Muerto"]}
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
        "Evolución intermensual homogénea (4 sucursales valuadas a Costo de Reposición oficial SIAC)."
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
        f"{diff_vivo:+,.2f} M (+0,2 p.p.)",
        delta_color="normal"
    )
    cm3.metric(
        "Stock Durmiente / Obsoleto",
        f"${dur_obs_nov:,.2f} M",
        f"{diff_dur_obs:+,.2f} M (-0,1 p.p.)",
        delta_color="normal"
    )
    cm4.metric(
        "Stock Muerto (Inmovilizado)",
        f"${muerto_nov:,.2f} M",
        f"{diff_muerto:+,.2f} M (-0,1 p.p.)",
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
        st.write("#### Comparativo de Stock Total por Sucursal ($ Millones)")
        df_suc_melt = df_comp_sucursales.melt(
            id_vars=["Sucursal"],
            value_vars=["Stock_Oct", "Stock_Nov"],
            var_name="Periodo",
            value_name="Stock"
        )
        df_suc_melt["Mes"] = df_suc_melt["Periodo"].map({
            "Stock_Oct": "Octubre",
            "Stock_Nov": "Noviembre"
        })
        fig_suc_comp = px.bar(
            df_suc_melt,
            x="Sucursal",
            y="Stock",
            color="Mes",
            barmode="group",
            text="Stock",
            color_discrete_map={"Octubre": "#95a5a6", "Noviembre": "#e67e22"}
        )
        fig_suc_comp.update_traces(texttemplate="$%{text:,.1f} M", textposition="inside")
        fig_suc_comp.update_layout(yaxis_title="Millones de Pesos")
        st.plotly_chart(fig_suc_comp, use_container_width=True)

    with col_suc_cmp2:
        st.write("#### Evolución de Stock Muerto por Sucursal ($ Millones)")
        df_muerto_melt = df_comp_sucursales.melt(
            id_vars=["Sucursal"],
            value_vars=["Muerto_Oct", "Muerto_Nov"],
            var_name="Periodo",
            value_name="Stock_Muerto"
        )
        df_muerto_melt["Mes"] = df_muerto_melt["Periodo"].map({
            "Muerto_Oct": "Octubre",
            "Muerto_Nov": "Noviembre"
        })
        fig_muerto_comp = px.bar(
            df_muerto_melt,
            x="Sucursal",
            y="Stock_Muerto",
            color="Mes",
            barmode="group",
            text="Stock_Muerto",
            color_discrete_map={"Octubre": "#95a5a6", "Noviembre": "#e74c3c"}
        )
        fig_muerto_comp.update_traces(texttemplate="$%{text:,.1f} M", textposition="inside")
        fig_muerto_comp.update_layout(yaxis_title="Millones de Pesos (Menor es mejor)")
        st.plotly_chart(fig_muerto_comp, use_container_width=True)

    st.write("#### Ficha Comparativa Detallada por Sucursal")
    suc_sel = st.selectbox(
        "Seleccione la sucursal para auditar su variación:",
        df_comp_sucursales["Sucursal"].tolist(),
        index=2
    )
    row_sel = df_comp_sucursales[df_comp_sucursales["Sucursal"] == suc_sel].iloc[0]

    cs1, cs2, cs3, cs4 = st.columns(4)
    cs1.metric(
        "Stock Total Reposición",
        f"${row_sel['Stock_Nov']:,.2f} M",
        f"{row_sel['Diff_Stock']:+,.2f} M vs Oct",
        delta_color="off"
    )
    cs2.metric(
        "Stock Vivo (Saludable)",
        f"${row_sel['Vivo_Nov']:,.2f} M",
        f"{row_sel['Diff_Vivo']:+,.2f} M vs Oct",
        delta_color="normal"
    )
    cs3.metric(
        "Stock Muerto (Inmovilizado)",
        f"${row_sel['Muerto_Nov']:,.2f} M",
        f"{row_sel['Diff_Muerto']:+,.2f} M vs Oct",
        delta_color="inverse"
    )
    cs4.metric(
        "Ítems en Stock",
        f"{row_sel['Items_Nov']:,}",
        f"{row_sel['Diff_Items']:+d} códigos",
        delta_color="off"
    )
    st.info(f"💡 **Diagnóstico de {suc_sel}:** {row_sel['Diagnostico']}")

    st.write("#### Matriz Comparativa Completa por Sucursal")
    st.dataframe(
        df_comp_sucursales[[
            "Sucursal", "Stock_Oct", "Stock_Nov", "Diff_Stock",
            "Vivo_Oct", "Vivo_Nov", "Diff_Vivo",
            "Muerto_Oct", "Muerto_Nov", "Diff_Muerto", "Diagnostico"
        ]].style.format({
            "Stock_Oct": "${:,.2f} M",
            "Stock_Nov": "${:,.2f} M",
            "Diff_Stock": "{:+,.2f} M",
            "Vivo_Oct": "${:,.2f} M",
            "Vivo_Nov": "${:,.2f} M",
            "Diff_Vivo": "{:+,.2f} M",
            "Muerto_Oct": "${:,.2f} M",
            "Muerto_Nov": "${:,.2f} M",
            "Diff_Muerto": "{:+,.2f} M",
        }),
        use_container_width=True
    )

# ==========================================
# 3. LUX SALTA
# ==========================================
with tabs[2]:
    st.subheader("🔴 Lux Salta - Análisis Operativo Noviembre 2026")
    cs1, cs2, cs3, cs4 = st.columns(4)
    cs1.metric("Stock Reposición", "$1.659,37 M", "3.688 ítems")
    cs2.metric("Stock Vivo", "$1.034,04 M", "62,3% del total")
    cs3.metric("Stock Muerto", "$438,58 M", "26,4% del total")
    cs4.metric("Venta Neta Repuestos", "$492,86 M", "Margen s/Cto: 36,5%")

    st.markdown("---")
    st.write("#### Facturación y Rendimiento Comercial de Posventa")
    df_salta_vtas = pd.DataFrame([
        {
            "Línea": "Repuestos Mostrador / Flotilleros",
            "Venta_Neta": 227.43,
            "Costo": 172.20,
            "Utilidad": 55.23,
            "Margen_Cto": "32,1%"
        },
        {
            "Línea": "Repuestos Taller",
            "Venta_Neta": 265.43,
            "Costo": 188.76,
            "Utilidad": 76.67,
            "Margen_Cto": "40,6%"
        },
        {
            "Línea": "Mano de Obra Taller",
            "Venta_Neta": 234.40,
            "Costo": 0.56,
            "Utilidad": 233.84,
            "Margen_Cto": "S/D (Neto)"
        },
        {
            "Línea": "Lubricantes Taller",
            "Venta_Neta": 91.37,
            "Costo": 57.75,
            "Utilidad": 33.62,
            "Margen_Cto": "58,2%"
        }
    ])
    st.dataframe(
        df_salta_vtas.style.format({
            "Venta_Neta": "${:,.2f} M",
            "Costo": "${:,.2f} M",
            "Utilidad": "${:,.2f} M"
        }),
        use_container_width=True
    )

# ==========================================
# 4. LUX JUJUY
# ==========================================
with tabs[3]:
    st.subheader("🟢 Lux Jujuy - Análisis Operativo Noviembre 2026")
    cj1, cj2, cj3, cj4 = st.columns(4)
    cj1.metric("Stock Reposición", "$1.029,56 M", "3.443 ítems")
    cj2.metric("Stock Vivo", "$596,29 M", "57,9% del total")
    cj3.metric("Stock Muerto", "$334,23 M", "32,5% del total")
    cj4.metric("Venta Neta Repuestos", "$437,86 M", "Margen s/Cto: 36,4%")

    st.markdown("---")
    st.write("#### Facturación y Rendimiento Comercial de Posventa")
    df_jujuy_vtas = pd.DataFrame([
        {
            "Línea": "Repuestos Mostrador / Flotilleros",
            "Venta_Neta": 172.11,
            "Costo": 129.68,
            "Utilidad": 42.43,
            "Margen_Cto": "32,7%"
        },
        {
            "Línea": "Repuestos Taller",
            "Venta_Neta": 265.74,
            "Costo": 191.26,
            "Utilidad": 74.49,
            "Margen_Cto": "38,9%"
        },
        {
            "Línea": "Mano de Obra Taller",
            "Venta_Neta": 130.97,
            "Costo": 0.31,
            "Utilidad": 130.66,
            "Margen_Cto": "S/D (Neto)"
        },
        {
            "Línea": "Lubricantes Taller",
            "Venta_Neta": 48.62,
            "Costo": 31.57,
            "Utilidad": 17.04,
            "Margen_Cto": "54,0%"
        }
    ])
    st.dataframe(
        df_jujuy_vtas.style.format({
            "Venta_Neta": "${:,.2f} M",
            "Costo": "${:,.2f} M",
            "Utilidad": "${:,.2f} M"
        }),
        use_container_width=True
    )

# ==========================================
# 5. LUX LAS LAJITAS
# ==========================================
with tabs[4]:
    st.subheader("🟡 Lux Las Lajitas - Análisis Operativo Noviembre 2026")
    cl1, cl2, cl3, cl4 = st.columns(4)
    cl1.metric("Stock Reposición", "$203,12 M", "685 ítems")
    cl2.metric("Stock Vivo", "$132,10 M", "65,0% del total")
    cl3.metric("Stock Muerto", "$62,32 M", "30,7% del total")
    cl4.metric("Venta Neta Repuestos", "$97,65 M", "Margen s/Cto: 32,8%")

    st.markdown("---")
    st.write("#### Facturación y Rendimiento Comercial de Posventa")
    df_lajitas_vtas = pd.DataFrame([
        {
            "Línea": "Repuestos Mostrador / Flotilleros",
            "Venta_Neta": 28.87,
            "Costo": 22.15,
            "Utilidad": 6.72,
            "Margen_Cto": "30,3%"
        },
        {
            "Línea": "Repuestos Taller",
            "Venta_Neta": 68.79,
            "Costo": 51.36,
            "Utilidad": 17.42,
            "Margen_Cto": "33,9%"
        },
        {
            "Línea": "Mano de Obra Taller",
            "Venta_Neta": 53.25,
            "Costo": 0.12,
            "Utilidad": 53.13,
            "Margen_Cto": "S/D (Neto)"
        },
        {
            "Línea": "Lubricantes Taller",
            "Venta_Neta": 17.58,
            "Costo": 10.87,
            "Utilidad": 6.71,
            "Margen_Cto": "61,7%"
        }
    ])
    st.dataframe(
        df_lajitas_vtas.style.format({
            "Venta_Neta": "${:,.2f} M",
            "Costo": "${:,.2f} M",
            "Utilidad": "${:,.2f} M"
        }),
        use_container_width=True
    )

# ==========================================
# 6. LUX TARTAGAL
# ==========================================
with tabs[5]:
    st.subheader("🔵 Lux Tartagal - Análisis Operativo Noviembre 2026")
    st.info(
        "ℹ️ **Evolución VDOM Real (Octubre vs. Noviembre):** Con ambos cierres oficiales homologados a "
        "**Costo de Reposición**, Lux Tartagal mejoró su salud de inventario: el **Stock Vivo** subió de "
        "$148,42 M (48,1%) a **$178,38 M (51,3%)**, mientras que el **Stock Muerto** redujo su peso relativo "
        "del 47,0% al **43,0%** ($145,02 M en Oct vs. $149,44 M en Nov, variación de +3,0% explicada por "
        "actualización de lista de precios, con baja neta de 4 ítems totales: 1.242 a 1.238)."
    )
    ct1, ct2, ct3, ct4 = st.columns(4)
    ct1.metric("Stock Reposición", "$347,82 M", "+$39,45 M vs Oct (1.238 ítems)")
    ct2.metric("Stock Vivo", "$178,38 M", "51,3% del total (+3,2 p.p.)")
    ct3.metric("Stock Muerto", "$149,44 M", "43,0% del total (-4,0 p.p.)")
    ct4.metric("Facturación Taller Total", "$110,92 M", "Margen Rep. Taller: 49,2%")

    st.markdown("---")
    st.write("#### Desglose VDOM Tartagal (Costo de Reposición vs. Última Compra)")
    df_tart_vdom = pd.DataFrame([
        {
            "Categoría VDOM": "Stock Vivo (<= 6 meses)",
            "Cto_Ult_Compra": 170.73,
            "Cto_Reposicion": 178.38,
            "Porc_Reposicion": "51,3%",
            "Items": 425
        },
        {
            "Categoría VDOM": "Stock Durmiente (6 a 9 meses)",
            "Cto_Ult_Compra": 10.29,
            "Cto_Reposicion": 12.27,
            "Porc_Reposicion": "3,5%",
            "Items": 40
        },
        {
            "Categoría VDOM": "Stock Obsoleto (9 a 12 meses)",
            "Cto_Ult_Compra": 7.11,
            "Cto_Reposicion": 7.72,
            "Porc_Reposicion": "2,2%",
            "Items": 42
        },
        {
            "Categoría VDOM": "Stock Muerto (> 12 meses)",
            "Cto_Ult_Compra": 33.16,
            "Cto_Reposicion": 149.44,
            "Porc_Reposicion": "43,0%",
            "Items": 731
        }
    ])
    st.dataframe(
        df_tart_vdom.style.format({
            "Cto_Ult_Compra": "${:,.2f} M",
            "Cto_Reposicion": "${:,.2f} M",
            "Items": "{:,}"
        }),
        use_container_width=True
    )

    st.write("#### Rendimiento de Taller y Posventa en Tartagal (Noviembre 2026)")
    df_tart_vtas = pd.DataFrame([
        {
            "Rubro Taller": "Repuestos Facturados en Taller",
            "Venta_Neta": 49.87,
            "Costo": 33.42,
            "Utilidad": 16.45,
            "Margen_Cto": "49,2%"
        },
        {
            "Rubro Taller": "Mano de Obra Taller",
            "Venta_Neta": 40.66,
            "Costo": 0.10,
            "Utilidad": 40.56,
            "Margen_Cto": "S/D (Neto)"
        },
        {
            "Rubro Taller": "Lubricantes Taller",
            "Venta_Neta": 16.32,
            "Costo": 10.18,
            "Utilidad": 6.13,
            "Margen_Cto": "60,2%"
        },
        {
            "Rubro Taller": "Trabajos de Terceros",
            "Venta_Neta": 4.07,
            "Costo": 2.72,
            "Utilidad": 1.35,
            "Margen_Cto": "49,5%"
        }
    ])
    st.dataframe(
        df_tart_vtas.style.format({
            "Venta_Neta": "${:,.2f} M",
            "Costo": "${:,.2f} M",
            "Utilidad": "${:,.2f} M"
        }),
        use_container_width=True
    )

# ==========================================
# 7. PLAN TÁCTICO VDOM
# ==========================================
with tabs[6]:
    st.subheader("🎯 Plan Táctico de Saneamiento y Absorción de Stock (VDOM)")
    st.markdown("""
    ### Diagnóstico y Estrategia de Cierre de Año (Diciembre 2026)
    1. **Redistribución de Stock Muerto ($984,57 M inmovilizados — 30,4%):**
       * Priorizar la transferencia intersucursal de los **731 ítems muertos de Tartagal ($149,44 M — 43,0%)** y de **Jujuy ($334,23 M)** que tengan demanda activa en Salta.
    2. **Liquidación de Stock Durmiente y Obsoleto ($314,48 M — 9,7%):**
       * Aplicar paquetes de mantenimiento preventivo y campañas de servicio para unidades fuera de garantía con bonificaciones escalonadas en repuestos obsoletos seleccionados.
    3. **Control de Compras y Cobertura:**
       * Mantener la reposición estrictamente acotada a códigos de rotación comprobada en **Stock Vivo ($1.940,81 M — 59,9%)** y replicar el desagote logrado en Las Lajitas (-$32,92 M).
    """)
