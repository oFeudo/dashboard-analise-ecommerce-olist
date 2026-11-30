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
## Fonte dos dados

- Olist Brazilian E-Commerce Public Dataset (Kaggle) — `olist_customers_dataset.csv`
- Referência de distribuição populacional por região: IBGE, Censo 2022 (aproximado)
