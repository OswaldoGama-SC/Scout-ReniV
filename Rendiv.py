import streamlit as st
import pandas as pd
from datetime import datetime

# -----------------------------
# CONFIG
# -----------------------------
st.set_page_config(page_title="SCOUTIM PRO", layout="centered")

# -----------------------------
# GLOBAL STYLES (MINIMALISTA / PRO / CLUB)
# -----------------------------
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;600&display=swap');

/* ------------------ */
/* BASE */
/* ------------------ */
html, body, [class*="css"] {
    font-family: 'Inter', sans-serif;
    color: #F9FAFB;
}

/* 🌊 FONDO */
.stApp {
    background: linear-gradient(180deg, #000000, #0F172A, #0EA5E9);
}

/* TITULOS */
h1, h2, h3, label {
    color: #F9FAFB !important;
}

/* ------------------ */
/* CARDS */
/* ------------------ */
.card {
    background: rgba(17, 24, 39, 0.85);
    backdrop-filter: blur(6px);
    padding: 15px;
    border-radius: 12px;
    border: 1px solid rgba(255,255,255,0.05);
}

/* ------------------ */
/* BOTONES */
/* ------------------ */
div.stButton > button {
    background: linear-gradient(90deg, #B8962E, #D4AF37);
    color: black;
    font-size: 18px;
    height: 55px;
    border-radius: 12px;
    border: none;
    font-weight: 600;
}

/* ------------------ */
/* MÉTRICAS */
/* ------------------ */
div[data-testid="stMetric"] {
    background: rgba(17, 24, 39, 0.85);
    border-left: 4px solid #22D3EE;
    padding: 12px;
    border-radius: 10px;
}

/* ------------------ */
/* INPUTS (CLAROS + TEXTO NEGRO) */
/* ------------------ */
input, textarea {
    background-color: #F1F5F9 !important;
    color: black !important;
    border-radius: 10px !important;
}

input::placeholder, textarea::placeholder {
    color: #6B7280 !important;
}

/* NUMBER INPUT */
div[data-testid="stNumberInput"] input {
    color: black !important;
    background-color: #F1F5F9 !important;
}

/* ------------------ */
/* SELECTBOX (CERRADO) */
/* ------------------ */
div[data-baseweb="select"] > div {
    background-color: #F1F5F9 !important;
    color: black !important;
    border-radius: 10px;
}

div[data-baseweb="select"] span {
    color: black !important;
}

/* ------------------ */
/* DROPDOWN (SOLUCIÓN REAL) */
/* ------------------ */

/* POPUP GLOBAL (CLAVE) */
body div[data-baseweb="popover"] {
    background-color: #F1F5F9 !important;
}

/* LISTA */
body div[role="listbox"] {
    background-color: #F1F5F9 !important;
    border-radius: 10px;
}

/* OPCIONES */
body div[role="option"] {
    background-color: #F1F5F9 !important;
    color: black !important;
    font-weight: 500;
}

/* HOVER */
body div[role="option"]:hover {
    background-color: #CBD5F5 !important;
    color: black !important;
}

/* SELECCIONADO */
body div[aria-selected="true"] {
    background-color: #94A3B8 !important;
    color: black !important;
}

/* ------------------ */
/* TABS */
/* ------------------ */
button[data-baseweb="tab"] {
    color: #9CA3AF;
    font-weight: 600;
}

button[data-baseweb="tab"][aria-selected="true"] {
    color: #F9FAFB !important;
    border-bottom: 3px solid #22D3EE;
}

button[data-baseweb="tab"]:hover {
    color: #38BDF8;
}

/* ------------------ */
/* CONTENEDOR */
/* ------------------ */
.block-container {
    max-width: 800px;
}

</style>
""", unsafe_allow_html=True)
# -----------------------------
# HEADER
# -----------------------------

st.markdown("""
    <h1 style='margin:0; color:#F9FAFB; text-align:center'>SCOUT-RENDIV</h1>
    <p style='margin:0; color:#9CA3AF; text-align:center'>
    Scouting estadístico en vivo | Plataforma de análisis de rendimiento individual
    </p>
    """, unsafe_allow_html=True)

# -----------------------------
# TABS
# -----------------------------
tab1, tab2, tab3 = st.tabs(["⚡ Registro", "📊 Eventos", "📈 Estadísticas"])

# -----------------------------
# SESSION STATE
# -----------------------------
if "registro" not in st.session_state:
    st.session_state.registro = []

if "notas" not in st.session_state:
    st.session_state.notas = ""

# -----------------------------
# TAB 1 - REGISTRO
# -----------------------------
with tab1:

    st.markdown("<div class='card'>", unsafe_allow_html=True)

    colA, colB = st.columns(2)

    with colA:
        jugador = st.text_input("Jugador")
        equipo = st.text_input("Equipo")
    
    with colB:
        partido = st.text_input("Partido")
        posicion = st.text_input("Posición")

    minuto = st.number_input("Minuto", 0, 130, 0)

    st.markdown("---")

    col1, col2, col3 = st.columns(3)

    with col1:
        accion = st.selectbox("Acción", [
            "Pase", "Tiro", "Asistencia", "1vs1 defensivo","1vs1 ofensivo",
            "Recuperación", "Intercepción", "Centro", "Pérdida", "Falta",
            "Tarjeta Amarilla", "Tarjeta roja"
        ])

    with col2:
        resultado = st.selectbox("Resultado", [
            "Exitoso", "Fallado", "Gol", "Al Arco", "Desviado", "Cometida", "Recibida"
        ])

    with col3:
        zona = st.selectbox("Zona", ["Zona inicial", "Medio Campo", "Zona Final"])

    if st.button("➕ Registrar acción", use_container_width=True):

        evento = {
            "hora": datetime.now().strftime("%H:%M:%S"),
            "minuto": minuto,
            "jugador": jugador,
            "equipo": equipo,
            "partido": partido,
            "posicion": posicion,
            "accion": accion,
            "resultado": resultado,
            "zona": zona
        }

        st.session_state.registro.append(evento)
        st.success("Acción registrada")

    st.markdown("</div>", unsafe_allow_html=True)

# -----------------------------
# DATAFRAME
# -----------------------------
df = pd.DataFrame(st.session_state.registro)

# -----------------------------
# TAB 2 - EVENTOS
# -----------------------------
with tab2:
    st.markdown("<div class='card'>", unsafe_allow_html=True)
    st.dataframe(df, use_container_width=True, height=400)
    st.markdown("</div>", unsafe_allow_html=True)

# -----------------------------
# TAB 3 - STATS
# -----------------------------
with tab3:

    if not df.empty:

        goles = len(df[(df["accion"] == "Tiro") & (df["resultado"] == "Gol")])
        tiros = len(df[df["accion"] == "Tiro"])
        arco = len(df[df["resultado"] == "Al Arco"])

        pases_buenos = len(df[(df["accion"] == "Pase") & (df["resultado"] == "Exitoso")])
        pases_malos = len(df[(df["accion"] == "Pase") & (df["resultado"] == "Fallado")])

        total_pases = pases_buenos + pases_malos
        efectividad = (pases_buenos / total_pases * 100) if total_pases > 0 else 0

        recuperaciones = len(df[df["accion"] == "Recuperación"])
        intercepciones = len(df[df["accion"] == "Intercepción"])

        duelos_gan = len(df[(df["accion"] == "Duelo") & (df["resultado"] == "Exitoso")])
        duelos_per = len(df[(df["accion"] == "Duelo") & (df["resultado"] == "Fallado")])

        total_duelos = duelos_gan + duelos_per
        efectividad_duelos = (duelos_gan / total_duelos * 100) if total_duelos > 0 else 0

        col1, col2 = st.columns(2)

        with col1:
            st.metric("⚽ Goles", goles)
            st.metric("🎯 Tiros", tiros)
            st.metric("📈 % Pases", round(efectividad, 1))

        with col2:
            st.metric("🛡 Recuperaciones", recuperaciones)
            st.metric("🔍 Intercepciones", intercepciones)
            st.metric("⚔️ % Duelos", round(efectividad_duelos, 1))

        st.markdown("---")

        st.subheader("📝 Observaciones")
        st.session_state.notas = st.text_area("", value=st.session_state.notas)

        fecha = datetime.now().strftime("%Y-%m-%d")

        stats = {
            "Jugador": jugador,
            "Equipo": equipo,
            "Partido": partido,
            "Posición": posicion,
            "Goles": goles,
            "Tiros": tiros,
            "Tiros al arco": arco,
            "% Pases": efectividad,
            "Recuperaciones": recuperaciones,
            "Intercepciones": intercepciones,
            "% Duelos": efectividad_duelos,
            "Notas": st.session_state.notas
        }

        df_stats = pd.DataFrame([stats])

        csv_eventos = df.to_csv(index=False).encode("utf-8")
        csv_stats = df_stats.to_csv(index=False).encode("utf-8")

        colE, colF = st.columns(2)

        with colE:
            st.download_button("⬇️ Eventos", csv_eventos, file_name=f"eventos_{jugador}_{fecha}.csv", use_container_width=True)

        with colF:
            st.download_button("⬇️ Stats", csv_stats, file_name=f"stats_{jugador}_{fecha}.csv", use_container_width=True)

    else:
        st.info("No hay datos aún")

# -----------------------------
# RESET
# -----------------------------
if st.button("🗑️ Reiniciar", use_container_width=True):
    st.session_state.registro = []
    st.session_state.notas = ""
    st.success("Registro reiniciado")
