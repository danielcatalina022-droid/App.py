import streamlit as st
import pandas as pd
import random
import time
from datetime import datetime

st.set_page_config(page_title="EA FC Companion - NASA Style", page_icon="🎮", layout="wide")

# Estilos CSS avanzados para portadas de periódicos, Twitter y WhatsApp
st.markdown("""
<style>
    .noticia-caja { border: 2px solid #222; padding: 20px; border-radius: 8px; background-color: #1a1a1a; margin-bottom: 20px; }
    .marca-tit { color: #e2001a; font-weight: bold; font-size: 1.4em; font-family: 'Impact', sans-serif; border-bottom: 2px solid #e2001a; }
    .as-tit { color: #f9a800; font-weight: bold; font-size: 1.4em; font-family: 'Arial Black', sans-serif; border-bottom: 2px solid #f9a800; }
    .mundo-tit { color: #0056a4; font-weight: bold; font-size: 1.4em; font-family: 'Helvetica', sans-serif; border-bottom: 2px solid #0056a4; }
    .titular-txt { font-family: 'Georgia', serif; font-size: 1.3em; font-weight: bold; color: #fff; margin-top: 8px; }
    
    .wa-burbuja { background-color: #0b141a; padding: 15px; border-radius: 12px; border-left: 6px solid #25d366; margin-bottom: 15px; }
    .wa-remitente { color: #25d366; font-weight: bold; font-size: 0.9em; }
    .wa-txt { color: #e9edef; font-size: 0.95em; margin: 5px 0; }
    
    .alerta-reto { background-color: #2b1b04; border: 2px dashed #f9a800; padding: 15px; border-radius: 8px; margin-bottom: 20px; }
</style>
""", unsafe_allow_html=True)

st.title("🎮 EA FC Companion: Motor de Dinamismo")
st.subheader("Lleva la experiencia de la NASA FC a tu juego de consola o PC")

# Inicialización de variables en la sesión
if 'noticias' not in st.session_state: st.session_state.noticias = []
if 'whatsapp' not in st.session_state: st.session_state.whatsapp = []
if 'reto_activo' not in st.session_state: st.session_state.reto_activo = "Ninguno por ahora. Juega partidos en tu consola."
if 'ultimo_pulso' not in st.session_state: st.session_state.ultimo_pulso = time.time()

# BARRA LATERAL: ENTRADA DE DATOS DESDE LA CONSOLA
st.sidebar.header("📁 Sincronizar con EA FC / FIFA")
st.sidebar.write("Sube fotos de tu tele o capturas para actualizar el algoritmo.")

foto = st.sidebar.file_uploader("Captura de EA FC (Clasificación, Plantilla, Juvenil)", type=["png", "jpg", "jpeg"])
evento_texto = st.sidebar.text_input("¿Qué acaba de pasar? (Ej: 'Perdí 3-1 contra el Betis' o 'Lesión de mi MCD')", "")

if st.sidebar.button("⚙️ Forzar Sincronización"):
    if evento_texto:
        st.session_state.reto_activo = "Procesando nueva situación de partido..."
        st.sidebar.success("¡Ecosistema EA FC Actualizado!")

if foto:
    st.sidebar.image(foto, caption="📸 Captura vinculada a la prensa", use_container_width=True)

# CONFIGURACIÓN DEL TEMPORIZADOR AUTOMÁTICO
st.sidebar.divider()
tiempo_bucle = st.sidebar.slider("Actualizar prensa cada (segundos simulados):", min_value=15, max_value=60, value=30)

# LÓGICA AUTOMÁTICA BASADA EN TU PARTIDA DE EA FC
tiempo_actual = time.time()
if tiempo_actual - st.session_state.ultimo_pulso >= tiempo_bucle:
    st.session_state.ultimo_pulso = tiempo_actual
    hora_str = datetime.now().strftime("%H:%M")
    
    # Periódicos de España
    periodicos = [
        {"nombre": "MARCA", "clase": "marca-tit"},
        {"nombre": "AS", "clase": "as-tit"},
        {"nombre": "MUNDO DEPORTIVO", "clase": "mundo-tit"}
    ]
    p = random.choice(periodicos)
    
    # Análisis de la situación escrita por el usuario para EA FC
    contexto = evento_texto if evento_texto else "El club sigue su curso en la temporada de EA FC"
    
    if "perdi" in contexto.lower() or "perdimos" in contexto.lower() or "derrota" in contexto.lower():
        titular = f"💥 Crisis en el banquillo: La última derrota destapa las críticas tácticas."
        msg_segundo = "Míster, la directiva está de un humor de perros tras este partido. Como no ganemos el próximo partido de EA FC, peligra nuestro puesto. ¿Cambiamos la formación a una 5-4-1?"
        st.session_state.reto_activo = "⚠️ RETO OBLIGATORIO: En tu próximo partido de EA FC, debes jugar con una formación ultra-defensiva y no puedes encajar goles. Si encajas, debes vender a un defensa en el próximo mercado."
        
    elif "lesion" in contexto.lower() or "lesión" in contexto.lower():
        titular = f"🚑 Alarma médica en el club: El cuerpo técnico busca soluciones de urgencia."
        msg_segundo = "Jefe, los fisios confirman la baja. No tenemos recambio en el primer equipo. Hay que mirar la cantera de EA FC sí o sí o cambiar el esquema."
        st.session_state.reto_activo = "🚀 RETO OBLIGATORIO: Sube a un jugador de las fuerzas básicas (cantera) de tu EA FC que tenga menos de 70 de media y ponlo de titular los próximos 3 partidos."
        
    elif "fiché" in contexto.lower() or "fiche" in contexto.lower() or "fichaje" in contexto.lower():
        titular = f"💰 ¡Bomba en el mercado! El nuevo fichaje genera máxima expectación en España."
        msg_segundo = "Míster, la prensa va a presionar mucho al chico nuevo en el próximo partido. Deberíamos darle los galones de los penaltis o faltas para que gane confianza rápido."
        st.session_state.reto_activo = "🎯 RETO OBLIGATORIO: El nuevo fichaje debe meter gol o dar una asistencia en su partido de debut en tu consola. Si no lo hace, no podrá jugar el siguiente encuentro."
        
    else:
        # Eventos aleatorios de fútbol si el usuario no escribe nada
        eventos_aleatorios = [
            {"tit": "⚖️ ¿Problemas de vestuario? Rumores apuntan a un motín contra el mánager.", "wa": "Míster, el capitán está enfadado porque no juega los minutos de juego que le promete EA FC. Habla con él o pide el traspaso.", "reto": "🔄 RETO OBLIGATORIO: En tu próximo partido de EA FC, deja al jugador con más media de tu plantilla en el banquillo durante los 90 minutos."},
            {"tit": "💸 Cláusula de rescisión activada: Un grande de Europa amenaza la plantilla.", "wa": "¡Jefe! Han pagado la cláusula de uno de nuestros centrocampistas de forma unilateral. No podemos hacer nada.", "reto": "❌ RETO OBLIGATORIO: Ve a tu plantilla de EA FC y transfiere/vende inmediatamente al jugador que elijas de tu centro del campo. Tienes prohibido usarlo desde ya."}
        ]
        ev = random.choice(eventos_aleatorios)
        titular = ev["tit"]
        msg_segundo = ev["wa"]
        st.session_state.reto_activo = ev["reto"]

    # Añadir a las listas
    st.session_state.noticias.insert(0, {"diario": p["nombre"], "clase": p["clase"], "titular": titular, "hora": hora_str})
    st.session_state.whatsapp.insert(0, {"mensaje": msg_segundo, "hora": hora_str})

# BOTÓN DE REFRESCO DE EVENTOS
if st.button("🔄 Siguiente evento / Sincronizar Consola"):
    st.rerun()

st.divider()

# TABLÓN DE DESAFÍOS TÁCTICOS EN TIEMPO REAL
st.markdown(f"""
<div class="alerta-reto">
    <h3 style="margin: 0; color: #f9a800; font-family: sans-serif;">🎯 Directiva de la NASA FC - Desafío Actual para tu Consola:</h3>
    <p style="margin: 10px 0 0 0; color: #fff; font-size: 1.1em; font-weight: bold;">{st.session_state.reto_activo}</p>
</div>
""", unsafe_allow_html=True)

# COLUMNAS: PRENSA VS WHATSAPP
col_prensa, col_wa = st.columns(2)

with col_prensa:
    st.header("📰 Kiosco de Portadas")
    if st.session_state.noticias:
        for n in st.session_state.noticias[:3]:
            st.markdown(f"""
            <div class="noticia-caja">
                <div class="{n['clase']}">{n['diario']} <span style="float:right; color:#666; font-size:0.65em;">⏱️ {n['hora']}</span></div>
                <div class="titular-txt">{n['titular']}</div>
                <p style="color:#aaa; font-size:0.85em; margin-top:5px; margin-bottom:0;">Corresponsal en el juego · Sincronizado con tus datos de EA FC.</p>
            </div>
            """, unsafe_allow_html=True)
    else:
        st.info("Esperando datos de tus partidos de FIFA/EA FC...")

with col_wa:
    st.header("💬 WhatsApp del Staff")
    if st.session_state.whatsapp:
        for w in st.session_state.whatsapp[:3]:
            st.markdown(f"""
            <div class="wa-burbuja">
                <div class="wa-remitente">Segundo Entrenador 📋 <span style="float:right; color:#8696a0; font-size:0.8em;">{w['hora']}</span></div>
                <div class="wa-txt">{w['mensaje']}</div>
            </div>
            """, unsafe_allow_html=True)
    else:
        st.info("Bandeja de entrada vacía.")

# Bucle continuo de recarga
time.sleep(10)
st.rerun()
