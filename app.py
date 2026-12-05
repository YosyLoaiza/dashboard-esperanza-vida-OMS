import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from scipy import stats

# Configuración inicial de la página
st.set_page_config(
    page_title="Dashboard Esperanza de Vida - OMS",
    page_icon="🌍",
    layout="wide"
)

# Estilo general y título principal
st.title("🌍 Dashboard Interactivo: Factores Asociados a la Esperanza de Vida")
st.markdown("""
Esta aplicación permite explorar datos globales de salud de la Organización Mundial de la Salud (OMS) 
para analizar la asociación entre factores socioeconómicos, educativos y la longevidad de las poblaciones.
""")

# Carga eficiente de datos con caché
@st.cache_data
def load_data():
    df = pd.read_csv("Dataset_E_Life_Expectancy_(WHO).csv")
    df.columns = df.columns.str.strip()
    return df

try:
    df = load_data()
except Exception as e:
    st.error(f"Error al cargar el archivo de datos 'Dataset_E_Life_Expectancy_(WHO).csv'. Asegúrate de que esté en la raíz del repositorio. Detalle: {e}")
    st.stop()

# ---------------------------------------------------------
# BARRA LATERAL (FILTROS INTERACTIVOS)
# ---------------------------------------------------------
st.sidebar.header("🔍 Filtros de Exploración")

# Filtro 1: Estatus de desarrollo (Categórico)
status_options = list(df['Status'].unique())
selected_status = st.sidebar.multiselect(
    "Selecciona el Estatus del País:",
    options=status_options,
    default=status_options
)

# Filtro 2: Rango de Años (Numérico)
min_year = int(df['Year'].min())
max_year = int(df['Year'].max())
selected_years = st.sidebar.slider(
    "Selecciona el Rango de Años:",
    min_value=min_year,
    max_value=max_year,
    value=(min_year, max_year)
)

# Aplicar filtros al DataFrame
df_filtered = df[
    (df['Status'].isin(selected_status)) &
    (df['Year'] >= selected_years[0]) &
    (df['Year'] <= selected_years[1])
]

# ---------------------------------------------------------
# SECCIÓN 1: MÉTRICAS CLAVE Y EXPLORACIÓN
# ---------------------------------------------------------
st.subheader("📊 Resumen General de los Datos Filtrados")

if df_filtered.empty:
    st.warning("No hay datos disponibles para los filtros seleccionados.")
else:
    col1, col2, col3, col4 = st.columns(4)
    
    total_records = len(df_filtered)
    mean_life = df_filtered['Life expectancy'].mean()
    std_life = df_filtered['Life expectancy'].std()
    mean_schooling = df_filtered['Schooling'].mean()
    
    col1.metric("Total de Registros", f"{total_records:,}")
    col2.metric("Esperanza de Vida Promedio", f"{mean_life:.1f} años" if pd.notnull(mean_life) else "N/A")
    col3.metric("Desviación Estándar", f"{std_life:.1f} años" if pd.notnull(std_life) else "N/A")
    col4.metric("Escolaridad Promedio", f"{mean_schooling:.1f} años" if pd.notnull(mean_schooling) else "N/A")

    st.markdown("---")

    with st.expander("👀 Ver Tabla de Datos Filtrada"):
        st.dataframe(df_filtered[['Country', 'Year', 'Status', 'Life expectancy', 'Schooling']], use_container_width=True)

# ---------------------------------------------------------
# SECCIÓN 2: VISUALIZACIONES INTERACTIVAS
# ---------------------------------------------------------
st.subheader("📈 Visualizaciones de los Hallazgos Clave")

tab1, tab2, tab3 = st.tabs([
    "Educación vs Longevidad", 
    "Comparación Desarrollados vs En Desarrollo", 
    "Evolución Temporal"
])

sns.set_theme(style="whitegrid")

with tab1:
    st.markdown("#### **Relación entre Años de Estudio y Esperanza de Vida**")
    st.markdown("Este gráfico analiza cómo los años de escolaridad promedio se asocian con la longevidad poblacional.")
    fig1, ax1 = plt.subplots(figsize=(8, 4.5))
    sns.scatterplot(
        data=df_filtered, 
        x='Schooling', 
        y='Life expectancy', 
        hue='Status', 
        alpha=0.7, 
        palette='Set1',
        ax=ax1
    )
    sns.regplot(
        data=df_filtered, 
        x='Schooling', 
        y='Life expectancy', 
        scatter=False, 
        color='black', 
        line_kws={'linestyle': '--'},
        ax=ax1
    )
    ax1.set_title("Escolaridad vs Esperanza de Vida", fontsize=12, fontweight='bold')
    ax1.set_xlabel("Años de Escolaridad Promedio")
    ax1.set_ylabel("Esperanza de Vida (Años)")
    st.pyplot(fig1)
    
    st.info("""
    **Conclusión del gráfico:** Existe una clara tendencia ascendente ($r = 0.75$): los países con mayores promedios de escolaridad tienden a registrar expectativas de vida más elevadas. Esto representa una **asociación positiva**, sugiriendo que la educación acompaña el desarrollo humano.
    """)

with tab2:
    st.markdown("#### **Distribución de la Esperanza de Vida según Estatus de Desarrollo**")
    st.markdown("Compara la variabilidad y promedios de longevidad entre países Desarrollados y En Desarrollo.")
    fig2, ax2 = plt.subplots(figsize=(8, 4.5))
    sns.boxplot(
        data=df_filtered, 
        x='Status', 
        y='Life expectancy', 
        palette='Pastel1',
        ax=ax2
    )
    ax2.set_title("Distribución por Estatus de Desarrollo", fontsize=12, fontweight='bold')
    ax2.set_xlabel("Estatus del País")
    ax2.set_ylabel("Esperanza de Vida (Años)")
    st.pyplot(fig2)
    
    st.info("""
    **Conclusión del gráfico:** La longevidad en países desarrollados se concentra de forma homogénea alrededor de los 79 años, mientras que en países en desarrollo la distribución es más baja (promedio ~67 años) y dispersa, con presencia de valores atípicos inferiores.
    """)

with tab3:
    st.markdown("#### **Tendencia Histórica de la Esperanza de Vida (2000 - 2015)**")
    st.markdown("Evolución anual de la esperanza de vida promedio según el estatus de desarrollo.")
    df_trend = df_filtered.groupby(['Year', 'Status'])['Life expectancy'].mean().reset_index()
    fig3, ax3 = plt.subplots(figsize=(8, 4.5))
    sns.lineplot(
        data=df_trend, 
        x='Year', 
        y='Life expectancy', 
        hue='Status', 
        marker='o',
        ax=ax3
    )
    ax3.set_title("Evolución Promedio Anual por Estatus", fontsize=12, fontweight='bold')
    ax3.set_xlabel("Año")
    ax3.set_ylabel("Esperanza de Vida Promedio (Años)")
    st.pyplot(fig3)
    
    st.info("""
    **Conclusión del gráfico:** Ambas categorías de países muestran un progreso gradual constante en la esperanza de vida promedio entre 2000 y 2015, manteniendo una brecha persistente de aproximadamente 12 años a lo largo de todo el periodo.
    """)

st.markdown("---")

# ---------------------------------------------------------
# SECCIÓN 3: VALIDACIÓN ESTADÍSTICA DINÁMICA (PRUEBA T DE WELCH)
# ---------------------------------------------------------
st.subheader("🧪 Validación Estadística Dinámica (Prueba t de Welch)")

dev_data = df_filtered[df_filtered['Status'] == 'Developed']['Life expectancy'].dropna()
ding_data = df_filtered[df_filtered['Status'] == 'Developing']['Life expectancy'].dropna()

if len(dev_data) > 1 and len(ding_data) > 1:
    t_stat, p_val = stats.ttest_ind(dev_data, ding_data, equal_var=False)
    
    p_val_str = "< 0.0001" if p_val < 0.0001 else f"{p_val:.4e}"
    
    # Tabla Gerencial
    t_table = pd.DataFrame({
        "Estatus del País": ["Desarrollado (Developed)", "En Desarrollo (Developing)"],
        "Tamaño Muestra (n)": [len(dev_data), len(ding_data)],
        "Media Esperanza Vida": [f"{dev_data.mean():.2f} años", f"{ding_data.mean():.2f} años"],
        "Desviación Estándar": [f"{dev_data.std():.2f} años", f"{ding_data.std():.2f} años"]
    })
    
    st.markdown("##### **Tabla Gerencial de Comparación de Grupos**")
    st.table(t_table)
    
    col_t1, col_t2, col_t3 = st.columns(3)
    col_t1.metric("Diferencia de Medias", f"{dev_data.mean() - ding_data.mean():.2f} años")
    col_t2.metric("Estadístico t (Welch)", f"{t_stat:.2f}")
    col_t3.metric("Valor p (p-value)", p_val_str)
    
    st.info(f"""
    **Interpretación Gerencial:**
    * **Brecha Observada:** En los datos seleccionados, los países desarrollados promedian **{dev_data.mean():.1f} años** de esperanza de vida frente a **{ding_data.mean():.1f} años** en países en desarrollo.
    * **Resultado Estadístico:** La prueba t de Welch arroja un estadístico **t = {t_stat:.2f}** y un **p-value {p_val_str}**.
    * **Conclusión Metodológica:** Esta diferencia es **muy poco probable que sea casual**. Se confirma que existe una **asociación estadísticamente significativa** entre el estatus de desarrollo y la longevidad, aclarando que se trata de una relación observada y **no de una causa directa demostrada**.
    """)
else:
    st.warning("No hay suficientes datos en ambos grupos para calcular dinámicamente la Prueba t de Welch con los filtros actuales.")

st.markdown("---")

# ---------------------------------------------------------
# SECCIÓN 4: HALLAZGOS Y RECOMENDACIONES (NARRATIVA)
# ---------------------------------------------------------
st.subheader("📌 Conclusiones y Recomendaciones Gerenciales")

st.markdown("""
1. **Promover la Escolaridad:** Dado que los años de estudio muestran la mayor asociación positiva con la longevidad ($r = 0.75$), fortalecer el acceso a la educación constituye una hipótesis clave de desarrollo social.
2. **Atender Desigualdades Territoriales:** La brecha observada de ~12 años sugiere focalizar intervenciones de infraestructura y apoyo institucional en regiones en desarrollo.
3. **Monitoreo Continuo:** La tendencia temporal ascendente (2000-2015) respalda mantener esfuerzos de seguimiento de indicadores globales de salud pública.
""")
