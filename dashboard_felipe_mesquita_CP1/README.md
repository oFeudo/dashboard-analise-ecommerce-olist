# Dashboard Profissional — Felipe Yamaguchi Mesquita

Dashboard desenvolvido em **Streamlit**, contendo:

- **Quem sou eu** — apresentação profissional
- **Minhas Qualificações** — formação, experiência e certificações
- **Skills** — competências técnicas e soft skills
- **Análise de Dados** — estudo de mercado sobre a base de clientes do
  *Olist Brazilian E-Commerce Public Dataset* (distribuição geográfica,
  concentração de mercado, teste estatístico de aderência e comportamento
  de recompra)

## Estrutura do projeto

```
dashboard/
├── app.py                     # aplicação principal (Streamlit)
├── requirements.txt           # dependências Python
├── data/
│   └── olist_customers_dataset.csv
├── assets/
│   └── foto_felipe.jpg
└── .streamlit/
    └── config.toml            # tema visual
```

## Como rodar localmente

```bash
python -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate
pip install -r requirements.txt
streamlit run app.py
```

O app abrirá em `http://localhost:8501`.

## Como publicar (hospedagem gratuita — Streamlit Community Cloud)

1. Crie um repositório público no GitHub e envie **todo** o conteúdo desta
   pasta (incluindo `data/` e `assets/`).
2. Acesse [share.streamlit.io](https://share.streamlit.io) e faça login com
   sua conta GitHub.
3. Clique em **"New app"**, selecione o repositório, a branch e o arquivo
   `app.py`.
4. Clique em **Deploy**. Em poucos minutos o link público estará disponível
   (formato `https://seu-app.streamlit.app`).
5. Copie esse link — ele é o **Entregável 1** do checkpoint.

> Alternativas de hospedagem gratuita: [Render](https://render.com) ou
> [Hugging Face Spaces](https://huggingface.co/spaces) (usando o SDK Streamlit).

## Fonte dos dados

- Olist Brazilian E-Commerce Public Dataset (Kaggle) — `olist_customers_dataset.csv`
- Referência de distribuição populacional por região: IBGE, Censo 2022 (aproximado)
