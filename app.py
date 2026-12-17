import streamlit as st
import base64
import html

# ==========================================
# CONFIGURAÇÕES DA PÁGINA
# ==========================================

st.set_page_config(
    page_title="Fliperama de Mesa",
    layout="wide",
    initial_sidebar_state="collapsed"
)


# ==========================================
# FUNÇÕES AUXILIARES
# ==========================================

def get_base64(bin_file):
    try:
        with open(bin_file, "rb") as f:
            data = f.read()
        return base64.b64encode(data).decode()
    except FileNotFoundError:
        return None


def get_font_face_css():
    font_300 = get_base64("rawline-300.ttf")
    font_400 = get_base64("rawline-400.ttf")
    font_700 = get_base64("rawline-700.ttf")

    css = ""

    if font_300:
        css += f"""
        @font-face {{
            font-family: 'Rawline';
            src: url('data:font/ttf;base64,{font_300}') format('truetype');
            font-weight: 300;
        }}
        """

    if font_400:
        css += f"""
        @font-face {{
            font-family: 'Rawline';
            src: url('data:font/ttf;base64,{font_400}') format('truetype');
            font-weight: 400;
        }}
        """

    if font_700:
        css += f"""
        @font-face {{
            font-family: 'Rawline';
            src: url('data:font/ttf;base64,{font_700}') format('truetype');
            font-weight: 700;
        }}
        """

    return css


def set_background(png_file):
    bin_str = get_base64(png_file)

    if bin_str:
        page_bg_img = f"""
        <style>
        .stApp {{
            background-image:
                radial-gradient(
                    circle at 50% 45%,
                    rgba(9, 11, 22, 0.45) 0%,
                    rgba(8, 10, 20, 0.78) 100%
                ),
                url("data:image/png;base64,{bin_str}");

            background-size: cover;
            background-position: center;
            background-repeat: no-repeat;
            background-attachment: fixed;
        }}
        </style>
        """

        st.markdown(page_bg_img, unsafe_allow_html=True)
        return True

    return False


# ==========================================
# IMAGEM DE FUNDO
# ==========================================

if not set_background("fundo.jpg"):
    if not set_background("fundo.png"):
        st.warning("⚠️ Imagem de fundo não encontrada!")


# ==========================================
# FONTES
# ==========================================

font_css = get_font_face_css()


# ==========================================
# IMPORTAÇÃO DOS ÍCONES
# ==========================================

st.markdown(
    '<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Material+Symbols+Rounded:opsz,wght,FILL,GRAD@20..48,400,0,0">',
    unsafe_allow_html=True
)


# ==========================================
# ESTILIZAÇÃO
# ==========================================

st.markdown(f"""
<style>

{font_css}

/* ===== FONTES GERAIS ===== */

html, body, .stApp, .stApp * {{
    font-family: 'Rawline', 'Segoe UI', Tahoma, sans-serif !important;
}}

/* Preservar fonte dos ícones */

[data-testid="stIconMaterial"],
.material-symbols-rounded,
span[class*="material-symbols"],
.material-icons,
.msr {{
    font-family: 'Material Symbols Rounded' !important;
}}

/* ===== TEXTOS ===== */

.stApp h1,
.stApp h2,
.stApp h3,
.stApp h4,
.stApp h5,
.stApp h6,
.stApp p,
.stApp span,
.stApp div,
.stApp a,
.stApp li,
.stApp label,
[data-testid="stMarkdownContainer"],
[data-testid="stWidgetLabel"] {{
    color: #FFFFFF !important;
}}

/* ===== CONTAINER ===== */

.block-container {{
    max-width: 960px !important;
    margin: 0 auto !important;
    padding-top: 2.2rem;
    padding-bottom: 2rem;
    padding-left: 2rem;
    padding-right: 2rem;
}}

/* ===== TÍTULO ARCADE ===== */

.titulo-central {{
    display: flex !important;
    align-items: center !important;
    justify-content: center !important;
    gap: 12px !important;

    text-align: center !important;
    color: #F8FAFC !important;

    font-weight: 700;
    font-size: 2rem;
    line-height: 1.2;

    margin: 0 0 0.55rem 0;
    letter-spacing: 1px;
    text-transform: uppercase;

    text-shadow:
        0 2px 10px rgba(0, 0, 0, 0.95),
        0 0 18px rgba(56, 189, 248, 0.65),
        0 0 32px rgba(192, 132, 252, 0.35);
}}

.titulo-icon {{
    font-family: 'Material Symbols Rounded' !important;

    font-size: 2.2rem !important;
    font-weight: 400 !important;

    color: #FACC15 !important;
    line-height: 1 !important;

    text-shadow:
        0 0 14px rgba(250, 204, 21, 0.85),
        0 0 28px rgba(250, 204, 21, 0.45);
}}

/* ===== SUBTÍTULO EM PÍLULA ===== */

.subtitulo-central {{
    display: table;
    margin: 0 auto 2.2rem auto;

    padding: 0.32rem 1rem;

    background: rgba(12, 16, 32, 0.72);
    border: 1px solid rgba(56, 189, 248, 0.3);
    border-radius: 999px;

    backdrop-filter: blur(8px);

    text-align: center !important;
    color: #BAE6FD !important;

    font-weight: 400;
    font-size: 0.82rem;
    letter-spacing: 0.4px;

    box-shadow:
        0 4px 14px rgba(0, 0, 0, 0.5),
        inset 0 0 10px rgba(56, 189, 248, 0.1);

    text-shadow: 0 1px 4px rgba(0, 0, 0, 0.9);
}}

/* ===== CARDS DOS JOGOS (ESTILO ISOMÉTRICO NEON) ===== */

a.app-card {{
    position: relative;
    display: flex !important;
    align-items: center !important;
    justify-content: space-between !important;

    gap: 0.9rem !important;

    width: 100% !important;
    min-height: 76px !important;

    padding: 0.85rem 1.1rem !important;
    margin-bottom: 0.85rem !important;

    background:
        linear-gradient(
            135deg,
            rgba(13, 17, 34, 0.86) 0%,
            rgba(18, 22, 44, 0.76) 100%
        ) !important;

    backdrop-filter: blur(12px) !important;

    border: 1px solid rgba(var(--accent-rgb), 0.42) !important;
    border-left: 4px solid var(--accent) !important;
    border-radius: 12px !important;

    box-shadow:
        0 6px 18px rgba(0, 0, 0, 0.6),
        inset 0 0 18px rgba(var(--accent-rgb), 0.08),
        0 0 12px rgba(var(--accent-rgb), 0.12) !important;

    color: #F1F5F9 !important;
    text-decoration: none !important;

    transition: all 0.24s cubic-bezier(0.22, 1, 0.36, 1) !important;
    overflow: hidden;
}}

/* Brilho diagonal sutil no card */

a.app-card::before {{
    content: "";
    position: absolute;
    inset: 0;
    background: linear-gradient(
        120deg,
        transparent 20%,
        rgba(var(--accent-rgb), 0.08) 50%,
        transparent 80%
    );
    pointer-events: none;
}}

/* ===== EFEITO HOVER ===== */

a.app-card:hover {{
    background:
        linear-gradient(
            135deg,
            rgba(22, 27, 52, 0.95) 0%,
            rgba(28, 32, 62, 0.88) 100%
        ) !important;

    border-color: rgba(var(--accent-rgb), 0.95) !important;
    border-left-color: var(--accent) !important;

    transform: translateY(-3px) scale(1.008) !important;

    box-shadow:
        0 10px 24px rgba(0, 0, 0, 0.7),
        0 0 22px rgba(var(--accent-rgb), 0.38),
        inset 0 0 24px rgba(var(--accent-rgb), 0.16) !important;

    text-decoration: none !important;
}}

/* ===== LADO ESQUERDO DO CARD ===== */

.app-left {{
    display: flex !important;
    align-items: center !important;
    gap: 0.85rem !important;
    flex: 1 !important;
    min-width: 0;
}}

/* ===== CÁPSULA DO ÍCONE ===== */

.app-icon-box {{
    display: flex !important;
    align-items: center !important;
    justify-content: center !important;

    width: 42px !important;
    height: 42px !important;
    flex-shrink: 0 !important;

    border-radius: 10px !important;

    background: rgba(var(--accent-rgb), 0.14) !important;
    border: 1px solid rgba(var(--accent-rgb), 0.45) !important;

    box-shadow:
        inset 0 0 12px rgba(var(--accent-rgb), 0.22),
        0 0 10px rgba(var(--accent-rgb), 0.18);

    transition: all 0.24s ease !important;
}}

a.app-card:hover .app-icon-box {{
    background: rgba(var(--accent-rgb), 0.24) !important;
    border-color: var(--accent) !important;
    box-shadow:
        inset 0 0 14px rgba(var(--accent-rgb), 0.35),
        0 0 16px rgba(var(--accent-rgb), 0.45);
    transform: scale(1.06);
}}

.app-icon {{
    font-family: 'Material Symbols Rounded' !important;

    font-size: 23px !important;
    font-weight: 400 !important;

    color: var(--accent) !important;

    line-height: 1 !important;

    text-shadow: 0 0 10px rgba(var(--accent-rgb), 0.75);
}}

/* ===== TEXTOS DO CARD ===== */

.app-text {{
    display: flex !important;
    flex-direction: column !important;
    justify-content: center !important;
    gap: 3px !important;
    min-width: 0;
}}

a.app-card .app-name {{
    font-size: 1.03rem !important;
    font-weight: 600 !important;

    color: #F8FAFC !important;

    line-height: 1.25 !important;
    text-align: left !important;

    letter-spacing: 0.2px;
    transition: color 0.22s ease !important;
}}

a.app-card:hover .app-name {{
    color: #FFFFFF !important;
    text-shadow: 0 0 12px rgba(var(--accent-rgb), 0.65);
}}

.app-tag {{
    font-size: 0.72rem !important;
    font-weight: 400 !important;

    color: rgba(var(--accent-rgb), 0.92) !important;

    letter-spacing: 0.6px;
    text-transform: uppercase;
    text-align: left !important;
}}

/* ===== SETA À DIREITA ===== */

.app-arrow {{
    font-family: 'Material Symbols Rounded' !important;

    font-size: 21px !important;
    font-weight: 400 !important;

    color: rgba(var(--accent-rgb), 0.7) !important;

    flex-shrink: 0 !important;
    transition: all 0.24s ease !important;
}}

a.app-card:hover .app-arrow {{
    color: var(--accent) !important;
    transform: translateX(4px) !important;
    text-shadow: 0 0 12px rgba(var(--accent-rgb), 0.9);
}}

/* ===== RODAPÉ ===== */

.rodape-minimo {{
    text-align: center;

    color: #94A3B8 !important;

    font-size: 10.5px;

    margin-top: 2.6rem;
    padding-top: 0.9rem;

    border-top: 1px solid rgba(148, 163, 184, 0.18);

    letter-spacing: 0.35px;
    line-height: 1.7;

    text-shadow: 0 1px 4px rgba(0, 0, 0, 0.98);
}}

.rodape-minimo strong {{
    color: #FACC15 !important;
    font-weight: 600;
    text-shadow: 0 0 8px rgba(250, 204, 21, 0.4);
}}

</style>
""", unsafe_allow_html=True)


# ==========================================
# TÍTULO E SUBTÍTULO
# ==========================================

st.markdown(
    '<h1 class="titulo-central">'
    '<span class="material-symbols-rounded titulo-icon">sports_esports</span>'
    'Fliperama de Mesa'
    '</h1>',
    unsafe_allow_html=True
)

st.markdown(
    '<p class="subtitulo-central">Escolha um quadrante e clique para abrir o jogo em uma nova aba</p>',
    unsafe_allow_html=True
)


# ==========================================
# CADASTRO DOS JOGOS (COM CORES DOS QUADRANTES)
# ==========================================

apps = {
    "Cemitério das Almas": {
        "url": "https://cemiteriodasalmas.streamlit.app/",
        "icon": "skull",
        "tag": "Terror & Estratégia",
        "accent": "#2DD4BF",
        "rgb": "45, 212, 191"
    },
    "Pacman": {
        "url": "https://pacmantabuleiro.streamlit.app/",
        "icon": "sports_esports",
        "tag": "Labirinto Arcade",
        "accent": "#FACC15",
        "rgb": "250, 204, 21"
    },
    "Pega Ladrão": {
        "url": "https://pegaladrao.streamlit.app/",
        "icon": "directions_run",
        "tag": "Ação & Perseguição",
        "accent": "#FBBF24",
        "rgb": "251, 191, 36"
    },
    "Rock And Roll Racing": {
        "url": "https://rocknrollracing.streamlit.app/",
        "icon": "sports_motorsports",
        "tag": "Corrida & Turbo",
        "accent": "#C084FC",
        "rgb": "192, 132, 252"
    },
}


# ==========================================
# FUNÇÃO PARA CRIAR OS CARDS
# ==========================================

def criar_card(nome, info):
    nome_seguro = html.escape(nome)
    url_segura = html.escape(info["url"], quote=True)
    icone = html.escape(info["icon"])
    tag = html.escape(info.get("tag", "Jogar agora"))
    accent = html.escape(info.get("accent", "#38BDF8"))
    rgb = html.escape(info.get("rgb", "56, 189, 248"))

    st.markdown(
        f'<a class="app-card" '
        f'style="--accent: {accent}; --accent-rgb: {rgb};" '
        f'href="{url_segura}" target="_blank" rel="noopener noreferrer">'
        f'  <div class="app-left">'
        f'    <div class="app-icon-box">'
        f'      <span class="material-symbols-rounded app-icon">{icone}</span>'
        f'    </div>'
        f'    <div class="app-text">'
        f'      <span class="app-name">{nome_seguro}</span>'
        f'      <span class="app-tag">{tag}</span>'
        f'    </div>'
        f'  </div>'
        f'  <span class="material-symbols-rounded app-arrow">arrow_forward</span>'
        f'</a>',
        unsafe_allow_html=True
    )


# ==========================================
# ORGANIZAÇÃO ALFABÉTICA EM DUAS COLUNAS
# (Espelhando os 4 quadrantes do fundo)
# ==========================================

itens_ordenados = sorted(
    apps.items(),
    key=lambda item: item[0].casefold()
)

meio = (len(itens_ordenados) + 1) // 2

coluna_1 = itens_ordenados[:meio]
coluna_2 = itens_ordenados[meio:]

col_esq, col_dir = st.columns(2, gap="medium")


# ===== COLUNA ESQUERDA (Topo: Cemitério | Baixo: Pacman) =====

with col_esq:
    for nome, info in coluna_1:
        criar_card(nome, info)


# ===== COLUNA DIREITA (Topo: Pega Ladrão | Baixo: Racing) =====

with col_dir:
    for nome, info in coluna_2:
        criar_card(nome, info)


# ==========================================
# RODAPÉ
# ==========================================

st.markdown(
    "<p class='rodape-minimo'>"
    "Jogos de tabuleiro desenvolvidos por "
    "<strong>André Torres</strong>"
    " · Estratégia, diversão e desafios à mesa."
    "<br>"
    "© 2026 · Todos os direitos reservados"
    " · andretorres.adm@gmail.com"
    "</p>",
    unsafe_allow_html=True
)
