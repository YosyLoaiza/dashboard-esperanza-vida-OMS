# 🌍 Dashboard Interactivo: Factores Determinantes de la Esperanza de Vida (OMS)

Este repositorio contiene la aplicación web desarrollada para la **Tarea 4 - Comunicación de resultados mediante dashboard interactivo** del curso *Programación para el Análisis de Datos* (Código: 203008069) de la Universidad Nacional Abierta y a Distancia (UNAD).

---

## 🔗 Enlaces del Proyecto

* **Dashboard Desplegado en Streamlit Cloud:** `[Poner aquí el enlace público de Streamlit Share]`
* **Repositorio en GitHub:** `[Poner aquí el enlace de tu repositorio de GitHub]`

---

## 📝 Descripción del Proyecto

El objetivo principal de esta aplicación es transformar un análisis exploratorio de datos (EDA) previo en una herramienta interactiva, visual e intuitiva diseñada para tomadores de decisiones y audiencias no técnicas. 

A través del dashboard es posible examinar cómo influyen factores socioeconómicos, educativos y de salud en la esperanza de vida de 193 países evaluados entre los años 2000 y 2015 por la Organización Mundial de la Salud (OMS).

---

## 🛠️ Características Principales del Dashboard

1. **Filtros Dinámicos en Barra Lateral:**
   * Selección múltiple por estatus de desarrollo (`Developed` vs `Developing`).
   * Deslizador numérico para filtrar rangos de años (2000 a 2015).
2. **Métricas en Tiempo Real:**
   * Actualización instantánea del total de registros, media de esperanza de vida, desviación estándar y escolaridad promedio.
3. **Visualizaciones Interactivas:**
   * Gráfico de dispersión con línea de tendencia: Escolaridad vs. Esperanza de vida.
   * Diagrama de caja (Boxplot): Distribución de longevidad por estatus de desarrollo.
   * Gráfico de líneas temporales: Evolución histórica del promedio de vida.
4. **Validación Estadística Clara:**
   * Explicación sin jerga técnica de la prueba $t$ de Welch que demuestra la brecha significativa de 12 años entre países desarrollados y en desarrollo.

---

## 💻 Instrucciones para Ejecución Local

Si deseas ejecutar esta aplicación en tu equipo local, sigue estos pasos:

1. **Clonar el repositorio:**
   ```bash
   git clone https://github.com/tu-usuario/tu-repositorio.git
   cd tu-repositorio
   ```

2. **Crear y activar un entorno virtual (opcional pero recomendado):**
   ```bash
   python -m venv venv
   source venv/bin/activate  # En Linux/Mac
   venv\Scripts\activate     # En Windows
   ```

3. **Instalar las dependencias:**
   ```bash
   pip install -r requirements.txt
   ```

4. **Ejecutar la aplicación Streamlit:**
   ```bash
   streamlit run app.py
   ```

5. **Acceder en el navegador:**
   La aplicación se abrirá automáticamente en `http://localhost:8501`.

---

## 📂 Archivos en el Repositorio

* `app.py`: Script principal en Python con la lógica de Streamlit y visualizaciones.
* `Dataset_E_Life_Expectancy_(WHO).csv`: Dataset original de la OMS.
* `requirements.txt`: Lista de librerías y dependencias para el despliegue.
* `README.md`: Documentación y presentación del proyecto.
