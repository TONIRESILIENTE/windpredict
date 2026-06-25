import streamlit as st
import httpx

# 1. Configuração da Página e Tema Base
st.set_page_config(
    page_title="WindPredict SCADA",
    page_icon="🌬️",
    layout="wide",
    initial_sidebar_state="expanded"
)

# 2. Injeção de CSS Avançado (Fundo Temático, Glassmorphism e Efeitos Glow)
# Usamos uma imagem dark de turbinas eólicas do Unsplash com um filtro escuro para garantir leitura.
st.markdown("""
    <style>
    /* Fundo da Aplicação com Imagem de Turbinas Eólicas e Filtro Dark */
    .stApp {
        background: linear-gradient(rgba(11, 15, 26, 0.88), rgba(11, 15, 26, 0.95)), 
                    url('https://images.unsplash.com/photo-1466611653911-95081537e5b7?auto=format&fit=crop&w=1920&q=80');
        background-size: cover;
        background-position: center;
        background-attachment: fixed;
        color: #e2e8f0;
    }

    /* Estilização da Barra Lateral (Painel de Operação) */
    [data-testid="stSidebar"] {
        background-color: rgba(15, 23, 42, 0.9);
        border-right: 1px solid rgba(0, 200, 255, 0.2);
    }

    /* Cartões Visuais (Glassmorphic Cards) para os Resultados */
    .metric-card {
        background: rgba(30, 41, 59, 0.45);
        backdrop-filter: blur(8px);
        -webkit-backdrop-filter: blur(8px);
        border: 1px solid rgba(255, 255, 255, 0.1);
        border-radius: 12px;
        padding: 20px;
        text-align: center;
        box-shadow: 0 4px 30px rgba(0, 0, 0, 0.4);
        transition: transform 0.2s ease;
    }
    .metric-card:hover {
        transform: translateY(-2px);
        border-color: rgba(0, 200, 255, 0.4);
    }

    /* Títulos e Tipografia */
    h1 {
        font-family: 'Inter', sans-serif;
        font-weight: 800;
        letter-spacing: -1px;
        background: linear-gradient(90deg, #00C8FF, #00F5D4);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        text-shadow: 0 0 30px rgba(0, 200, 255, 0.2);
    }

    /* Customização dos Sliders do Streamlit */
    .stSlider [data-testid="stThumb"] {
        background-color: #00C8FF;
        box-shadow: 0 0 10px #00C8FF;
    }

    /* Botão de Disparo Estilo Industrial */
    .stButton > button {
        background: linear-gradient(135deg, #00C8FF 0%, #0077B6 100%);
        color: white;
        border: none;
        padding: 12px;
        border-radius: 8px;
        font-weight: bold;
        letter-spacing: 1px;
        box-shadow: 0 4px 15px rgba(0, 200, 255, 0.3);
        transition: all 0.3s ease;
    }
    .stButton > button:hover {
        background: linear-gradient(135deg, #00F5D4 0%, #0077B6 100%);
        box-shadow: 0 6px 20px rgba(0, 245, 212, 0.5);
        transform: scale(1.02);
    }
    </style>
    """, unsafe_allow_html=True)

# 3. BARRA LATERAL: Controles SCADA Avançados
with st.sidebar:
    st.markdown("### 🎛️ Centro de Comando SCADA")
    st.markdown(
        "Ajuste os parâmetros dos sensores da turbina para simular a telemetria:")
    st.markdown("---")

    # Sliders interativos estilizados
    velocidade_vento = st.slider(
        "🍃 Velocidade do Vento (m/s)", 0.0, 25.0, 12.0, step=0.5)
    potencia_ativa = st.slider(
        "⚡ Potência Ativa Gerada (kW)", 0.0, 2000.0, 1500.0, step=50.0)
    temperatura_gearbox = st.slider(
        "🌡️ Temperatura da Multiplicadora (°C)", 20.0, 120.0, 65.0, step=0.5)

    st.markdown("---")
    # Botão de envio
    disparar_analise = st.button(
        "🚀 TRANSMITIR TELEMETRIA", use_container_width=True)

# 4. PAINEL PRINCIPAL: Título e Visualização de Dados
st.title("🌬️ WindPredict Hub")
st.markdown("#### **Sistema Integrado de Monitoramento Térmico e Preditivo**")
st.markdown("---")

# Layout de inicialização ou exibição de dados
if disparar_analise:
    payload = {
        "velocidade_vento": velocidade_vento,
        "potencia_ativa": potencia_ativa,
        "temperatura_gearbox": temperatura_gearbox
    }

    try:
        with st.spinner("Processando dados nos microsserviços do Docker..."):
            response = httpx.post(
                "http://backend:8000/api/v1/diagnostico", json=payload, timeout=5.0)

        if response.status_code == 200:
            dados_api = response.json()
            analise = dados_api["analise"]

            # Grids de resposta utilizando HTML customizado dentro dos cartões do Streamlit
            st.markdown("### 📊 Diagnóstico de Telemetria Atual")

            c1, c2, c3 = st.columns(3)
            with c1:
                st.markdown(f"""
                <div class="metric-card">
                    <p style="color: #94a3b8; font-size: 14px; margin: 0;">TEMPERATURA ATUAL</p>
                    <h2 style="color: #f43f5e; margin: 10px 0; font-size: 36px;">{temperatura_gearbox} °C</h2>
                    <span style="color: #cbd5e1; font-size: 12px;">Leitura Direta Sensor</span>
                </div>
                """, unsafe_allow_html=True)

            with c2:
                st.markdown(f"""
                <div class="metric-card">
                    <p style="color: #94a3b8; font-size: 14px; margin: 0;">MODELO PREDITIVO (ESPERADA)</p>
                    <h2 style="color: #38bdf8; margin: 10px 0; font-size: 36px;">{analise['temperatura_esperada']} °C</h2>
                    <span style="color: #cbd5e1; font-size: 12px;">Curva Dinâmica de Potência</span>
                </div>
                """, unsafe_allow_html=True)

            with c3:
                # Cor do desvio muda baseado no perigo
                cor_desvio = "#f43f5e" if analise["anomalia_detectada"] else "#34d399"
                st.markdown(f"""
                <div class="metric-card">
                    <p style="color: #94a3b8; font-size: 14px; margin: 0;">DESVIO TÉRMICO (Δt)</p>
                    <h2 style="color: {cor_desvio}; margin: 10px 0; font-size: 36px;">+{analise['desvio_termico']} °C</h2>
                    <span style="color: #cbd5e1; font-size: 12px;">Limiar Máximo: {analise['limiar_tolerancia_configurado']}°C</span>
                </div>
                """, unsafe_allow_html=True)

            st.markdown("<br>", unsafe_allow_html=True)

            # Painel Informativo de Status Industrial
            if analise["anomalia_detectada"]:
                st.error(
                    f"🚨 **[STATUS: ALERTA CRÍTICO]** O desvio térmico violou a barreira de segurança operacional. Risco iminente de falha mecânica por fadiga térmica na gearbox.")
            else:
                st.success(
                    f"✅ **[STATUS: OPERAÇÃO NORMAL]** Turbina operando com eficiência térmica ideal dentro do envelope matemático previsto.")

        else:
            st.error(
                f"❌ Erro de comunicação com a API de Analytics. Código: {response.status_code}")

    except Exception as e:
        st.error(f"🔌 Falha crítica na rede interna do Docker Compose: {e}")
else:
    # Estado inicial amigável e profissional
    st.info("ℹ️ **Aguardando Telemetria:** Utilize os seletores industriais na barra lateral esquerda para configurar os dados dos sensores e clique em **TRANSMITIR TELEMETRIA** para iniciar a análise computacional.")
