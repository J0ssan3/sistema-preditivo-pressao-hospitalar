import streamlit as st
import pandas as pd
import plotly.express as px

# ============================
# Configuração
# ============================

st.set_page_config(page_title="Sistema de Alerta Hospitalar", layout="wide")

st.title("🏥 Sistema Preditivo de Pressão Hospitalar")
st.markdown("Modelo de previsão de risco de superlotação hospitalar")

# ============================
# Carregar dados
# ============================

df = pd.read_csv("dataset_dashboard.csv")
df['data'] = pd.to_datetime(df['data'])

# ============================
# Filtro por hospital
# ============================

hospitais = sorted(df['cnes'].unique())
hospital_selecionado = st.selectbox("Selecione o Hospital (CNES):", hospitais)

df_hosp = df[df['cnes'] == hospital_selecionado].sort_values('data')

# ============================
# Indicadores principais
# ============================

ultima_prob = df_hosp.iloc[-1]['probabilidade_risco']
ultima_taxa = df_hosp.iloc[-1]['taxa_ocupacao']

col1, col2 = st.columns(2)

col1.metric("Taxa de Ocupação Atual", f"{ultima_taxa:.2%}")
col2.metric("Probabilidade de Risco Amanhã", f"{ultima_prob:.2%}")

# ============================
# Alerta visual
# ============================

if ultima_prob >= 0.80:
    st.error("🔴 ALERTA CRÍTICO: Alta probabilidade de superlotação amanhã!")
elif ultima_prob >= 0.60:
    st.warning("🟠 Atenção: Risco moderado de superlotação.")
else:
    st.success("🟢 Situação sob controle.")

# ============================
# 📈 GRÁFICO 1 — Taxa de Ocupação
# ============================

fig1 = px.line(
    df_hosp,
    x='data',
    y='taxa_ocupacao',
    title="Evolução da Taxa de Ocupação"
)

st.plotly_chart(fig1, use_container_width=True)

# ============================
# 📊 GRÁFICO 2 — Previsão vs Real
# ============================

df_plot = df_hosp.copy()

fig2 = px.line(
    df_plot,
    x='data',
    y=['risco_real', 'risco_previsto'],
    title="Comparação: Risco Real vs Risco Previsto"
)

st.plotly_chart(fig2, use_container_width=True)

# ============================
# 🏥 RANKING DE HOSPITAIS
# ============================

st.subheader("Ranking de Hospitais Mais Críticos")

ranking = (
    df.groupby('cnes')['probabilidade_risco']
    .mean()
    .reset_index()
    .sort_values(by='probabilidade_risco', ascending=False)
)

ranking.columns = ['CNES', 'Probabilidade Média de Risco']

st.dataframe(ranking.head(10))
