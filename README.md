# 🌍 Dashboard Interactivo: Factores Asociados a la Esperanza de Vida (OMS)

Este repositorio contiene la aplicación web interactiva desarrollada para la Tarea 4 del curso Programación para el Análisis de Datos de la UNAD.

## 🔗 Enlaces Oficiales del Proyecto

* **Dashboard Desplegado en Streamlit Cloud:** https://dashboard-esperanza-vida-oms-8osvzvsxd2zz4dryepmtym.streamlit.app/
* **Repositorio Público en GitHub:** https://github.com/YosyLoaiza/dashboard-esperanza-vida-OMS

## 📝 Descripción del Proyecto

El propósito de este proyecto es adaptar y comunicar de forma interactiva los hallazgos del Análisis Exploratorio de Datos (EDA) realizado previamente sobre el conjunto de datos de la OMS. La aplicación está diseñada para una audiencia no técnica y tomadores de decisiones gerenciales.

El dashboard examina una base de datos global con **2.938 registros de 193 países** recolectados entre los años **2000 y 2015**, permitiendo analizar cómo los años de escolaridad y el estatus de desarrollo socioeconómico se asocian con la longevidad de las poblaciones.

## 📊 Hallazgos Principales (con Cifras Reales del Dataset)

1. **Brecha de Longevidad por Estatus de Desarrollo:**
   * Los países categorizados como **Desarrollados (`Developed`)** registran una esperanza de vida promedio de **79.2 años** ($n = 512$).
   * Los países **En Desarrollo (`Developing`)** registran un promedio de **67.1 años** ($n = 2.416$).
   * Existe una diferencia de **12.1 años de vida**, la cual es estadísticamente significativa mediante la **Prueba t de Welch** ($t = 47.87, p < 0.0001$).
2. **Fuerte Asociación Positiva con la Educación:**
   * La variable `Schooling` (años de escolaridad promedio) muestra la mayor correlación positiva con la esperanza de vida ($r = +0.75$), evidenciando que mayores niveles educativos acompañan a poblaciones con mayor longevidad.
3. **Evolución Temporal Constante:**
   * Durante el periodo 2000–2015, ambas categorías de países mostraron una tendencia ascendente gradual en su promedio de longevidad, manteniendo constante la brecha estructural de ~12 años.

## 🖼️ Vista Previa del Dashboard

*(Inserta aquí la captura de pantalla de tu dashboard en producción desplegado en Streamlit Cloud)*

## 🛠️ Características de la Aplicación Streamlit (`app.py`)

1. **Filtros Dinámicos en Sidebar:**
   * Selección por estatus de desarrollo (`Status`) mediante `st.sidebar.multiselect`.
   * Selección del rango de años (`Year`) mediante `st.sidebar.slider`.
2. **Métricas en Tiempo Real (`st.metric`):**
   * Cálculo automático del total de registros, media de esperanza de vida, desviación estándar y promedio de escolaridad.
3. **Visualizaciones en Pestañas (`st.tabs`):**
   * *Pestaña 1:* Scatter plot de Escolaridad vs. Longevidad con línea de tendencia y conclusión.
   * *Pestaña 2:* Diagrama de caja (Boxplot) de longevidad por estatus con conclusión.
   * *Pestaña 3:* Gráfico de línea con la tendencia temporal (2000–2015) con conclusión.
4. **Cálculo Dinámico de la Prueba t de Welch:**
   * Implementación activa en Python con `scipy.stats.ttest_ind(..., equal_var=False)` que calcula en tiempo real el estadístico $t$, el valor $p$ y la tabla gerencial de muestras.

## 💻 Instrucciones para Ejecución Local

Si deseas clonar y ejecutar este proyecto localmente, sigue estos pasos:

1. **Clonar el repositorio:**
   ```bash
   git clone https://github.com/YosyLoaiza/dashboard-esperanza-vida-OMS.git
   cd dashboard-esperanza-vida-OMS
   ```

2. **Crear y activar un entorno virtual:**
   ```bash
   python -m venv venv
   source venv/bin/activate
   ```

3. **Instalar las dependencias requeridas:**
   ```bash
   pip install -r requirements.txt
   ```

4. **Ejecutar la aplicación Streamlit:**
   ```bash
   streamlit run app.py
   ```

5. **Acceder en el navegador:**
   La aplicación se abrirá automáticamente en `http://localhost:8501`.

## 📂 Estructura del Repositorio

* `app.py`: Script principal de la aplicación en Streamlit.
* `Dataset_E_Life_Expectancy_(WHO).csv`: Archivo de datos de la OMS (se mantiene una única copia en la raíz para evitar archivos duplicados).
* `requirements.txt`: Librerías necesarias para la ejecución y despliegue en la nube.
* `README.md`: Documentación y presentación del proyecto.

## 👤 Información del Autor y Curso

* **Autor:** Yosy Loaiza
* **Curso:** Programación para el Análisis de Datos (Código: 203008069)
* **Institución:** Universidad Nacional Abierta y a Distancia (UNAD)
* **Fecha:** 2026