"""
Dashboard interactivo – Rotación de personal (IBM HR Analytics)
Tarea 4 – Comunicación de resultados mediante dashboard interactivo
Curso: Programación para el Análisis de Datos (203008069) – UNAD
Estudiante: Luz Karime Suárez Yepez | Grupo 04 | Tutor: Gerardo Avendaño

El dashboard NO es un análisis nuevo: comunica, de forma interactiva y para una
audiencia gerencial no técnica, el EDA realizado en la Tarea 3 con el mismo dataset.
Todas las cifras se calculan en vivo desde el CSV, excepto los resultados de las
pruebas estadísticas, que se transcriben literalmente del notebook de la Tarea 3.
"""

from pathlib import Path

import numpy as np
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import streamlit as st

# ---------------------------------------------------------------------------
# Configuración general
# ---------------------------------------------------------------------------
st.set_page_config(
    page_title="Rotación de personal | IBM HR Analytics",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ---------------------------------------------------------------------------
# Estilo visual (CSS propio; compatible con Streamlit Community Cloud)
# ---------------------------------------------------------------------------
CUSTOM_CSS = """
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');

html, body, [data-testid="stAppViewContainer"], [data-testid="stSidebar"],
p, li, label, h1, h2, h3, h4, h5, h6, input, textarea, button, table {
    font-family: 'Inter', 'Source Sans Pro', Arial, sans-serif !important;
}
span[data-testid="stIconMaterial"] { font-family: 'Material Symbols Rounded' !important; }

/* Contenedor principal */
.block-container { padding-top: 1.6rem; padding-bottom: 3rem; max-width: 1400px; }
header[data-testid="stHeader"] { background: transparent; }

/* Encabezado tipo "hero" */
.hero {
    background: linear-gradient(120deg, #123A6B 0%, #2563A6 60%, #3B82C4 100%);
    border-radius: 18px; padding: 1.7rem 2rem 1.5rem; color: #FFFFFF;
    box-shadow: 0 10px 30px rgba(18, 58, 107, 0.25); margin-bottom: 1.2rem;
    position: relative; overflow: hidden;
}
.hero::after {
    content: ""; position: absolute; right: -60px; top: -60px; width: 260px; height: 260px;
    border-radius: 50%; background: rgba(255,255,255,0.07);
}
.hero .eyebrow { text-transform: uppercase; letter-spacing: .12em; font-size: .75rem;
    font-weight: 600; opacity: .85; margin-bottom: .35rem; }
.hero h1 { color: #FFFFFF !important; font-size: 2.05rem; font-weight: 800; line-height: 1.2;
    margin: 0 0 .5rem 0; padding: 0; }
.hero p { color: rgba(255,255,255,.9); font-size: 1rem; margin: 0; }
.hero .chips { margin-top: .9rem; display: flex; flex-wrap: wrap; gap: .45rem; }
.hero .chip { background: rgba(255,255,255,.14); border: 1px solid rgba(255,255,255,.25);
    border-radius: 999px; padding: .22rem .75rem; font-size: .8rem; color: #FFFFFF; }

/* Tarjetas KPI (st.metric) */
[data-testid="stMetric"] {
    background: #FFFFFF; border: 1px solid #E3E9F1; border-radius: 14px;
    padding: 1rem 1.1rem .9rem; box-shadow: 0 2px 10px rgba(16, 42, 84, 0.06);
    border-top: 4px solid #2563A6; height: 100%;
}
[data-testid="stMetricLabel"] p { font-size: .86rem !important; font-weight: 600 !important;
    color: #5B6577 !important; white-space: normal !important; }
[data-testid="stMetricLabel"] div { overflow: visible !important; white-space: normal !important; }
[data-testid="stMetricDelta"] div { white-space: normal !important; overflow: visible !important;
    text-overflow: clip !important; }
[data-testid="stMetricValue"] { font-size: 1.9rem !important; font-weight: 700 !important; color: #10233F; }
[data-testid="stMetricDelta"] { font-size: .8rem !important; }

/* Pestañas como "píldoras" */
.stTabs [data-baseweb="tab-list"] { gap: .5rem; background: #FFFFFF; padding: .4rem;
    border-radius: 14px; border: 1px solid #E3E9F1; box-shadow: 0 2px 10px rgba(16,42,84,.05); }
.stTabs [data-baseweb="tab"] { height: auto; padding: .55rem 1rem; border-radius: 10px;
    background: transparent; font-weight: 600; color: #475569; }
.stTabs [data-baseweb="tab"] p { font-size: .92rem; font-weight: 600; }
.stTabs [aria-selected="true"] { background: #2563A6 !important; color: #FFFFFF !important; }
.stTabs [aria-selected="true"] p { color: #FFFFFF !important; }
.stTabs [data-baseweb="tab-highlight"], .stTabs [data-baseweb="tab-border"] { display: none; }
.stTabs [data-baseweb="tab-panel"] { padding-top: 1.3rem; }

/* Gráficos dentro de tarjetas */
[data-testid="stPlotlyChart"] {
    background: #FFFFFF; border: 1px solid #E3E9F1; border-radius: 14px;
    padding: .6rem .7rem .3rem; box-shadow: 0 2px 10px rgba(16, 42, 84, 0.06);
}

/* Títulos de sección */
.section-title { margin: .4rem 0 .9rem 0; }
.section-title .kicker { color: #E4572E; font-size: .75rem; font-weight: 700;
    letter-spacing: .12em; text-transform: uppercase; }
.section-title h3 { margin: .1rem 0 0 0; padding: 0; font-size: 1.4rem; font-weight: 700; color: #10233F; }
.section-title p { margin: .25rem 0 0 0; color: #5B6577; font-size: .93rem; }

/* Cajas de interpretación */
.insight { background: #FFFFFF; border: 1px solid #E3E9F1; border-left: 4px solid #2563A6;
    border-radius: 10px; padding: .75rem 1rem; margin: .5rem 0 1.4rem 0; color: #334155;
    font-size: .93rem; line-height: 1.5; }
.insight b.tag { color: #2563A6; font-size: .72rem; letter-spacing: .1em; text-transform: uppercase;
    display: block; margin-bottom: .2rem; }

/* Tablas */
[data-testid="stTable"] table { background: #FFFFFF; border-radius: 12px; overflow: hidden; font-size: .88rem; }
[data-testid="stTable"] th { background: #EEF3F9 !important; color: #10233F !important; font-weight: 600 !important; }
[data-testid="stDataFrame"] { border-radius: 12px; overflow: hidden; }
[data-testid="stExpander"] details { background: #FFFFFF; border-radius: 12px; }

/* Barra lateral */
[data-testid="stSidebar"] .sidebar-brand { background: #FFFFFF; border: 1px solid #DCE3EC;
    border-radius: 12px; padding: .8rem .9rem; margin-bottom: 1rem; }
[data-testid="stSidebar"] .sidebar-brand .t { font-weight: 700; color: #10233F; font-size: 1.05rem; }
[data-testid="stSidebar"] .sidebar-brand .s { color: #5B6577; font-size: .8rem; margin-top: .15rem; }
[data-testid="stSidebar"] label p { font-weight: 600 !important; color: #334155; }
[data-testid="stSidebar"] .stButton button { background: #FFFFFF; border: 1px solid #2563A6;
    color: #2563A6; font-weight: 600; }
[data-testid="stSidebar"] .stButton button:hover { background: #2563A6; color: #FFFFFF; }

/* Pie de página */
.footer { text-align: center; color: #64748B; font-size: .82rem; padding: 1.2rem 0 .2rem;
    border-top: 1px solid #DCE3EC; margin-top: 2rem; }
</style>
"""
st.markdown(CUSTOM_CSS, unsafe_allow_html=True)


def section_title(kicker: str, title: str, subtitle: str = "") -> None:
    sub = f"<p>{subtitle}</p>" if subtitle else ""
    st.markdown(
        f"<div class='section-title'><div class='kicker'>{kicker}</div><h3>{title}</h3>{sub}</div>",
        unsafe_allow_html=True,
    )

CSV_NAME = "WA_Fn-UseC_-HR-Employee-Attrition.csv"

# Paleta (validada para daltonismo: ΔE protan 20,5 entre ambos colores)
COLOR_STAY = "#2563A6"    # azul corporativo -> permanencia
COLOR_LEAVE = "#E4572E"   # coral -> rotación
COLOR_NEUTRAL = "#8A94A6"  # gris -> referencias
COLOR_MAP = {"Se quedó": COLOR_STAY, "Se fue": COLOR_LEAVE}
ORDER_ATTR = ["Se quedó", "Se fue"]

# Resultados de pruebas estadísticas tomados LITERALMENTE del notebook de la Tarea 3
# (celdas 1.5 "Prueba estadística básica" y respuesta a la crítica 2 del ejercicio 4B).
T3_TTEST = {
    "variable": "MonthlyIncome (ingreso mensual)",
    "media_no": 6832.74,
    "media_yes": 4787.09,
    "t": 7.4826,
    "p_texto": "< 0,000001",
}
T3_CHI2 = [
    {"variable": "OverTime (horas extras)", "chi2": 87.56, "gl": 1, "p_texto": "< 0,000001"},
    {"variable": "Department (departamento)", "chi2": 10.80, "gl": 2, "p_texto": "0,004526"},
]

DEPT_ES = {
    "Research & Development": "Investigación y Desarrollo",
    "Sales": "Ventas",
    "Human Resources": "Recursos Humanos",
}
ROLE_ES = {
    "Sales Executive": "Ejecutivo de ventas",
    "Research Scientist": "Científico investigador",
    "Laboratory Technician": "Técnico de laboratorio",
    "Manufacturing Director": "Director de manufactura",
    "Healthcare Representative": "Representante de salud",
    "Manager": "Gerente",
    "Sales Representative": "Representante de ventas",
    "Research Director": "Director de investigación",
    "Human Resources": "Recursos humanos",
}
MARITAL_ES = {"Single": "Soltero(a)", "Married": "Casado(a)", "Divorced": "Divorciado(a)"}
LEVEL4_ES = {1: "1 · Baja", 2: "2 · Media", 3: "3 · Alta", 4: "4 · Muy alta"}
WLB_ES = {1: "1 · Mala", 2: "2 · Aceptable", 3: "3 · Buena", 4: "4 · Excelente"}
OT_ES = {"Yes": "Sí", "No": "No"}

AGE_ORDER = ["Menos de 30", "30 a 44", "45 o más"]          # mismos cortes de la Tarea 3
TENURE_ORDER = ["0–2 años", "3–5 años", "6–10 años", "Más de 10 años"]


# ---------------------------------------------------------------------------
# Utilidades
# ---------------------------------------------------------------------------
def fmt_num(x: float, dec: int = 0) -> str:
    """Formato numérico en estilo colombiano: 1.234,5"""
    if x is None or (isinstance(x, float) and np.isnan(x)):
        return "–"
    s = f"{x:,.{dec}f}"
    return s.replace(",", "X").replace(".", ",").replace("X", ".")


def fmt_signed(x: float, dec: int = 1) -> str:
    """Número con signo explícito (+/-), necesario para la flecha de st.metric."""
    return ("+" if x >= 0 else "-") + fmt_num(abs(x), dec)


def fmt_pct(x: float, dec: int = 1) -> str:
    return f"{fmt_num(x, dec)} %"


def style_fig(fig: go.Figure, height: int = 420) -> go.Figure:
    fig.update_layout(
        template="plotly_white",
        height=height,
        margin=dict(l=10, r=10, t=70, b=10),
        font=dict(family="Inter, Source Sans Pro, Arial, sans-serif", size=13, color="#334155"),
        title=dict(font=dict(size=16, color="#10233F"), x=0.01, xanchor="left", y=0.97),
        paper_bgcolor="#FFFFFF",
        plot_bgcolor="#FFFFFF",
        legend=dict(orientation="h", yanchor="top", y=0.995, xanchor="left", x=0.01, title=None,
                    bgcolor="rgba(255,255,255,0.85)", font=dict(size=12)),
        hoverlabel=dict(bgcolor="white", font_size=13, bordercolor="#DCE3EC",
                        font_family="Inter, Arial, sans-serif"),
        barcornerradius=4,
        bargap=0.25,
    )
    fig.update_xaxes(showgrid=False, linecolor="#CBD5E1", tickfont=dict(color="#475569"),
                     title_font=dict(color="#5B6577", size=12))
    fig.update_yaxes(gridcolor="#EEF2F7", zeroline=False, tickfont=dict(color="#475569"),
                     title_font=dict(color="#5B6577", size=12))
    return fig


def pad_axis(fig: go.Figure, values, axis: str = "y", factor: float = 1.2) -> go.Figure:
    """Deja espacio para las etiquetas de valor fuera de las barras."""
    vmax = float(np.nanmax(values)) if len(values) else 1.0
    rng = [0, max(vmax * factor, 1.0)]
    (fig.update_yaxes if axis == "y" else fig.update_xaxes)(range=rng)
    return fig


def delta_color_for(x: float, color: str = "inverse") -> str:
    """Sin color cuando la diferencia es prácticamente cero."""
    return "off" if abs(x) < 0.05 else color


def show_chart(fig: go.Figure) -> None:
    st.plotly_chart(fig, width="stretch", config={"displaylogo": False})


def attrition_rate(data: pd.DataFrame, by: str) -> pd.DataFrame:
    """Tasa de rotación (%) y tamaño de grupo por categoría."""
    out = (
        data.groupby(by, observed=True)["Salida"]
        .agg(Tasa="mean", Salidas="sum", Empleados="count")
        .reset_index()
    )
    out["Tasa"] = out["Tasa"] * 100
    return out


def interpretation(text: str) -> None:
    st.markdown(f"<div class='insight'><b class='tag'>Lectura ejecutiva</b>{text}</div>",
                unsafe_allow_html=True)


def no_data_notice() -> None:
    st.info("No hay registros con los filtros actuales. Ajuste los filtros del panel lateral "
            "o pulse **Restablecer filtros** para ver este contenido.")


# ---------------------------------------------------------------------------
# Carga de datos (ruta relativa + caché)
# ---------------------------------------------------------------------------
@st.cache_data(show_spinner="Cargando datos…")
def load_data(csv_name: str = CSV_NAME) -> pd.DataFrame:
    path = Path(__file__).parent / csv_name
    if not path.exists():
        path = Path(csv_name)  # ruta relativa al directorio de ejecución
    data = pd.read_csv(path)

    data["Salida"] = (data["Attrition"] == "Yes").astype(int)
    data["Estado"] = data["Attrition"].map({"No": "Se quedó", "Yes": "Se fue"})
    data["Departamento"] = data["Department"].map(DEPT_ES)
    data["Cargo"] = data["JobRole"].map(ROLE_ES)
    data["Horas extras"] = data["OverTime"].map(OT_ES)
    data["Estado civil"] = data["MaritalStatus"].map(MARITAL_ES)
    data["Satisfacción laboral"] = data["JobSatisfaction"].map(LEVEL4_ES)
    data["Equilibrio vida-trabajo"] = data["WorkLifeBalance"].map(WLB_ES)
    data["Grupo de edad"] = pd.cut(
        data["Age"], bins=[-np.inf, 29, 44, np.inf], labels=AGE_ORDER
    )
    data["Antigüedad"] = pd.cut(
        data["YearsAtCompany"], bins=[-1, 2, 5, 10, np.inf], labels=TENURE_ORDER
    )
    return data


try:
    df = load_data()
except FileNotFoundError:
    st.error(f"No se encontró el archivo **{CSV_NAME}**. Debe estar en la misma carpeta que app.py.")
    st.stop()

# Referencias globales (toda la organización, sin filtros)
G_N = len(df)
G_RATE = df["Salida"].mean() * 100
G_MEDIAN_INC = df["MonthlyIncome"].median()
G_OT = (df["OverTime"] == "Yes").mean() * 100
AGE_MIN, AGE_MAX = int(df["Age"].min()), int(df["Age"].max())
INC_MIN, INC_MAX = int(df["MonthlyIncome"].min()), int(df["MonthlyIncome"].max())
DEPTS = sorted(df["Department"].unique())
ROLES = sorted(df["JobRole"].unique())
OT_OPTS = ["Yes", "No"]

# ---------------------------------------------------------------------------
# Sidebar – filtros
# ---------------------------------------------------------------------------
DEFAULTS = {
    "f_dept": DEPTS,
    "f_role": ROLES,
    "f_ot": OT_OPTS,
    "f_age": (AGE_MIN, AGE_MAX),
    "f_inc": (INC_MIN, INC_MAX),
}
for k, v in DEFAULTS.items():
    st.session_state.setdefault(k, v)


def reset_filters() -> None:
    for key, value in DEFAULTS.items():
        st.session_state[key] = value


with st.sidebar:
    st.markdown(
        "<div class='sidebar-brand'><div class='t'>🔎 Filtros</div>"
        "<div class='s'>Todos los indicadores y gráficos se actualizan con estos filtros.</div></div>",
        unsafe_allow_html=True,
    )

    sel_dept = st.multiselect(
        "Departamento", DEPTS, key="f_dept", format_func=lambda x: DEPT_ES.get(x, x)
    )
    sel_role = st.multiselect(
        "Cargo", ROLES, key="f_role", format_func=lambda x: ROLE_ES.get(x, x)
    )
    sel_ot = st.multiselect(
        "¿Hace horas extras?", OT_OPTS, key="f_ot", format_func=lambda x: OT_ES[x]
    )
    sel_age = st.slider("Edad (años)", AGE_MIN, AGE_MAX, key="f_age")
    sel_inc = st.slider(
        "Ingreso mensual (USD)", INC_MIN, INC_MAX, key="f_inc", step=100
    )

    st.button("↺ Restablecer filtros", on_click=reset_filters, width="stretch")
    st.divider()
    st.caption(
        "**Fuente:** IBM HR Analytics Employee Attrition & Performance (Kaggle). "
        "Datos ficticios creados por IBM con fines educativos."
    )

fdf = df[
    df["Department"].isin(sel_dept)
    & df["JobRole"].isin(sel_role)
    & df["OverTime"].isin(sel_ot)
    & df["Age"].between(*sel_age)
    & df["MonthlyIncome"].between(*sel_inc)
].copy()
EMPTY = fdf.empty
N = len(fdf)

# ---------------------------------------------------------------------------
# Encabezado y KPIs
# ---------------------------------------------------------------------------
n_dept_txt = "Todos" if len(sel_dept) == len(DEPTS) else (f"{len(sel_dept)} de {len(DEPTS)}" if sel_dept else "Ninguno")
n_role_txt = "Todos" if len(sel_role) == len(ROLES) else (f"{len(sel_role)} de {len(ROLES)}" if sel_role else "Ninguno")
ot_txt = "Todos" if len(sel_ot) == 2 else (", ".join(OT_ES[o] for o in sel_ot) if sel_ot else "Ninguno")
st.markdown(
    f"""
<div class="hero">
  <div class="eyebrow">IBM HR Analytics · Gestión del Talento Humano</div>
  <h1>¿Por qué se van nuestros empleados?</h1>
  <p>Tablero de rotación de personal para la Dirección de Gestión del Talento Humano y líderes de área ·
  continuación de la Tarea 3 · Luz Karime Suárez Yepez · Grupo 04 · UNAD</p>
  <div class="chips">
    <span class="chip">Departamentos: {n_dept_txt}</span>
    <span class="chip">Cargos: {n_role_txt}</span>
    <span class="chip">Horas extras: {ot_txt}</span>
    <span class="chip">Edad: {sel_age[0]}–{sel_age[1]} años</span>
    <span class="chip">Ingreso: USD {fmt_num(sel_inc[0])}–{fmt_num(sel_inc[1])}</span>
  </div>
</div>
""",
    unsafe_allow_html=True,
)

if EMPTY:
    st.warning(
        "⚠️ La combinación de filtros seleccionada no deja ningún empleado. "
        "Revise que cada filtro tenga al menos una opción marcada (por ejemplo, el cargo "
        "debe pertenecer a un departamento seleccionado) o pulse **Restablecer filtros**."
    )

k1, k2, k3, k4 = st.columns(4)
if EMPTY:
    k1.metric("Empleados filtrados", "0", f"de {fmt_num(G_N)} en total", delta_color="off")
    k2.metric("Tasa de rotación", "–", help="Sin datos para los filtros actuales")
    k3.metric("Ingreso mensual mediano", "–")
    k4.metric("Empleados con horas extras", "–")
else:
    f_rate = fdf["Salida"].mean() * 100
    f_med = fdf["MonthlyIncome"].median()
    f_ot = (fdf["OverTime"] == "Yes").mean() * 100
    k1.metric(
        "Empleados filtrados", fmt_num(N),
        f"{fmt_pct(N / G_N * 100)} del total ({fmt_num(G_N)})", delta_color="off",
    )
    k2.metric(
        "Tasa de rotación", fmt_pct(f_rate),
        f"{fmt_signed(f_rate - G_RATE)} pp vs. global ({fmt_pct(G_RATE, 2)})",
        delta_color=delta_color_for(f_rate - G_RATE),
        help="Porcentaje de empleados del grupo filtrado que dejaron la empresa (Attrition = Yes).",
    )
    k3.metric(
        "Ingreso mensual mediano", f"USD {fmt_num(f_med)}",
        f"{fmt_signed((f_med / G_MEDIAN_INC - 1) * 100)} % vs. global (USD {fmt_num(G_MEDIAN_INC)})",
        delta_color=delta_color_for((f_med / G_MEDIAN_INC - 1) * 100, "normal"),
        help="La mediana es el ingreso del empleado 'del medio'; no se distorsiona por los salarios muy altos.",
    )
    k4.metric(
        "Empleados con horas extras", fmt_pct(f_ot),
        f"{fmt_signed(f_ot - G_OT)} pp vs. global ({fmt_pct(G_OT)})",
        delta_color=delta_color_for(f_ot - G_OT),
    )
    if N < 30:
        st.caption(f"ℹ️ El grupo filtrado tiene solo {N} empleados: los porcentajes pueden variar mucho con pocos casos.")

st.markdown("<div style='height:1.1rem'></div>", unsafe_allow_html=True)

# ---------------------------------------------------------------------------
# Pestañas narrativas
# ---------------------------------------------------------------------------
tab1, tab2, tab3, tab4 = st.tabs([
    "1 · Resumen ejecutivo y contexto",
    "2 · Exploración y factores de riesgo",
    "3 · Validación estadística (Tarea 3)",
    "4 · Hallazgos y plan de acción",
])

# Cifras globales que alimentan la narrativa (calculadas, no escritas a mano)
ot_rates = attrition_rate(df, "OverTime").set_index("OverTime")["Tasa"]
dept_rates = attrition_rate(df, "Department").set_index("Department")["Tasa"]
role_rates = attrition_rate(df, "JobRole").set_index("JobRole")
ten_rates = attrition_rate(df, "Antigüedad").set_index("Antigüedad")
G_LEFT = int(df["Salida"].sum())
G_INC_YES = df.loc[df["Salida"] == 1, "MonthlyIncome"].median()
G_INC_NO = df.loc[df["Salida"] == 0, "MonthlyIncome"].median()

# ===================== TAB 1 – Resumen ejecutivo ==========================
with tab1:
    c1, c2 = st.columns([1.15, 1])
    with c1:
        section_title("Contexto", "La problemática")
        st.markdown(
            f"""
Cada vez que un empleado renuncia, la empresa asume costos de selección, contratación,
inducción y formación, y pierde conocimiento y continuidad en sus procesos.
En esta organización **{G_LEFT} de {fmt_num(G_N)} empleados dejaron la empresa
({fmt_pct(G_RATE, 2)})**: aproximadamente **1 de cada 6**.

**¿Para quién es este tablero?** Para la Dirección de Gestión del Talento Humano y los
líderes de área que necesitan saber **dónde se concentra la rotación** y **qué acciones
priorizar** para retener a las personas.

**¿Qué analicé?** Registros de {fmt_num(G_N)} empleados con 35 características cada uno:
datos personales (edad, estado civil), del cargo (departamento, rol, nivel, salario,
horas extras), de trayectoria (años en la empresa, años desde el último ascenso) y de
percepción (satisfacción con el trabajo y equilibrio entre vida personal y laboral).
La base no tiene datos faltantes ni registros repetidos.
            """
        )
        st.success(
            f"**Hallazgo principal:** quienes hacen horas extras se van casi **tres veces más** "
            f"({fmt_pct(ot_rates['Yes'])}) que quienes no las hacen ({fmt_pct(ot_rates['No'])}). "
            f"La rotación también se concentra en los primeros dos años en la empresa "
            f"({fmt_pct(ten_rates.loc['0–2 años', 'Tasa'])}) y en el cargo de Representante de ventas "
            f"({fmt_pct(role_rates.loc['Sales Representative', 'Tasa'])})."
        )
    with c2:
        if EMPTY:
            no_data_notice()
        else:
            dist = fdf["Estado"].value_counts().reindex(ORDER_ATTR, fill_value=0).reset_index()
            dist.columns = ["Estado", "Empleados"]
            dist["Porcentaje"] = dist["Empleados"] / dist["Empleados"].sum() * 100
            rate_now = dist.loc[dist["Estado"] == "Se fue", "Porcentaje"].iloc[0]
            fig = px.bar(
                dist, x="Estado", y="Empleados", color="Estado", color_discrete_map=COLOR_MAP,
                text=dist.apply(lambda r: f"{fmt_num(r.Empleados)}<br>({fmt_pct(r.Porcentaje)})", axis=1),
                title=f"{fmt_pct(rate_now)} del grupo seleccionado dejó la empresa",
                custom_data=["Porcentaje"],
            )
            fig.update_traces(
                textposition="outside", cliponaxis=False,
                hovertemplate="<b>%{x}</b><br>Empleados: %{y}<br>%{customdata[0]:.1f} %<extra></extra>",
            )
            fig.update_layout(showlegend=False, xaxis_title=None, yaxis_title="Número de empleados")
            pad_axis(fig, dist["Empleados"], "y", 1.25)
            show_chart(style_fig(fig, 400))
            interpretation(
                "Por cada empleado que se va, unos cinco permanecen. Como la mayoría se queda, "
                "cualquier análisis debe enfocarse en encontrar al grupo minoritario que se va, "
                "no en acertar con quienes se quedan."
            )

    section_title("Guía rápida", "Cómo leer este tablero")
    st.markdown(
        "1. **Panel izquierdo:** filtre por departamento, cargo, horas extras, edad e ingreso.  \n"
        "2. **Indicadores superiores:** comparan el grupo filtrado con el promedio de toda la empresa "
        "(rojo = peor que el promedio, verde = mejor).  \n"
        "3. **Pestañas:** siguen la historia: contexto → factores de riesgo → validación → acciones."
    )

# ===================== TAB 2 – EDA ========================================
with tab2:
    section_title("Exploración de datos", "Métricas clave del grupo filtrado", "Elija una variable para ver su conteo, media, desviación estándar y mediana.")
    if EMPTY:
        no_data_notice()
    else:
        NUM_VARS = {
            "Ingreso mensual (USD)": "MonthlyIncome",
            "Edad (años)": "Age",
            "Años en la empresa": "YearsAtCompany",
            "Años desde el último ascenso": "YearsSinceLastPromotion",
            "Distancia de casa al trabajo (km)": "DistanceFromHome",
        }
        var_label = st.selectbox("Variable para las métricas clave", list(NUM_VARS), index=0)
        var = NUM_VARS[var_label]
        serie = fdf[var]
        m1, m2, m3, m4 = st.columns(4)
        m1.metric("Registros", fmt_num(serie.count()))
        m2.metric("Media", fmt_num(serie.mean(), 1),
                  f"{fmt_signed(serie.mean() - df[var].mean())} vs. global", delta_color="off")
        m3.metric("Desviación estándar", fmt_num(serie.std(), 1) if serie.count() > 1 else "–")
        m4.metric("Mediana", fmt_num(serie.median(), 1))
        st.caption(f"Rango observado: {fmt_num(serie.min())} a {fmt_num(serie.max())}. La desviación estándar indica cuánto se alejan, en promedio, los valores de la media: "
                   "cuanto mayor es, más diferentes son los empleados entre sí.")

        with st.expander("📋 Tabla de empleados filtrados", expanded=False):
            cols_tabla = {
                "EmployeeNumber": "N.º empleado", "Estado": "Estado", "Age": "Edad",
                "Departamento": "Departamento", "Cargo": "Cargo", "JobLevel": "Nivel del cargo",
                "MonthlyIncome": "Ingreso mensual (USD)", "Horas extras": "Horas extras",
                "YearsAtCompany": "Años en la empresa", "Estado civil": "Estado civil",
                "Satisfacción laboral": "Satisfacción laboral",
                "Equilibrio vida-trabajo": "Equilibrio vida-trabajo",
            }
            tabla = fdf[list(cols_tabla)].rename(columns=cols_tabla)
            solo_salidas = st.checkbox("Mostrar solo empleados que se fueron")
            if solo_salidas:
                tabla = tabla[tabla["Estado"] == "Se fue"]
            st.dataframe(tabla, width="stretch", hide_index=True, height=320)
            st.download_button(
                "⬇️ Descargar tabla (CSV)", tabla.to_csv(index=False).encode("utf-8"),
                file_name="empleados_filtrados.csv", mime="text/csv",
            )

        st.divider()
        section_title("Factores de riesgo", "¿Dónde se concentra la rotación?", "Barras coral = por encima del promedio de la empresa; azul = por debajo.")

        # --- Gráfico A: horas extras -------------------------------------
        a1, a2 = st.columns(2)
        with a1:
            ot = attrition_rate(fdf, "Horas extras")
            ot["Horas extras"] = pd.Categorical(ot["Horas extras"], ["No", "Sí"], ordered=True)
            ot = ot.sort_values("Horas extras")
            if len(ot) == 2:
                ratio = ot.loc[ot["Horas extras"] == "Sí", "Tasa"].iloc[0] / max(
                    ot.loc[ot["Horas extras"] == "No", "Tasa"].iloc[0], 1e-9)
                if 1.05 <= ratio < 100:
                    title_a = f"Quienes hacen horas extras se van {fmt_num(ratio, 1)} veces más"
                elif ratio <= 0.95:
                    title_a = "En este grupo, quienes hacen horas extras rotan menos"
                else:
                    title_a = "Rotación según horas extras"
            else:
                title_a = "Rotación según horas extras (solo un grupo seleccionado)"
            fig = px.bar(
                ot, x="Horas extras", y="Tasa", color="Horas extras",
                color_discrete_map={"No": COLOR_STAY, "Sí": COLOR_LEAVE},
                text=ot["Tasa"].map(fmt_pct), custom_data=["Salidas", "Empleados"],
                title=title_a,
            )
            fig.add_hline(y=G_RATE, line_dash="dot", line_color=COLOR_NEUTRAL,
                          annotation_text=f"Promedio global {fmt_pct(G_RATE)}",
                          annotation_position="top left")
            fig.update_traces(textposition="outside", cliponaxis=False,
                              hovertemplate="<b>Horas extras: %{x}</b><br>Rotación: %{y:.1f} %"
                                            "<br>%{customdata[0]} de %{customdata[1]} empleados<extra></extra>")
            fig.update_layout(showlegend=False, xaxis_title="¿Hace horas extras?",
                              yaxis_title="Empleados que se fueron (%)")
            pad_axis(fig, list(ot["Tasa"]) + [G_RATE], "y")
            show_chart(style_fig(fig))
            interpretation(
                f"En toda la empresa, la rotación con horas extras es {fmt_pct(ot_rates['Yes'])} "
                f"frente a {fmt_pct(ot_rates['No'])} sin ellas. Es el contraste más fuerte del análisis: "
                "la sobrecarga de trabajo es la primera señal de alerta a vigilar. "
                "Ojo: muestra que ambas cosas ocurren juntas, no que una cause la otra."
            )

        # --- Gráfico B: rotación por cargo --------------------------------
        with a2:
            rr = attrition_rate(fdf, "Cargo").sort_values("Tasa")
            top = rr.iloc[-1]
            fig = px.bar(
                rr, x="Tasa", y="Cargo", orientation="h",
                text=rr["Tasa"].map(fmt_pct), custom_data=["Salidas", "Empleados"],
                title=f"{top['Cargo']}: el cargo con más salidas ({fmt_pct(top['Tasa'])})",
            )
            fig.update_traces(
                marker_color=[COLOR_LEAVE if t > G_RATE else COLOR_STAY for t in rr["Tasa"]],
                textposition="outside", cliponaxis=False,
                hovertemplate="<b>%{y}</b><br>Rotación: %{x:.1f} %<br>%{customdata[0]} de "
                              "%{customdata[1]} empleados<extra></extra>",
            )
            fig.add_vline(x=G_RATE, line_dash="dot", line_color=COLOR_NEUTRAL)
            fig.update_layout(xaxis_title="Empleados que se fueron (%)", yaxis_title=None)
            pad_axis(fig, list(rr["Tasa"]) + [G_RATE], "x", 1.25)
            show_chart(style_fig(fig, 420))
            interpretation(
                f"Coral = por encima del promedio global ({fmt_pct(G_RATE)}, línea punteada). "
                f"En toda la empresa, 4 de cada 10 Representantes de ventas se fueron "
                f"({fmt_pct(role_rates.loc['Sales Representative', 'Tasa'])}), seguidos por Técnicos de "
                f"laboratorio ({fmt_pct(role_rates.loc['Laboratory Technician', 'Tasa'])}); los cargos "
                "directivos casi no rotan. La retención debe enfocarse en cargos de entrada."
            )

        # --- Gráfico C: departamento x horas extras (Tarea 3, gráfico 7b) --
        b1, b2 = st.columns(2)
        with b1:
            dep = (fdf.groupby(["Departamento", "Horas extras"], observed=True)["Salida"]
                   .agg(Tasa="mean", Salidas="sum", Empleados="count").reset_index())
            dep["Tasa"] *= 100
            piv = dep.pivot(index="Departamento", columns="Horas extras", values="Tasa")
            ot_always_higher = {"Sí", "No"}.issubset(piv.columns) and bool(
                (piv["Sí"] > piv["No"]).dropna().all()) and piv[["Sí", "No"]].notna().all(axis=1).any()
            title_c = ("En todos los departamentos, las horas extras elevan la rotación"
                       if ot_always_higher else "Rotación por departamento y horas extras")
            fig = px.bar(
                dep, x="Departamento", y="Tasa", color="Horas extras", barmode="group",
                color_discrete_map={"No": COLOR_STAY, "Sí": COLOR_LEAVE},
                category_orders={"Horas extras": ["No", "Sí"]},
                text=dep["Tasa"].map(lambda v: fmt_pct(v)), custom_data=["Salidas", "Empleados"],
                title=title_c,
            )
            fig.update_traces(textposition="outside", cliponaxis=False,
                              hovertemplate="<b>%{x}</b><br>Rotación: %{y:.1f} %<br>"
                                            "%{customdata[0]} de %{customdata[1]} empleados<extra></extra>")
            fig.update_layout(xaxis_title=None, yaxis_title="Empleados que se fueron (%)",
                              legend_title_text="Horas extras")
            pad_axis(fig, dep["Tasa"], "y")
            show_chart(style_fig(fig))
            interpretation(
                f"Ventas ({fmt_pct(dept_rates['Sales'])}) y Recursos Humanos ({fmt_pct(dept_rates['Human Resources'])}) "
                f"rotan más que Investigación y Desarrollo ({fmt_pct(dept_rates['Research & Development'])}). "
                "Dentro de cada área, el grupo con horas extras siempre sale más. Recursos Humanos tiene "
                "solo 63 personas, así que su cifra cambia mucho con pocos casos."
            )

        # --- Gráfico D: distribuciones (Tarea 3, gráfico 2 boxplot) --------
        with b2:
            DIST_VARS = {"Ingreso mensual (USD)": "MonthlyIncome", "Edad (años)": "Age",
                         "Años en la empresa": "YearsAtCompany"}
            dlabel = st.radio("Comparar distribución de:", list(DIST_VARS), horizontal=True)
            dvar = DIST_VARS[dlabel]
            med = fdf.groupby("Estado")[dvar].median()
            if {"Se quedó", "Se fue"}.issubset(med.index):
                title_d = (f"Quienes se fueron: mediana {fmt_num(med['Se fue'])} vs. "
                           f"{fmt_num(med['Se quedó'])} de quienes se quedaron")
            else:
                title_d = f"Distribución de {dlabel.lower()}"
            fig = px.box(
                fdf, x="Estado", y=dvar, color="Estado", color_discrete_map=COLOR_MAP,
                category_orders={"Estado": ORDER_ATTR}, points="outliers", title=title_d,
            )
            fig.update_layout(showlegend=False, xaxis_title=None, yaxis_title=dlabel)
            show_chart(style_fig(fig, 380))
            interpretation(
                f"En toda la empresa, quienes se fueron ganaban menos (mediana USD {fmt_num(G_INC_YES)} vs. "
                f"USD {fmt_num(G_INC_NO)}), eran más jóvenes y llevaban menos años en la compañía. "
                "La caja muestra dónde está la mitad central de los empleados; los puntos aislados son "
                "salarios muy altos de cargos directivos, no errores."
            )

        # --- Gráfico E: satisfacción / estado civil -----------------------
        e1, e2 = st.columns(2)
        with e1:
            SAT_VARS = {"Estado civil": "Estado civil", "Satisfacción laboral": "Satisfacción laboral",
                        "Equilibrio vida-trabajo": "Equilibrio vida-trabajo"}
            slabel = st.radio("Factor personal / de bienestar:", list(SAT_VARS), horizontal=True)
            sr = attrition_rate(fdf, SAT_VARS[slabel]).sort_values(SAT_VARS[slabel])
            worst = sr.loc[sr["Tasa"].idxmax()]
            fig = px.bar(
                sr, x=SAT_VARS[slabel], y="Tasa", text=sr["Tasa"].map(fmt_pct),
                custom_data=["Salidas", "Empleados"],
                title=f"Mayor rotación en «{worst[SAT_VARS[slabel]]}» ({fmt_pct(worst['Tasa'])})",
            )
            fig.update_traces(
                marker_color=[COLOR_LEAVE if t > G_RATE else COLOR_STAY for t in sr["Tasa"]],
                textposition="outside", cliponaxis=False,
                hovertemplate="<b>%{x}</b><br>Rotación: %{y:.1f} %<br>%{customdata[0]} de "
                              "%{customdata[1]} empleados<extra></extra>",
            )
            fig.add_hline(y=G_RATE, line_dash="dot", line_color=COLOR_NEUTRAL)
            fig.update_layout(xaxis_title=None, yaxis_title="Empleados que se fueron (%)")
            pad_axis(fig, list(sr["Tasa"]) + [G_RATE], "y")
            show_chart(style_fig(fig, 400))
            interpretation(
                "En toda la empresa, los solteros rotan más que casados y divorciados, y quienes califican "
                "su satisfacción laboral o su equilibrio vida-trabajo como «bajo/malo» son los que más se "
                "van. Son señales que una encuesta de clima puede detectar a tiempo."
            )

        # --- Gráfico F: violín edad x ingreso (Tarea 3, gráfico 5) ---------
        with e2:
            vmed = fdf.groupby(["Grupo de edad", "Estado"], observed=True)["MonthlyIncome"].median().unstack()
            lower_everywhere = {"Se fue", "Se quedó"}.issubset(vmed.columns) and bool(
                (vmed["Se fue"] < vmed["Se quedó"]).dropna().all()) and vmed.notna().all(axis=1).any()
            title_f = ("En cada grupo de edad, quienes se van ganan menos" if lower_everywhere
                       else "Ingreso mensual por grupo de edad y permanencia")
            fig = px.violin(
                fdf, x="Grupo de edad", y="MonthlyIncome", color="Estado",
                color_discrete_map=COLOR_MAP, box=True, points=False,
                category_orders={"Grupo de edad": AGE_ORDER, "Estado": ORDER_ATTR},
                title=title_f,
            )
            fig.update_traces(spanmode="hard")
            fig.update_layout(violinmode="group", xaxis_title="Grupo de edad",
                              yaxis_title="Ingreso mensual (USD)", legend_title_text=None)
            show_chart(style_fig(fig, 460))
            interpretation(
                "El ingreso crece con la edad, pero dentro de cada grupo de edad la figura coral "
                "(quienes se fueron) se ubica más abajo. La diferencia salarial no se explica solo "
                "por ser más joven; el grupo de 45 años o más que se fue tiene pocos casos."
            )

# ===================== TAB 3 – Validación estadística ======================
with tab3:
    section_title("Validación estadística", "¿Las diferencias son reales o pueden ser casualidad?")
    st.info(
        "Esta sección presenta la validación estadística realizada en la Tarea 3 (prueba t de Welch y "
        "pruebas chi-cuadrado) para confirmar que las diferencias observadas no se deben al azar."
    )

    st.markdown("**Resultados de la Tarea 3** (toda la empresa, 1.470 empleados)")
    tests = pd.DataFrame([
        {"Pregunta": "¿Ganan distinto quienes se van y quienes se quedan?",
         "Prueba": "t de Welch", "Variable": T3_TTEST["variable"],
         "Estadístico": f"t = {fmt_num(T3_TTEST['t'], 4)}", "Valor p": T3_TTEST["p_texto"],
         "Conclusión": "Evidencia de diferencia"},
        {"Pregunta": "¿Las horas extras se relacionan con irse?",
         "Prueba": "Chi-cuadrado", "Variable": T3_CHI2[0]["variable"],
         "Estadístico": f"χ² = {fmt_num(T3_CHI2[0]['chi2'], 2)} (gl = {T3_CHI2[0]['gl']})",
         "Valor p": T3_CHI2[0]["p_texto"], "Conclusión": "Evidencia de asociación"},
        {"Pregunta": "¿El departamento se relaciona con irse?",
         "Prueba": "Chi-cuadrado", "Variable": T3_CHI2[1]["variable"],
         "Estadístico": f"χ² = {fmt_num(T3_CHI2[1]['chi2'], 2)} (gl = {T3_CHI2[1]['gl']})",
         "Valor p": T3_CHI2[1]["p_texto"], "Conclusión": "Evidencia de asociación"},
    ])
    st.table(tests.set_index("Pregunta"))
    v1, v2 = st.columns([1, 1])
    with v1:
        st.markdown(
            f"""
**En palabras sencillas**

- **Salario:** quienes se fueron ganaban en promedio **USD {fmt_num(T3_TTEST['media_yes'], 2)}** al mes y
  quienes se quedaron **USD {fmt_num(T3_TTEST['media_no'], 2)}**: unos USD
  {fmt_num(T3_TTEST['media_no'] - T3_TTEST['media_yes'])} menos (cerca de 30 %). Si no hubiera diferencia entre los grupos, un resultado al menos tan extremo sería muy poco probable bajo los supuestos de la prueba.
- **Horas extras:** los datos aportan evidencia de una asociación entre hacer horas extras y dejar la empresa.
- **Departamento:** también se observa evidencia de asociación.

**Lo que estas pruebas NO dicen:** no demuestran que el salario o las horas extras *causen* la renuncia.
El salario va de la mano con el nivel del cargo, la edad y la experiencia, que también influyen.
Además, los datos son ficticios (creados por IBM), por lo que los resultados ilustran patrones y no
describen a una empresa real.
            """
        )
    with v2:
        means = pd.DataFrame({
            "Estado": ORDER_ATTR,
            "Ingreso promedio": [T3_TTEST["media_no"], T3_TTEST["media_yes"]],
        })
        fig = px.bar(
            means, x="Estado", y="Ingreso promedio", color="Estado", color_discrete_map=COLOR_MAP,
            text=means["Ingreso promedio"].map(lambda v: f"USD {fmt_num(v, 2)}"),
            title="Quienes se fueron ganaban cerca de 30 % menos (resultado Tarea 3)",
        )
        fig.update_traces(textposition="outside", cliponaxis=False,
                          hovertemplate="<b>%{x}</b><br>USD %{y:,.2f}<extra></extra>")
        fig.update_layout(showlegend=False, xaxis_title=None, yaxis_title="Ingreso mensual promedio (USD)")
        pad_axis(fig, means["Ingreso promedio"], "y")
        show_chart(style_fig(fig, 380))
        st.caption("Valores fijos de la Tarea 3 (prueba sobre los 1.470 empleados); no cambian con los filtros.")

    st.divider()
    section_title("Impulsores de riesgo", "Perfiles con mayor rotación en el grupo filtrado")
    st.caption("Tasa de rotación de cada perfil comparada con el promedio global. Se actualiza con los filtros. "
               "Es una comparación descriptiva basada en el análisis de la Tarea 3.")
    if EMPTY:
        no_data_notice()
    else:
        q1 = df["MonthlyIncome"].quantile(0.25)
        segments = {
            "Representante de ventas": fdf["JobRole"] == "Sales Representative",
            "Hace horas extras": fdf["OverTime"] == "Yes",
            "Equilibrio vida-trabajo «malo»": fdf["WorkLifeBalance"] == 1,
            "0–2 años en la empresa": fdf["YearsAtCompany"] <= 2,
            f"Ingreso ≤ USD {fmt_num(q1)} (25 % más bajo)": fdf["MonthlyIncome"] <= q1,
            "Menor de 30 años": fdf["Age"] < 30,
            "Soltero(a)": fdf["MaritalStatus"] == "Single",
            "Satisfacción laboral «baja»": fdf["JobSatisfaction"] == 1,
        }
        rows = []
        for name, mask in segments.items():
            n_seg = int(mask.sum())
            if n_seg > 0:
                rows.append({"Perfil": name, "Empleados": n_seg,
                             "Salidas": int(fdf.loc[mask, "Salida"].sum()),
                             "Tasa": fdf.loc[mask, "Salida"].mean() * 100})
        if not rows:
            st.info("Ninguno de los perfiles de riesgo está presente en el grupo filtrado.")
        else:
            seg = pd.DataFrame(rows).sort_values("Tasa")
            seg["Veces el promedio"] = seg["Tasa"] / G_RATE
            fig = px.bar(
                seg, x="Tasa", y="Perfil", orientation="h",
                text=seg.apply(lambda r: f"{fmt_pct(r.Tasa)} · {fmt_num(r['Veces el promedio'], 1)}×", axis=1),
                custom_data=["Salidas", "Empleados"],
                title="Perfiles que más se van, comparados con el promedio de la empresa",
            )
            fig.update_traces(
                marker_color=[COLOR_LEAVE if t > G_RATE else COLOR_STAY for t in seg["Tasa"]],
                textposition="outside", cliponaxis=False,
                hovertemplate="<b>%{y}</b><br>Rotación: %{x:.1f} %<br>%{customdata[0]} de "
                              "%{customdata[1]} empleados<extra></extra>",
            )
            fig.add_vline(x=G_RATE, line_dash="dot", line_color=COLOR_NEUTRAL,
                          annotation_text=f"Promedio global {fmt_pct(G_RATE)}", annotation_position="top")
            fig.update_layout(xaxis_title="Empleados que se fueron (%)", yaxis_title=None)
            pad_axis(fig, list(seg["Tasa"]) + [G_RATE], "x", 1.35)
            show_chart(style_fig(fig, 440))
            interpretation(
                "«2,0×» significa que ese perfil se va el doble que el promedio de la empresa. "
                "Los perfiles se superponen (un representante de ventas joven puede estar en varios), "
                "por eso no deben sumarse."
            )

# ===================== TAB 4 – Hallazgos y plan de acción ==================
with tab4:
    section_title("Narrativa para la dirección", "Hallazgos para la toma de decisiones")
    st.markdown(
        f"""
**¿Qué analicé?** La información de {fmt_num(G_N)} empleados de una empresa ficticia creada por IBM:
su edad, cargo, salario, horas extras, años en la compañía y qué tan satisfechos se sienten, junto con
si dejaron o no la organización. El objetivo fue entender **quiénes se van y en qué condiciones**.

**¿Qué encontré?**
1. **Las horas extras son la señal más clara:** {fmt_pct(ot_rates['Yes'])} de quienes las hacen se fue,
   frente a {fmt_pct(ot_rates['No'])} de quienes no.
2. **Los primeros dos años son críticos:** {fmt_pct(ten_rates.loc['0–2 años', 'Tasa'])} de los empleados
   con 0 a 2 años de antigüedad se fue; con más de 10 años, solo {fmt_pct(ten_rates.loc['Más de 10 años', 'Tasa'])}.
3. **Quienes se van ganan menos:** su ingreso mediano es USD {fmt_num(G_INC_YES)}, frente a
   USD {fmt_num(G_INC_NO)} de quienes se quedan.
4. **Ventas concentra el problema:** {fmt_pct(role_rates.loc['Sales Representative', 'Tasa'])} de los
   Representantes de ventas se fue, y el departamento de Ventas rota {fmt_pct(dept_rates['Sales'])}.
5. Los empleados **solteros, jóvenes y con baja satisfacción** o mal equilibrio vida-trabajo también se van más.

Los ingresos suelen ser mayores en los cargos de mayor nivel. Para revisar si el salario se relaciona con la salida de empleados, conviene comparar personas con responsabilidades similares. Esto orienta una revisión salarial, pero no demuestra que aumentar el sueldo evite las salidas.

**¿Qué significa?** La rotación no se reparte al azar: se concentra en personas recién llegadas, en
cargos de entrada con salarios bajos y en quienes trabajan más horas de las previstas. Son grupos que
se pueden identificar con anticipación con datos que la empresa ya tiene. Estos patrones muestran
qué ocurre al mismo tiempo, pero no prueban que una cosa cause la otra; por eso las acciones deben
probarse y medirse.
        """
    )

    h1, h2 = st.columns(2)
    with h1:
        ot_g = attrition_rate(df, "Horas extras")
        ot_g["Horas extras"] = ot_g["Horas extras"].map({"Sí": "Con horas extras", "No": "Sin horas extras"})
        ot_g = ot_g.sort_values("Tasa")
        fig = px.bar(
            ot_g, x="Horas extras", y="Tasa", color="Horas extras",
            color_discrete_map={"Sin horas extras": COLOR_STAY, "Con horas extras": COLOR_LEAVE},
            text=ot_g["Tasa"].map(fmt_pct),
            title="De cada 10 empleados con horas extras, 3 se van",
        )
        fig.update_traces(textposition="outside", cliponaxis=False,
                          hovertemplate="<b>%{x}</b><br>Se fueron: %{y:.1f} %<extra></extra>")
        fig.update_layout(showlegend=False, xaxis_title=None, yaxis_title="Empleados que se fueron (%)")
        pad_axis(fig, ot_g["Tasa"], "y")
        show_chart(style_fig(fig, 380))
    with h2:
        ten = attrition_rate(df, "Antigüedad")
        fig = px.bar(
            ten, x="Antigüedad", y="Tasa", text=ten["Tasa"].map(fmt_pct),
            custom_data=["Salidas", "Empleados"],
            title="El riesgo de irse es mayor en los primeros 2 años",
        )
        fig.update_traces(
            marker_color=[COLOR_LEAVE if t > G_RATE else COLOR_STAY for t in ten["Tasa"]],
            textposition="outside", cliponaxis=False,
            hovertemplate="<b>%{x}</b><br>Se fueron: %{y:.1f} %<br>%{customdata[0]} de "
                          "%{customdata[1]} empleados<extra></extra>",
        )
        fig.update_layout(xaxis_title="Tiempo en la empresa", yaxis_title="Empleados que se fueron (%)")
        pad_axis(fig, ten["Tasa"], "y")
        show_chart(style_fig(fig, 380))
    st.caption("Estas dos figuras muestran a toda la empresa (sin filtros) para mantener la historia general.")

    section_title("Plan de acción", "¿Qué se recomendaría?", "Acciones priorizadas por impacto, con el indicador para medir su efecto.")
    plan = pd.DataFrame([
        {"Prioridad": "1 · Alta", "Acción": "Gestionar las horas extras: tope mensual por persona, alertas al líder "
                                            "cuando se supere y redistribución de cargas o contratación temporal.",
         "A quién": "Empleados con horas extras (todas las áreas)",
         "Evidencia": f"Rotación {fmt_pct(ot_rates['Yes'])} vs. {fmt_pct(ot_rates['No'])}",
         "Indicador de seguimiento": "% de empleados con horas extras y su rotación trimestral"},
        {"Prioridad": "2 · Alta", "Acción": "Programa de retención de los primeros 24 meses: inducción reforzada, "
                                            "mentor asignado y conversaciones de permanencia a los 3, 6, 12 y 18 meses.",
         "A quién": "Empleados con 0–2 años de antigüedad",
         "Evidencia": f"Rotación {fmt_pct(ten_rates.loc['0–2 años', 'Tasa'])} (casi 2× el promedio)",
         "Indicador de seguimiento": "Rotación de nuevos ingresos a 12 y 24 meses"},
        {"Prioridad": "3 · Alta", "Acción": "Plan específico para Representantes de ventas: revisar metas y "
                                            "esquema de comisiones, y definir una ruta clara hacia Ejecutivo de ventas.",
         "A quién": "Representantes de ventas",
         "Evidencia": f"Rotación {fmt_pct(role_rates.loc['Sales Representative', 'Tasa'])}, la más alta",
         "Indicador de seguimiento": "Rotación del cargo y % de promociones internas"},
        {"Prioridad": "4 · Media", "Acción": "Revisión salarial temprana en los niveles de entrada: comparar con "
                                             "el mercado y revisar a los 12 meses a quienes estén en el 25 % de menor ingreso.",
         "A quién": "Cargos de nivel 1 y salarios bajos",
         "Evidencia": f"Ingreso mediano USD {fmt_num(G_INC_YES)} (se van) vs. USD {fmt_num(G_INC_NO)} (se quedan)",
         "Indicador de seguimiento": "Brecha salarial vs. mercado y rotación del cuartil bajo"},
        {"Prioridad": "5 · Media", "Acción": "Encuesta de clima semestral y seguimiento personal a quienes "
                                             "reporten baja satisfacción o mal equilibrio vida-trabajo.",
         "A quién": "Toda la organización",
         "Evidencia": "Más rotación con satisfacción «baja» y equilibrio «malo»",
         "Indicador de seguimiento": "% de respuestas «baja/mala» y rotación de ese grupo"},
    ])
    st.table(plan.set_index("Prioridad"))

    st.markdown(
        """
**Limitaciones a tener en cuenta:** los datos son ficticios y de un solo momento (no hay fechas), no
distinguen renuncias de despidos y Recursos Humanos tiene solo 63 empleados. Las relaciones encontradas
orientan decisiones, pero no demuestran causas; se recomienda aplicar las acciones como pilotos y medir
su efecto.
        """
    )

st.markdown(
    "<div class='footer'>Luz Karime Suárez Yepez · Grupo 04 · Programación para el Análisis de Datos (203008069) · "
    "Universidad Nacional Abierta y a Distancia (UNAD) · Tutor: Gerardo Avendaño · Diciembre de 2026<br>"
    "Fuente: IBM HR Analytics Employee Attrition &amp; Performance (Kaggle) · datos ficticios con fines educativos</div>",
    unsafe_allow_html=True,
)
