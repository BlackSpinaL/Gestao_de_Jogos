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
                    rgba(9, 11, 22, 0.42) 0%,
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

html, body, .stApp {{
    font-family: 'Rawline', 'Segoe UI', Tahoma, sans-serif !important;
}}

.stApp *:not(.material-symbols-rounded):not([data-testid="stIconMaterial"]) {{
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

/* ===== TEXTOS GERAIS (baixa especificidade com :where) ===== */

:where(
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
    [data-testid="stWidgetLabel"]
) {{
    color: #FFFFFF;
}}

/* ===== CONTAINER ===== */

.block-container {{
    max-width: 1080px !important;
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
    gap: 14px !important;

    text-align: center !important;
    color: #F8FAFC !important;

    font-weight: 700;
    font-size: 2.55rem;
    line-height: 1.2;

    margin: 0 0 0.85rem 0;
    letter-spacing: 1.2px;
    text-transform: uppercase;

    text-shadow:
        0 2px 10px rgba(0, 0, 0, 0.95),
        0 0 18px rgba(56, 189, 248, 0.65),
        0 0 32px rgba(192, 132, 252, 0.35);
}}

.titulo-icon {{
    font-family: 'Material Symbols Rounded' !important;

    font-size: 2.85rem !important;
    font-weight: 400 !important;

    color: #FACC15 !important;
    line-height: 1 !important;

    text-shadow:
        0 0 14px rgba(250, 204, 21, 0.85),
        0 0 28px rgba(250, 204, 21, 0.45);
}}

/* ===== WRAPPER E SUBTÍTULO EM PÍLULA ===== */

.subtitulo-wrap {{
    display: flex !important;
    justify-content: center !important;
    width: 100% !important;
    margin: 0 0 2.4rem 0 !important;
}}

.subtitulo-central {{
    display: inline-block !important;

    padding: 0.45rem 1.35rem;

    background: rgba(12, 16, 32, 0.78);
    border: 1px solid rgba(56, 189, 248, 0.4);
    border-radius: 999px;

    backdrop-filter: blur(8px);

    text-align: center !important;
    color: #BAE6FD !important;

    font-weight: 400;
    font-size: 1rem;
    letter-spacing: 0.45px;

    box-shadow:
        0 4px 14px rgba(0, 0, 0, 0.5),
        inset 0 0 10px rgba(56, 189, 248, 0.12);

    text-shadow: 0 1px 4px rgba(0, 0, 0, 0.9);
}}

/* ===== WRAPPER DO CARD ===== */

.app-card-wrap {{
    width: 100% !important;
    margin-bottom: 1.05rem !important;
}}

/* ===== CARDS DOS JOGOS ===== */

.stApp a.app-card {{
    position: relative;
    display: flex !important;
    align-items: center !important;
    justify-content: space-between !important;

    gap: 1.1rem !important;

    width: 100% !important;
    min-height: 94px !important;
    box-sizing: border-box !important;

    padding: 1.1rem 1.4rem !important;
    margin: 0 !important;

    background:
        linear-gradient(
            135deg,
            rgba(13, 17, 34, 0.88) 0%,
            rgba(18, 22, 44, 0.78) 100%
        ) !important;

    backdrop-filter: blur(12px) !important;

    border: 1px solid rgba(var(--accent-rgb), 0.45) !important;
    border-left: 4px solid var(--accent) !important;
    border-radius: 13px !important;

    box-shadow:
        0 6px 18px rgba(0, 0, 0, 0.65),
        inset 0 0 18px rgba(var(--accent-rgb), 0.08),
        0 0 12px rgba(var(--accent-rgb), 0.15) !important;

    color: #F1F5F9 !important;
    text-decoration: none !important;

    transition: all 0.24s cubic-bezier(0.22, 1, 0.36, 1) !important;
    overflow: hidden;
}}

/* Brilho diagonal sutil no card */

.stApp a.app-card::before {{
    content: "";
    position: absolute;
    inset: 0;
    background: linear-gradient(
        120deg,
        transparent 20%,
        rgba(var(--accent-rgb), 0.09) 50%,
        transparent 80%
    );
    pointer-events: none;
}}

/* ===== EFEITO HOVER ===== */

.stApp a.app-card:hover {{
    background:
        linear-gradient(
            135deg,
            rgba(22, 27, 52, 0.96) 0%,
            rgba(28, 32, 62, 0.9) 100%
        ) !important;

    border-color: rgba(var(--accent-rgb), 0.95) !important;
    border-left-color: var(--accent) !important;

    transform: translateY(-3px) scale(1.008) !important;

    box-shadow:
        0 10px 24px rgba(0, 0, 0, 0.75),
        0 0 22px rgba(var(--accent-rgb), 0.42),
        inset 0 0 24px rgba(var(--accent-rgb), 0.18) !important;

    text-decoration: none !important;
}}

/* ===== LADO ESQUERDO DO CARD ===== */

.stApp a.app-card .app-left {{
    display: flex !important;
    align-items: center !important;
    gap: 1.05rem !important;
    flex: 1 !important;
    min-width: 0 !important;
}}

/* ===== CÁPSULA DO ÍCONE ===== */

.stApp a.app-card .app-icon-box {{
    display: inline-flex !important;
    align-items: center !important;
    justify-content: center !important;

    width: 52px !important;
    height: 52px !important;
    flex-shrink: 0 !important;

    border-radius: 12px !important;

    background: rgba(var(--accent-rgb), 0.15) !important;
    border: 1px solid rgba(var(--accent-rgb), 0.5) !important;

    box-shadow:
        inset 0 0 12px rgba(var(--accent-rgb), 0.25),
        0 0 10px rgba(var(--accent-rgb), 0.2) !important;

    transition: all 0.24s ease !important;
}}

.stApp a.app-card:hover .app-icon-box {{
    background: rgba(var(--accent-rgb), 0.26) !important;
    border-color: var(--accent) !important;
    box-shadow:
        inset 0 0 14px rgba(var(--accent-rgb), 0.4),
        0 0 16px rgba(var(--accent-rgb), 0.5) !important;
    transform: scale(1.06);
}}

.stApp a.app-card .app-icon {{
    font-family: 'Material Symbols Rounded' !important;

    font-size: 28px !important;
    font-weight: 400 !important;

    color: var(--accent) !important;

    line-height: 1 !important;

    text-shadow: 0 0 10px rgba(var(--accent-rgb), 0.8);
}}

/* ===== TEXTOS DO CARD ===== */

.stApp a.app-card .app-text {{
    display: flex !important;
    flex-direction: column !important;
    justify-content: center !important;
    align-items: flex-start !important;
    gap: 4px !important;
    min-width: 0 !important;
    text-align: left !important;
}}

.stApp a.app-card .app-name {{
    font-size: 1.3rem !important;
    font-weight: 600 !important;

    color: #F8FAFC !important;

    line-height: 1.25 !important;
    text-align: left !important;

    letter-spacing: 0.25px;
    transition: color 0.22s ease !important;
}}

.stApp a.app-card:hover .app-name {{
    color: #FFFFFF !important;
    text-shadow: 0 0 12px rgba(var(--accent-rgb), 0.7);
}}

.stApp a.app-card .app-tag {{
    font-size: 0.86rem !important;
    font-weight: 500 !important;

    color: rgba(var(--accent-rgb), 0.95) !important;

    letter-spacing: 0.75px;
    text-transform: uppercase;
    text-align: left !important;
}}

/* ===== SETA À DIREITA ===== */

.stApp a.app-card .app-arrow {{
    font-family: 'Material Symbols Rounded' !important;

    font-size: 26px !important;
    font-weight: 400 !important;

    color: rgba(var(--accent-rgb), 0.75) !important;

    flex-shrink: 0 !important;
    display: inline-flex !important;
    align-items: center !important;
    transition: all 0.24s ease !important;
}}

.stApp a.app-card:hover .app-arrow {{
    color: var(--accent) !important;
    transform: translateX(4px) !important;
    text-shadow: 0 0 12px rgba(var(--accent-rgb), 0.9);
}}

/* ===== RODAPÉ ===== */

.rodape-minimo {{
    text-align: center;

    color: #CBD5E1 !important;

    font-size: 0.86rem;

    margin-top: 2.8rem;
    padding-top: 1rem;

    border-top: 1px solid rgba(148, 163, 184, 0.22);

    letter-spacing: 0.35px;
    line-height: 1.75;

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
    '<span>Fliperama de Mesa</span>'
    '</h1>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="subtitulo-wrap">'
    '<span class="subtitulo-central">Escolha um jogo e clique para abrir em uma nova aba</span>'
    '</div>',
    unsafe_allow_html=True
)


# ==========================================
# CADASTRO DOS JOGOS (COM CORES DOS CARDS)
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
    "Sequência": {
        "url": "https://sequencia.streamlit.app/",
        "icon": "grid_view",
        "tag": "Cartas & Estratégia",
        "accent": "#38BDF8",
        "rgb": "56, 189, 248"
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

    # Tudo em uma única linha, usando apenas <span> dentro de <a>
    # para impedir que o parser Markdown do Streamlit quebre o card.
    bloco_html = (
        f'<div class="app-card-wrap">'
        f'<a class="app-card" style="--accent: {accent}; --accent-rgb: {rgb};" '
        f'href="{url_segura}" target="_blank" rel="noopener noreferrer">'
        f'<span class="app-left">'
        f'<span class="app-icon-box">'
        f'<span class="material-symbols-rounded app-icon">{icone}</span>'
        f'</span>'
        f'<span class="app-text">'
        f'<span class="app-name">{nome_seguro}</span>'
        f'<span class="app-tag">{tag}</span>'
        f'</span>'
        f'</span>'
        f'<span class="material-symbols-rounded app-arrow">arrow_forward</span>'
        f'</a>'
        f'</div>'
    )

    st.markdown(bloco_html, unsafe_allow_html=True)


# ==========================================
# ORGANIZAÇÃO ALFABÉTICA EM DUAS COLUNAS
# ==========================================

itens_ordenados = sorted(
    apps.items(),
    key=lambda item: item[0].casefold()
)

meio = (len(itens_ordenados) + 1) // 2

coluna_1 = itens_ordenados[:meio]
coluna_2 = itens_ordenados[meio:]

col_esq, col_dir = st.columns(2, gap="medium")


# ===== COLUNA ESQUERDA =====

with col_esq:
    for nome, info in coluna_1:
        criar_card(nome, info)


# ===== COLUNA DIREITA =====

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
