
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
            src: url('data:font/ttf;base64,{font_300}')
            format('truetype');
            font-weight: 300;
        }}
        """

    if font_400:
        css += f"""
        @font-face {{
            font-family: 'Rawline';
            src: url('data:font/ttf;base64,{font_400}')
            format('truetype');
            font-weight: 400;
        }}
        """

    if font_700:
        css += f"""
        @font-face {{
            font-family: 'Rawline';
            src: url('data:font/ttf;base64,{font_700}')
            format('truetype');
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
                linear-gradient(
                    rgba(11, 7, 26, 0.72),
                    rgba(11, 7, 26, 0.78)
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

st.markdown("""
<link rel="stylesheet"
href="https://fonts.googleapis.com/css2?family=Material+Symbols+Rounded:opsz,wght,FILL,GRAD@20..48,400,0,0">
""", unsafe_allow_html=True)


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
    max-width: 980px !important;
    margin: 0 auto !important;
    padding-top: 1.8rem;
    padding-bottom: 2rem;
    padding-left: 2rem;
    padding-right: 2rem;
}}

/* ===== TÍTULO ===== */

.titulo-central {{
    display: flex !important;
    align-items: center !important;
    justify-content: center !important;
    gap: 10px !important;

    text-align: center !important;
    color: #F8FAFC !important;

    font-weight: 700;
    font-size: 1.75rem;
    line-height: 1.25;

    margin: 0 0 0.5rem 0;
    letter-spacing: 0.4px;

    text-shadow:
        0 2px 12px rgba(0, 0, 0, 0.95),
        0 0 18px rgba(56, 189, 248, 0.35);
}}

.titulo-icon {{
    font-family: 'Material Symbols Rounded' !important;

    font-size: 2rem !important;
    font-weight: 400 !important;

    color: #FACC15 !important;
    line-height: 1 !important;

    text-shadow:
        0 0 12px rgba(250, 204, 21, 0.55);
}}

/* ===== SUBTÍTULO ===== */

.subtitulo-central {{
    text-align: center !important;

    color: #BAE6FD !important;
    font-weight: 400;
    font-size: 0.85rem;

    margin: 0 0 2.4rem 0;
    letter-spacing: 0.25px;

    text-shadow:
        0 2px 6px rgba(0, 0, 0, 0.95);
}}

/* ===== CARDS DOS JOGOS ===== */

a.app-card {{
    display: flex !important;
    align-items: center !important;
    justify-content: space-between !important;

    gap: 1rem !important;

    width: 100% !important;
    min-height: 56px !important;

    padding: 0.75rem 1.15rem !important;
    margin-bottom: 0.65rem !important;

    background: rgba(22, 14, 48, 0.86) !important;

    backdrop-filter: blur(10px) !important;

    border: 1px solid rgba(56, 189, 248, 0.35) !important;
    border-radius: 10px !important;

    box-shadow:
        0 4px 12px rgba(0, 0, 0, 0.55),
        inset 0 0 12px rgba(56, 189, 248, 0.06) !important;

    color: #F1F5F9 !important;

    text-decoration: none !important;

    transition: all 0.22s ease !important;
}}

/* ===== EFEITO HOVER ===== */

a.app-card:hover {{
    background: rgba(34, 22, 72, 0.95) !important;

    border-color: #FACC15 !important;

    transform: translateY(-2px) !important;

    box-shadow:
        0 6px 18px rgba(250, 204, 21, 0.25),
        0 0 10px rgba(56, 189, 248, 0.2) !important;

    text-decoration: none !important;
}}

/* ===== NOME DO JOGO ===== */

a.app-card .app-name {{
    font-size: 1.05rem !important;
    font-weight: 500 !important;

    color: #F1F5F9 !important;

    line-height: 1.35 !important;
    text-align: left !important;

    flex: 1 !important;

    transition: color 0.22s ease !important;
}}

a.app-card:hover .app-name {{
    color: #FEF08A !important;
}}

/* ===== ÍCONES DOS JOGOS ===== */

a.app-card .app-icon {{
    font-family: 'Material Symbols Rounded' !important;

    font-size: 22px !important;
    font-weight: 400 !important;

    color: #38BDF8 !important;

    flex-shrink: 0 !important;

    transition: all 0.22s ease !important;

    opacity: 0.9 !important;
}}

a.app-card:hover .app-icon {{
    color: #FACC15 !important;

    opacity: 1 !important;

    transform: translateX(3px) !important;
}}

/* ===== RODAPÉ ===== */

.rodape-minimo {{
    text-align: center;

    color: #94A3B8 !important;

    font-size: 10.5px;

    margin-top: 2.5rem;

    letter-spacing: 0.3px;
    line-height: 1.6;

    text-shadow:
        0 1px 4px rgba(0, 0, 0, 0.98);
}}

.rodape-minimo strong {{
    color: #FACC15 !important;
    font-weight: 600;
}}

</style>
""", unsafe_allow_html=True)


# ==========================================
# TÍTULO E SUBTÍTULO
# ==========================================

st.markdown(
    """
    <h1 class="titulo-central">
        <span class="material-symbols-rounded titulo-icon">
            sports_esports
        </span>
        Fliperama de Mesa
    </h1>
    """,
    unsafe_allow_html=True
)

st.markdown(
    """
    <p class="subtitulo-central">
        Clique em um jogo para abri-lo em uma nova aba
    </p>
    """,
    unsafe_allow_html=True
)


# ==========================================
# CADASTRO DOS JOGOS
# ==========================================

apps = {

    "Cemitério das Almas": {
        "url": "https://cemiteriodasalmas.streamlit.app/",
        "icon": "skull"
    },

    "Pacman": {
        "url": "https://pacmantabuleiro.streamlit.app/",
        "icon": "sports_esports"
    },

    "Pega Ladrão": {
        "url": "https://pegaladrao.streamlit.app/",
        "icon": "directions_run"
    },

    "Rock And Roll Racing": {
        "url": "https://rocknrollracing.streamlit.app/",
        "icon": "sports_motorsports"
    },

}


# ==========================================
# FUNÇÃO PARA CRIAR OS CARDS
# ==========================================

def criar_card(nome, info):

    nome_seguro = html.escape(nome)

    url_segura = html.escape(
        info["url"],
        quote=True
    )

    icone = html.escape(info["icon"])

    st.markdown(
        f"""
        <a class="app-card"
           href="{url_segura}"
           target="_blank"
           rel="noopener noreferrer">

            <span class="app-name">
                {nome_seguro}
            </span>

            <span class="app-icon">
                {icone}
            </span>

        </a>
        """,
        unsafe_allow_html=True
    )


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

col_esq, col_dir = st.columns(2)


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
    """
    <p class='rodape-minimo'>

        Jogos de tabuleiro desenvolvidos por
        <strong>André Torres</strong>
        · Estratégia, diversão e desafios à mesa.

        <br>

        © 2026 · Todos os direitos reservados
        · andretorres.adm@gmail.com

    </p>
    """,
    unsafe_allow_html=True
)
