# 📊 ¿Por qué se van nuestros empleados? Dashboard de rotación de personal (IBM HR Analytics)

[![Streamlit App](https://static.streamlit.io/badges/streamlit_badge_black_white.svg)](https://luzkarimesuarezyepez8-glitch-tarea-4-app-glx4yx.streamlit.app/)

**Dashboard publicado:**https://luzkarimesuarezyepez8-glitch-tarea-4-app-glx4yx.streamlit.app/ 
**Repositorio:** https://github.com/luzkarimesuarezyepez8-glitch/Tarea-4

---

## Descripción del proyecto

Este proyecto es la **Tarea 4 – Comunicación de resultados mediante dashboard interactivo** del curso
*Programación para el Análisis de Datos* de la UNAD. Transforma el análisis exploratorio de datos (EDA)
realizado en la Tarea 3 en un tablero interactivo, publicado en internet y pensado para una audiencia
**no técnica**: la Dirección de Gestión del Talento Humano y los líderes de área.

Se utilizó el dataset **IBM HR Analytics Employee Attrition & Performance** (Kaggle), con 1.470 empleados y
35 variables, sin valores faltantes ni duplicados. La variable central es `Attrition` (si el empleado dejó
la empresa): 237 empleados (16,12 %) se fueron. Se eligió porque la rotación de personal genera costos de
selección, inducción y formación, y pérdida de conocimiento, y porque el dataset reúne variables
demográficas, salariales, de trayectoria y de satisfacción que permiten entender **quiénes se van y en
qué condiciones**. Los datos son ficticios, creados por IBM con fines educativos.

El dashboard **no es un análisis nuevo**: presenta los mismos datos y conclusiones de la Tarea 3 de forma
interactiva. Permite filtrar por departamento, cargo, horas extras, edad e ingreso mensual, y cuenta la
historia en cuatro pestañas: contexto → factores de riesgo → validación estadística → plan de acción.

## Captura del dashboard

![Dashboard funcionando](dashboard.png)

## Hallazgos principales del EDA

1. **Horas extras:** la rotación es de 30,5 % entre quienes hacen horas extras frente a 10,4 % entre quienes no (casi 3 veces más). Chi-cuadrado = 87,56; p < 0,000001.
2. **Salario:** quienes se fueron ganaban en promedio USD 4.787,09 frente a USD 6.832,74 de quienes se quedaron (t de Welch = 7,4826; p < 0,000001). El salario está muy ligado al nivel del cargo (r = 0,950), por lo que no se interpreta como causa.
3. **Antigüedad:** el 29,8 % de los empleados con 0–2 años en la empresa se fue, frente a 8,1 % de quienes llevan más de 10 años.
4. **Cargo y área:** los Representantes de ventas tienen la mayor rotación (39,8 %); por departamento, Ventas (20,6 %) y Recursos Humanos (19,0 %) superan a Investigación y Desarrollo (13,8 %).
5. **Bienestar:** solteros (25,5 %), empleados con equilibrio vida-trabajo «malo» (31,3 %) y con satisfacción laboral «baja» (22,8 %) rotan por encima del promedio.

> Todas las asociaciones son descriptivas y no demuestran causalidad.

## Contenido del dashboard

| Sección | Contenido |
|---|---|
| **Panel lateral (filtros)** | Departamento, cargo y horas extras (`st.multiselect`); edad e ingreso mensual (`st.slider`); botón para restablecer filtros |
| **Indicadores (KPIs)** | Empleados filtrados, tasa de rotación, ingreso mensual mediano y % con horas extras, comparados con el promedio global |
| **1 · Resumen ejecutivo y contexto** | Problemática, audiencia, qué se analizó, hallazgo principal y distribución de `Attrition` |
| **2 · Exploración y factores de riesgo** | Métricas clave (registros, media, desviación estándar, mediana), tabla filtrable (`st.dataframe`) con descarga CSV y 6 gráficos interactivos con interpretación ejecutiva |
| **3 · Validación estadística (Tarea 3)** | Prueba t de Welch y chi-cuadrado de la Tarea 3 explicadas en lenguaje claro, e impulsores de riesgo por perfil |
| **4 · Hallazgos y plan de acción** | Narrativa: ¿Qué analicé? ¿Qué encontré? ¿Qué significa? ¿Qué se recomendaría?, dos gráficos clave y plan de acción priorizado |

**Diseño visual:** tema propio en `.streamlit/config.toml` (azul corporativo para permanencia y coral para
rotación, paleta verificada para daltonismo), encabezado destacado con los filtros activos, tarjetas de
indicadores, pestañas tipo «píldora», gráficos en tarjetas y cajas de «lectura ejecutiva» bajo cada gráfico.

Si una combinación de filtros no deja registros, el dashboard muestra un aviso (`st.warning`) en lugar de fallar.


## Estructura del repositorio

```
├── app.py                                  # Código principal del dashboard (Streamlit + Plotly)
├── WA_Fn-UseC_-HR-Employee-Attrition.csv   # Dataset (≈ 228 KB)
├── requirements.txt                        # Librerías necesarias
├── .streamlit/
│   └── config.toml                         # Tema visual (colores, bordes, tipografía)
├── dashboard.png                           # Captura de pantalla para este README
└── README.md                               # Este documento
```

## Instalación y ejecución local

1. Instalar **Python 3.10 o superior** (https://www.python.org/downloads/).
2. Clonar el repositorio y entrar a la carpeta:
   ```bash
   git clone https://github.com/luzkarimesuarezyepez8-glitch/Tarea-4.git
   cd Tarea-4
   ```
3. (Opcional, recomendado) Crear y activar un entorno virtual:
   ```bash
   python -m venv venv
   # Windows
   venv\Scripts\activate
   # macOS / Linux
   source venv/bin/activate
   ```
4. Instalar las dependencias:
   ```bash
   pip install -r requirements.txt
   ```
5. Ejecutar el dashboard:
   ```bash
   streamlit run app.py
   ```
6. Abrir en el navegador http://localhost:8501 (normalmente se abre solo).

## Publicación en Streamlit Community Cloud

1. Subir estos archivos a un repositorio **público** de GitHub (incluida la carpeta oculta `.streamlit/`).
2. Entrar a https://share.streamlit.io con la cuenta de GitHub y pulsar **Create app / New app**.
3. Seleccionar el repositorio, la rama `main` y el archivo principal `app.py`; pulsar **Deploy**.
4. Esperar de 2 a 5 minutos y copiar la URL pública (`https://usuario-nombre-app.streamlit.app`) en este README.

## Tecnologías

Python · Streamlit · Plotly · pandas · NumPy · CSS

## Autoría

- **Estudiante:** Luz Karime Suárez Yepez
- **Grupo:** 04
- **Curso:** Programación para el Análisis de Datos (código 203008069)
- **Tutor:** Gerardo Avendaño
- **Universidad:** Universidad Nacional Abierta y a Distancia – UNAD, Escuela de Ciencias Básicas, Tecnología e Ingeniería (ECBTI)
- **Fecha:**  4 de diciembre de 2026

**Fuente de datos:** pavansubhasht. (s. f.). *IBM HR Analytics Employee Attrition & Performance* [Conjunto de datos]. Kaggle. https://www.kaggle.com/datasets/pavansubhasht/ibm-hr-analytics-attrition-dataset
