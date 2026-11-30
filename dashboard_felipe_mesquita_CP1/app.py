"""
Dashboard Profissional — Felipe Yamaguchi Mesquita
Checkpoint 1 | Data Science and Statistical Computing | FIAP

Estrutura:
    1) Quem sou eu
    2) Minhas Qualificações
    3) Skills
    4) Análise de Dados — Estudo de Mercado (base Olist - Clientes E-commerce Brasil)

Como rodar localmente:
    pip install -r requirements.txt
    streamlit run app.py
"""

import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go
from scipy import stats
from pathlib import Path

# --------------------------------------------------------------------------------------
# CONFIGURAÇÃO GERAL DA PÁGINA
# --------------------------------------------------------------------------------------
st.set_page_config(
    page_title="Felipe Mesquita | Portfólio & Análise de Dados",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded",
)

BASE_DIR = Path(__file__).parent
DATA_PATH = BASE_DIR / "data" / "olist_customers_dataset.csv"
PHOTO_PATH = BASE_DIR / "assets" / "foto_felipe.jpg"

PRIMARY = "#1f5c4a"      # verde escuro (mesmo tom do currículo)
SECONDARY = "#4f9d7c"    # verde médio
ACCENT = "#e8c07d"       # dourado suave para contraste
NEUTRO = "#f2f6f4"

# --------------------------------------------------------------------------------------
# CSS CUSTOMIZADO
# --------------------------------------------------------------------------------------
st.markdown(
    f"""
    <style>
    .stApp {{ background-color: #ffffff; color: #1c1c1c; }}
    .stApp p, .stApp li, .stApp label,
    .stApp div[data-testid="stMarkdownContainer"],
    .stApp div[data-testid="stCaptionContainer"],
    .stApp div[data-testid="stMetricValue"],
    .stApp div[data-testid="stMetricLabel"] {{ color: #1c1c1c; }}
    section[data-testid="stSidebar"] {{ background-color: {NEUTRO}; }}
    section[data-testid="stSidebar"] label, section[data-testid="stSidebar"] p,
    section[data-testid="stSidebar"] h2 {{ color: #1c1c1c; }}
    h1, h2, h3, h4 {{ color: {PRIMARY}; }}
    .section-card, .section-card p, .section-card li, .section-card b {{ color: #1c1c1c; }}
    .section-card h4 {{ color: {PRIMARY}; }}
    .section-card a {{ color: {PRIMARY}; text-decoration: underline; }}
    .stTabs [data-baseweb="tab"] {{ color: #1c1c1c; }}
    .stTabs [aria-selected="true"] {{ color: {PRIMARY}; }}
    .hero {{
        background: linear-gradient(120deg, {PRIMARY} 0%, {SECONDARY} 100%);
        padding: 2.2rem 2.5rem;
        border-radius: 18px;
        color: white;
        margin-bottom: 1.5rem;
    }}
    .hero h1 {{ color: white; margin-bottom: 0.2rem; }}
    .hero p {{ color: #eafaf1; font-size: 1.05rem; margin: 0; }}
    .badge {{
        display: inline-block;
        background-color: {NEUTRO};
        color: {PRIMARY};
        border: 1px solid {SECONDARY};
        border-radius: 20px;
        padding: 5px 14px;
        margin: 4px 6px 4px 0;
        font-size: 0.88rem;
        font-weight: 600;
    }}
    .kpi-card {{
        background-color: {NEUTRO};
        border-left: 6px solid {PRIMARY};
        border-radius: 10px;
        padding: 1rem 1.2rem;
        text-align: left;
    }}
    .kpi-card h2 {{ margin: 0; color: {PRIMARY}; font-size: 1.8rem; }}
    .kpi-card p {{ margin: 0; color: #555; font-size: 0.85rem; }}
    .section-card {{
        background-color: {NEUTRO};
        border-radius: 14px;
        padding: 1.3rem 1.6rem;
        margin-bottom: 1rem;
    }}
    </style>
    """,
    unsafe_allow_html=True,
)

# --------------------------------------------------------------------------------------
# CARREGAMENTO E PREPARAÇÃO DOS DADOS (cacheado)
# --------------------------------------------------------------------------------------

REGIOES = {
    "Norte": ["AC", "AP", "AM", "PA", "RO", "RR", "TO"],
    "Nordeste": ["AL", "BA", "CE", "MA", "PB", "PE", "PI", "RN", "SE"],
    "Centro-Oeste": ["DF", "GO", "MS", "MT"],
    "Sudeste": ["ES", "MG", "RJ", "SP"],
    "Sul": ["PR", "RS", "SC"],
}
UF_PARA_REGIAO = {uf: reg for reg, ufs in REGIOES.items() for uf in ufs}

# Distribuição populacional do Brasil por região (Censo IBGE 2022, aproximado, em %)
# Usada apenas como referência para o teste estatístico de aderência (qui-quadrado).
POP_REGIAO_PCT = {
    "Norte": 9.04,
    "Nordeste": 26.60,
    "Centro-Oeste": 8.02,
    "Sudeste": 41.60,
    "Sul": 14.74,
}


@st.cache_data
def carregar_dados(path: Path) -> pd.DataFrame:
    df = pd.read_csv(path)
    df["customer_city"] = df["customer_city"].str.title()
    df["customer_state"] = df["customer_state"].str.upper()
    df["regiao"] = df["customer_state"].map(UF_PARA_REGIAO)
    return df


if not DATA_PATH.exists():
    st.error(
        "Arquivo de dados não encontrado em `data/olist_customers_dataset.csv`. "
        "Verifique se o CSV foi incluído na pasta `data/` do projeto."
    )
    st.stop()

df = carregar_dados(DATA_PATH)

# --------------------------------------------------------------------------------------
# CABEÇALHO (HERO)
# --------------------------------------------------------------------------------------
st.markdown(
    """
    <div class="hero">
        <h1>Felipe Yamaguchi Mesquita</h1>
        <p>Estudante de Engenharia de Software (FIAP) • Em busca de estágio em Tecnologia / Dados</p>
        <p>📍 São Paulo - SP &nbsp;|&nbsp; ✉️ felipemesquita77@gmail.com &nbsp;|&nbsp; 📞 (11) 99199-3797</p>
    </div>
    """,
    unsafe_allow_html=True,
)

tab1, tab2, tab3, tab4 = st.tabs(
    ["🧑‍💻 Quem sou eu", "🎓 Minhas Qualificações", "🛠️ Skills", "📊 Análise de Dados"]
)

# ========================================================================================
# ABA 1 — QUEM SOU EU
# ========================================================================================
with tab1:
    col_foto, col_texto = st.columns([1, 2.3])

    with col_foto:
        if PHOTO_PATH.exists():
            st.image(str(PHOTO_PATH), use_container_width=True)
        else:
            st.info("Adicione sua foto em `assets/foto_felipe.jpg`.")
        st.markdown(
            f"""
            <div class="section-card">
            <b>📍 Localização</b><br>Jardim Vila Mariana, Zona Sul - São Paulo/SP<br><br>
            <b>📞 Telefone</b><br>(11) 99199-3797<br><br>
            <b>✉️ E-mail</b><br>felipemesquita77@gmail.com<br><br>
            <b>🔗 LinkedIn</b><br><a href="https://www.linkedin.com/in/felipe-mesquita-666372149/" target="_blank">/in/felipe-mesquita</a><br><br>
            <b>💻 GitHub</b><br><a href="https://github.com/oFeudo" target="_blank">github.com/oFeudo</a>
            </div>
            """,
            unsafe_allow_html=True,
        )

    with col_texto:
        st.subheader("Sobre mim")
        st.write(
            """
            Sou estudante do **2º ano de Engenharia de Software na FIAP** e estou em busca de uma
            oportunidade de **estágio na área de Tecnologia e Dados**, onde eu possa aplicar e
            aprimorar meus conhecimentos técnicos, contribuir com soluções eficientes e evoluir
            profissionalmente.

            Ao longo da minha formação venho participando ativamente de **projetos de Challenge em
            parceria com empresas reais** — como Porto Seguro e o canal Passa a Bola — o que me deu
            experiência prática em desenvolvimento web, sistemas de cadastro e construção de
            dashboards com dados relevantes para o negócio.

            Este dashboard foi construído como parte do Checkpoint 1 da disciplina de *Data Science
            and Statistical Computing*, unindo meu interesse por **desenvolvimento de software** e
            **análise de dados aplicada ao contexto de negócio**.
            """
        )

        st.subheader("Idiomas")
        idiomas = [
            ("Português", "Nativo", 100),
            ("Inglês", "Avançado (TOEFL 105/120)", 90),
            ("Espanhol", "Intermediário", 60),
            ("Japonês", "Básico (A2/B1)", 30),
        ]
        for nome, nivel, pct in idiomas:
            st.write(f"**{nome}** — {nivel}")
            st.progress(pct)

# ========================================================================================
# ABA 2 — MINHAS QUALIFICAÇÕES
# ========================================================================================
with tab2:
    st.subheader("🎓 Formação Acadêmica")
    st.markdown(
        f"""
        <div class="section-card">
        <h4 style="margin-top:0;">Bacharelado em Engenharia de Software</h4>
        <b>FIAP</b> — Faculdade de Informática e Administração Paulista<br>
        2025 – 2028 (cursando, 2º ano)
        <ul>
            <li>Participação ativa em <b>Challenges</b> com empresas parceiras (Porto Seguro, Canal Passa a Bola)</li>
            <li>Matérias relevantes: Front-end Design, Computational Thinking with Python, Edge Computing &amp;
                Computer Systems, Web Development, Storytelling e Inspiração Empreendedora,
                Software &amp; Total Experience Design</li>
            <li>Disciplinas complementares via Nano Courses e portal Alura</li>
        </ul>
        </div>
        """,
        unsafe_allow_html=True,
    )

    st.subheader("💼 Experiência Profissional / Projetos")
    st.markdown(
        f"""
        <div class="section-card">
        Como aluno da FIAP, já estive envolvido em projetos de <b>Challenge</b> realizados em parceria
        com empresas parceiras:
        <ul>
            <li><b>Porto Seguro</b> — desenvolvimento de um serviço online de reparação automotiva.</li>
            <li><b>Canal Passa a Bola</b> — criação de uma plataforma digital voltada ao público do
                canal e ao futebol feminino.</li>
        </ul>
        Nesses projetos, contribuí na criação dos portais e suas identidades visuais (HTML/CSS),
        em sistemas de cadastro de usuários (Python) e na construção de dashboards para
        apresentação de dados relevantes (Power BI).
        </div>
        """,
        unsafe_allow_html=True,
    )

    st.subheader("📜 Certificações e Cursos Complementares")
    st.markdown(
        """
        <div class="section-card">
        <span class="badge">Nano Courses — FIAP</span>
        <span class="badge">Portal Alura</span>
        <span class="badge">Aliança Cultural Brasil-Japão (Japonês A2/B1)</span>
        <span class="badge">TOEFL 105/120</span>
        </div>
        """,
        unsafe_allow_html=True,
    )

# ========================================================================================
# ABA 3 — SKILLS
# ========================================================================================
with tab3:
    col_a, col_b = st.columns(2)

    with col_a:
        st.subheader("💻 Linguagens & Tecnologias")
        skills_tecnicas = {
            "Python": 80,
            "Java": 65,
            "JavaScript": 65,
            "HTML / CSS": 80,
            "React": 60,
            "SQL": 70,
            "Power BI": 75,
        }
        fig_skills = go.Figure(
            go.Bar(
                x=list(skills_tecnicas.values()),
                y=list(skills_tecnicas.keys()),
                orientation="h",
                marker_color=PRIMARY,
                text=[f"{v}%" for v in skills_tecnicas.values()],
                textposition="outside",
            )
        )
        fig_skills.update_layout(
            xaxis=dict(range=[0, 110], title="Autoavaliação (%)"),
            yaxis=dict(autorange="reversed"),
            height=380,
            margin=dict(l=10, r=10, t=10, b=10),
            plot_bgcolor="white",
        )
        st.plotly_chart(fig_skills, use_container_width=True)
        st.caption("Níveis autoavaliados — ajuste os percentuais em `app.py` conforme sua evolução.")

        st.markdown("**Ferramentas**")
        for tool in ["Power BI", "Canva", "Git / GitHub", "SQL"]:
            st.markdown(f'<span class="badge">{tool}</span>', unsafe_allow_html=True)

    with col_b:
        st.subheader("🤝 Soft Skills")
        soft_skills = [
            ("Trabalho em equipe", "Experiência colaborando em projetos de Challenge multidisciplinares."),
            ("Facilidade de aprendizado", "Rápida adaptação a novas tecnologias e ferramentas."),
            ("Criatividade e raciocínio lógico", "Aplicados na resolução de problemas de software e dados."),
        ]
        for titulo, desc in soft_skills:
            st.markdown(
                f"""
                <div class="section-card" style="margin-bottom:0.6rem;">
                <b>✅ {titulo}</b><br><span style="color:#555;">{desc}</span>
                </div>
                """,
                unsafe_allow_html=True,
            )

        st.subheader("🌐 Idiomas")
        st.markdown(
            """
            <span class="badge">Português — Nativo</span>
            <span class="badge">Inglês — Avançado</span>
            <span class="badge">Espanhol — Intermediário</span>
            <span class="badge">Japonês — Básico</span>
            """,
            unsafe_allow_html=True,
        )

# ========================================================================================
# ABA 4 — ANÁLISE DE DADOS (ESTUDO DE MERCADO)
# ========================================================================================
with tab4:
    st.subheader("📊 Estudo de Mercado — Base de Clientes Olist (E-commerce Brasileiro)")
    st.write(
        """
        A base utilizada contém os **clientes de um marketplace brasileiro (Olist)**, com
        localização (cidade, estado, CEP) de cada pedido registrado. Como estudante de
        Engenharia de Software interessado em atuar com dados e tecnologia, escolhi esta base
        por representar um cenário real de **e-commerce**, permitindo responder perguntas de
        negócio como: *onde estão os clientes?*, *o mercado está concentrado geograficamente?*
        e *existe fidelização (recompra)?*
        """
    )

    # -------------------- FILTROS --------------------
    with st.sidebar:
        st.header("🔎 Filtros — Análise de Dados")
        regioes_sel = st.multiselect(
            "Região", options=list(REGIOES.keys()), default=list(REGIOES.keys())
        )
        estados_disponiveis = sorted(df[df["regiao"].isin(regioes_sel)]["customer_state"].unique())
        estados_sel = st.multiselect(
            "Estado (UF)", options=estados_disponiveis, default=estados_disponiveis
        )

    df_f = df[df["regiao"].isin(regioes_sel) & df["customer_state"].isin(estados_sel)]

    if df_f.empty:
        st.warning("Nenhum registro para os filtros selecionados.")
        st.stop()

    # -------------------- KPIs --------------------
    total_registros = len(df_f)
    clientes_unicos = df_f["customer_unique_id"].nunique()
    taxa_recompra = 1 - (clientes_unicos / total_registros)
    n_estados = df_f["customer_state"].nunique()
    n_cidades = df_f["customer_city"].nunique()

    k1, k2, k3, k4, k5 = st.columns(5)
    kpis = [
        (k1, f"{total_registros:,}".replace(",", "."), "Pedidos / registros"),
        (k2, f"{clientes_unicos:,}".replace(",", "."), "Clientes únicos"),
        (k3, f"{taxa_recompra*100:.1f}%", "Taxa de recompra"),
        (k4, str(n_estados), "Estados atendidos"),
        (k5, str(n_cidades), "Cidades atendidas"),
    ]
    for col, valor, label in kpis:
        col.markdown(
            f'<div class="kpi-card"><h2>{valor}</h2><p>{label}</p></div>',
            unsafe_allow_html=True,
        )

    st.markdown("---")

    # -------------------- DISTRIBUIÇÃO POR ESTADO --------------------
    st.markdown("### 🗺️ Distribuição de clientes por Estado")
    por_estado = (
        df_f.groupby("customer_state").size().reset_index(name="clientes").sort_values("clientes", ascending=False)
    )
    por_estado["pct"] = por_estado["clientes"] / por_estado["clientes"].sum() * 100

    c1, c2 = st.columns([2, 1])
    with c1:
        fig_estado = px.bar(
            por_estado.head(15),
            x="customer_state",
            y="clientes",
            text="clientes",
            color_discrete_sequence=[PRIMARY],
            labels={"customer_state": "UF", "clientes": "Nº de clientes"},
        )
        fig_estado.update_traces(textposition="outside")
        fig_estado.update_layout(plot_bgcolor="white", height=420, margin=dict(t=20))
        st.plotly_chart(fig_estado, use_container_width=True)
    with c2:
        st.markdown("**Top 5 estados**")
        st.dataframe(
            por_estado.head(5).assign(pct=lambda d: d["pct"].round(1).astype(str) + "%").rename(
                columns={"customer_state": "UF", "clientes": "Clientes", "pct": "% do total"}
            ),
            hide_index=True,
            use_container_width=True,
        )
        st.info(
            f"O estado líder concentra **{por_estado.iloc[0]['pct']:.1f}%** dos clientes "
            f"({por_estado.iloc[0]['customer_state']}), indicando forte concentração geográfica "
            "típica de marketplaces brasileiros, historicamente puxados pelo eixo Sudeste."
        )

    # -------------------- ANÁLISE REGIONAL + TESTE QUI-QUADRADO --------------------
    st.markdown("### 🧭 Distribuição por Região x Distribuição Populacional do Brasil")
    por_regiao = df_f.groupby("regiao").size().reindex(REGIOES.keys()).fillna(0)
    pct_regiao_clientes = (por_regiao / por_regiao.sum() * 100).round(2)
    pct_regiao_pop = pd.Series(POP_REGIAO_PCT)

    comp = pd.DataFrame(
        {"% de Clientes (amostra)": pct_regiao_clientes, "% da População do Brasil": pct_regiao_pop}
    ).reset_index().rename(columns={"index": "Região"})

    c3, c4 = st.columns([2, 1])
    with c3:
        fig_comp = px.bar(
            comp.melt(id_vars="Região", var_name="Métrica", value_name="Percentual"),
            x="Região",
            y="Percentual",
            color="Métrica",
            barmode="group",
            color_discrete_sequence=[PRIMARY, ACCENT],
        )
        fig_comp.update_layout(plot_bgcolor="white", height=420, margin=dict(t=20))
        st.plotly_chart(fig_comp, use_container_width=True)

    with c4:
        # Teste de aderência qui-quadrado: distribuição observada de clientes por região
        # vs. distribuição esperada com base na população do Brasil.
        observado = por_regiao.reindex(REGIOES.keys()).values
        esperado_pct = pd.Series(POP_REGIAO_PCT).reindex(REGIOES.keys()).values
        esperado = esperado_pct / esperado_pct.sum() * observado.sum()

        chi2, p_valor = stats.chisquare(f_obs=observado, f_exp=esperado)
        p_valor_fmt = "< 0,0001" if p_valor < 0.0001 else f"{p_valor:.4f}"

        st.markdown("**Teste Qui-Quadrado de Aderência**")
        st.write(f"χ² = **{chi2:,.1f}**")
        st.write(f"p-valor = **{p_valor_fmt}**")
        if p_valor < 0.05:
            st.success(
                "p-valor < 0,05: a distribuição geográfica dos clientes **difere "
                "significativamente** da distribuição populacional do Brasil — o mercado "
                "e-commerce está desproporcionalmente concentrado em certas regiões "
                "(tipicamente Sudeste)."
            )
        else:
            st.info(
                "p-valor ≥ 0,05: não há evidência estatística de diferença entre a "
                "distribuição de clientes e a distribuição populacional."
            )

    # -------------------- PARETO (CONCENTRAÇÃO POR ESTADO) --------------------
    st.markdown("### 📈 Curva de Pareto — Concentração de Clientes por Estado")
    pareto = por_estado.sort_values("clientes", ascending=False).reset_index(drop=True)
    pareto["pct_acumulado"] = pareto["clientes"].cumsum() / pareto["clientes"].sum() * 100

    fig_pareto = go.Figure()
    fig_pareto.add_bar(x=pareto["customer_state"], y=pareto["clientes"], name="Clientes", marker_color=PRIMARY)
    fig_pareto.add_trace(
        go.Scatter(
            x=pareto["customer_state"],
            y=pareto["pct_acumulado"],
            name="% Acumulado",
            yaxis="y2",
            mode="lines+markers",
            line=dict(color=ACCENT, width=3),
        )
    )
    fig_pareto.add_hline(y=80, line_dash="dot", line_color="red", yref="y2")
    fig_pareto.update_layout(
        yaxis=dict(title="Nº de clientes"),
        yaxis2=dict(title="% Acumulado", overlaying="y", side="right", range=[0, 105]),
        plot_bgcolor="white",
        height=440,
        legend=dict(orientation="h", y=1.1),
    )
    st.plotly_chart(fig_pareto, use_container_width=True)

    n_estados_80 = (pareto["pct_acumulado"] <= 80).sum() + 1
    st.info(
        f"Apenas **{n_estados_80} de {len(pareto)} estados** ({n_estados_80/len(pareto)*100:.0f}% do total) "
        "concentram 80% da base de clientes — um padrão clássico de Pareto (regra 80/20), "
        "relevante para priorização logística e de marketing regional."
    )

    # -------------------- CIDADES E HHI --------------------
    st.markdown("### 🏙️ Concentração por Cidade (Índice HHI)")
    por_cidade = df_f.groupby("customer_city").size().reset_index(name="clientes").sort_values(
        "clientes", ascending=False
    )
    market_share = por_cidade["clientes"] / por_cidade["clientes"].sum()
    hhi = (market_share**2).sum() * 10000  # escala tradicional 0–10.000

    c5, c6 = st.columns([2, 1])
    with c5:
        fig_cidade = px.bar(
            por_cidade.head(15),
            x="clientes",
            y="customer_city",
            orientation="h",
            color_discrete_sequence=[SECONDARY],
            labels={"customer_city": "Cidade", "clientes": "Nº de clientes"},
        )
        fig_cidade.update_layout(
            yaxis=dict(autorange="reversed"), plot_bgcolor="white", height=440, margin=dict(t=20)
        )
        st.plotly_chart(fig_cidade, use_container_width=True)
    with c6:
        st.metric("Índice HHI (cidades)", f"{hhi:,.0f}", help="Escala de 0 a 10.000")
        if hhi < 1500:
            interpretacao = "mercado **pulverizado entre cidades** (baixa concentração no nível municipal)."
        elif hhi < 2500:
            interpretacao = "mercado com **concentração moderada** entre cidades."
        else:
            interpretacao = "mercado **altamente concentrado** em poucas cidades."
        st.write(f"O HHI calculado indica um {interpretacao}")
        st.write(
            "Isso mostra que, apesar de a base atender mais de 4 mil cidades diferentes, "
            "a concentração de mercado aparece com mais força no nível **estadual/regional** "
            "(ver curva de Pareto e comparação por região acima) do que no nível de cidade."
        )
        st.caption(
            "HHI = soma do quadrado do market share (%) de cada cidade. "
            "Quanto mais próximo de 10.000, maior a concentração."
        )
        st.write(f"São Paulo (capital) é a cidade com maior nº de clientes: "
                 f"**{por_cidade.iloc[0]['clientes']:,}** ({por_cidade.iloc[0]['clientes']/total_registros*100:.1f}% do total).".replace(",", "."))

    # -------------------- RECOMPRA --------------------
    st.markdown("### 🔁 Comportamento de Recompra dos Clientes")
    pedidos_por_cliente = df_f.groupby("customer_unique_id").size()
    dist_pedidos = pedidos_por_cliente.value_counts().sort_index()

    c7, c8 = st.columns([2, 1])
    with c7:
        fig_recompra = px.bar(
            x=dist_pedidos.index.astype(str),
            y=dist_pedidos.values,
            labels={"x": "Nº de pedidos por cliente", "y": "Nº de clientes"},
            color_discrete_sequence=[PRIMARY],
        )
        fig_recompra.update_layout(plot_bgcolor="white", height=380, margin=dict(t=20))
        st.plotly_chart(fig_recompra, use_container_width=True)
    with c8:
        media = pedidos_por_cliente.mean()
        mediana = pedidos_por_cliente.median()
        desvio = pedidos_por_cliente.std()
        st.write(f"**Média** de pedidos/cliente: {media:.3f}")
        st.write(f"**Mediana**: {mediana:.0f}")
        st.write(f"**Desvio-padrão**: {desvio:.3f}")
        st.write(f"**Clientes com >1 pedido**: {(pedidos_por_cliente > 1).sum():,}".replace(",", "."))
        st.warning(
            "A esmagadora maioria dos clientes fez **apenas 1 pedido** no período — a taxa de "
            "recompra é baixa, um ponto de atenção estratégico para ações de retenção e CRM "
            "em um marketplace deste tipo."
        )

    # -------------------- INTERVALOS DE CONFIANÇA --------------------
    st.markdown("---")
    st.markdown("### 📐 Intervalos de Confiança — Estimando parâmetros a partir de uma amostra")
    st.write(
        """
        Na prática, uma empresa raramente teria acesso à base **inteira** de clientes em tempo
        real — o mais comum é coletar uma **amostra** e usar estimação estatística para inferir
        parâmetros da população. Abaixo simulamos esse cenário: sorteamos uma amostra aleatória
        dos clientes filtrados e comparamos a **estimativa pontual** e o **intervalo de confiança**
        calculados a partir da amostra com o valor real observado na população completa.
        """
    )

    estado_lider = por_estado.iloc[0]["customer_state"]
    p_pop = por_estado.iloc[0]["clientes"] / por_estado["clientes"].sum()  # proporção populacional (referência)

    c9, c10 = st.columns([1, 2])
    with c9:
        n_amostra = st.slider(
            "Tamanho da amostra (n)", min_value=30, max_value=min(3000, total_registros), value=200, step=10
        )
        nivel_confianca = st.selectbox("Nível de confiança", ["90%", "95%", "99%"], index=1)
        z_dict = {"90%": 1.645, "95%": 1.96, "99%": 2.576}
        z = z_dict[nivel_confianca]
        redesenhar = st.button("🔀 Sortear nova amostra")

    if "seed_amostra" not in st.session_state:
        st.session_state.seed_amostra = 42
    if redesenhar:
        st.session_state.seed_amostra += 1

    amostra = df_f.sample(n=n_amostra, random_state=st.session_state.seed_amostra)

    # --- IC para proporção (clientes do estado líder) ---
    p_hat = (amostra["customer_state"] == estado_lider).mean()
    erro_padrao_p = np.sqrt(p_hat * (1 - p_hat) / n_amostra)
    ic_p_inf = max(0, p_hat - z * erro_padrao_p)
    ic_p_sup = min(1, p_hat + z * erro_padrao_p)

    # --- IC para a média de pedidos por cliente (amostra) ---
    pedidos_amostra = amostra.groupby("customer_unique_id").size()
    media_amostra = pedidos_amostra.mean()
    desvio_amostra = pedidos_amostra.std(ddof=1) if len(pedidos_amostra) > 1 else 0
    n_clientes_amostra = len(pedidos_amostra)
    if n_clientes_amostra > 1 and desvio_amostra > 0:
        t_crit = stats.t.ppf(1 - (1 - float(nivel_confianca.strip("%")) / 100) / 2, df=n_clientes_amostra - 1)
        erro_padrao_media = desvio_amostra / np.sqrt(n_clientes_amostra)
        ic_media_inf = media_amostra - t_crit * erro_padrao_media
        ic_media_sup = media_amostra + t_crit * erro_padrao_media
    else:
        ic_media_inf = ic_media_sup = media_amostra

    with c10:
        st.markdown(f"**Estimando a proporção de clientes em {estado_lider} (usando distribuição Normal / Z)**")
        fig_ic_p = go.Figure()
        fig_ic_p.add_trace(
            go.Scatter(
                x=[ic_p_inf * 100, ic_p_sup * 100], y=["Amostra", "Amostra"],
                mode="lines", line=dict(color=PRIMARY, width=8), name="IC",
            )
        )
        fig_ic_p.add_trace(
            go.Scatter(x=[p_hat * 100], y=["Amostra"], mode="markers", marker=dict(color=PRIMARY, size=14), name="Estimativa (p̂)")
        )
        fig_ic_p.add_trace(
            go.Scatter(
                x=[p_pop * 100], y=["Amostra"], mode="markers",
                marker=dict(color=ACCENT, size=16, symbol="diamond"), name="Valor real (população)",
            )
        )
        fig_ic_p.update_layout(
            height=170, margin=dict(t=10, b=30, l=10, r=10), plot_bgcolor="white",
            xaxis_title="% de clientes no estado líder", showlegend=True,
            legend=dict(orientation="h", y=-0.5),
        )
        st.plotly_chart(fig_ic_p, use_container_width=True)

        dentro = ic_p_inf <= p_pop <= ic_p_sup
        st.write(
            f"IC ({nivel_confianca}) para a proporção = **[{ic_p_inf*100:.2f}%, {ic_p_sup*100:.2f}%]**, "
            f"estimativa pontual p̂ = **{p_hat*100:.2f}%** — valor real na população: **{p_pop*100:.2f}%** "
            + ("✅ (dentro do intervalo)" if dentro else "⚠️ (fora do intervalo)")
        )

        st.markdown(f"**Estimando a média de pedidos por cliente (usando distribuição t-Student, n-1 graus de liberdade)**")
        media_pop = pedidos_por_cliente.mean()
        st.write(
            f"IC ({nivel_confianca}) para a média = **[{ic_media_inf:.3f}, {ic_media_sup:.3f}]**, "
            f"média amostral = **{media_amostra:.3f}** — média real na população: **{media_pop:.3f}**"
        )
        if desvio_amostra == 0:
            st.caption(
                "Como a taxa de recompra geral é baixa, é comum que **todos os clientes sorteados "
                "nesta amostra tenham feito exatamente 1 pedido** — o desvio-padrão amostral fica "
                "zero e o IC degenera em um único ponto. Isso ilustra bem como o **tamanho e a "
                "composição da amostra afetam a precisão da estimativa**: aumente n ou sorteie "
                "novamente para ver o intervalo se abrir."
            )

    st.caption(
        "Fórmulas aplicadas: IC para proporção = p̂ ± Z·√(p̂(1-p̂)/n); "
        "IC para média = x̄ ± t(α/2, n-1)·(s/√n) — conforme material da aula de Intervalos de Confiança "
        "(Prof. Tiago Marum, FIAP)."
    )

    st.markdown("---")
    st.markdown("### 💡 Principais Insights")
    st.markdown(
        f"""
        <div class="section-card">
        <ul>
            <li>A base de clientes está <b>fortemente concentrada no Sudeste</b>, acima da
                proporção populacional da região — evidenciado pelo teste qui-quadrado
                (p-valor {p_valor_fmt}).</li>
            <li>A <b>regra de Pareto se confirma</b> no nível estadual: poucos estados respondem
                pela maioria dos clientes, o que pode orientar decisões de logística (centros de
                distribuição) e investimento em marketing regional.</li>
            <li>O <b>HHI de {hhi:,.0f}</b> (escala 0–10.000) mostra baixa concentração no nível de
                <i>cidade</i> — a base atende mais de 4 mil municípios — mas a concentração real
                aparece no nível estadual/regional, evidenciando um mercado nacional com
                cabeça em poucos estados e cauda longa de cidades pequenas.</li>
            <li>A <b>taxa de recompra é baixa</b> ({taxa_recompra*100:.1f}%), sinalizando
                oportunidade de melhoria em programas de fidelização e CRM.</li>
        </ul>
        </div>
        """,
        unsafe_allow_html=True,
    )

    with st.expander("📋 Ver amostra dos dados utilizados"):
        st.dataframe(df_f.head(200), use_container_width=True)

    st.caption(
        "Fonte dos dados: Olist Brazilian E-Commerce Public Dataset (Kaggle). "
        "Referência populacional por região: IBGE, Censo 2022 (valores aproximados)."
    )

st.markdown("---")
st.caption("Dashboard desenvolvido por Felipe Yamaguchi Mesquita — Checkpoint 1, FIAP — Data Science and Statistical Computing.")
