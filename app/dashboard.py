import streamlit as st
import pandas as pd
import plotly.express as px

st.title("Marchés Publics Français 2024")

df = pd.read_csv('data/processed/decp_analyse.csv')

# KPIs
col1, col2, col3 = st.columns(3)
col1.metric("Nombre de marchés", f"{len(df):,}")
col2.metric("Montant total", f"{df['montant'].sum()/1e9:.1f} Mds €")
col3.metric("Montant médian", f"{df['montant'].median():,.0f} €")

# Graphique secteurs
st.subheader("Top 10 secteurs par montant")
top = df.groupby('secteur_cpv')['montant'].sum().sort_values(ascending=False).head(10).reset_index()
top['secteur_cpv'] = top['secteur_cpv'].astype(str)
top['secteur_cpv'] = top['secteur_cpv'].astype(str)
top['montant_millions'] = top['montant'] / 1e6
fig = px.bar(top, x='secteur_cpv', y='montant_millions', 
             title="Top 10 secteurs par montant (millions €)",
             labels={'secteur_cpv': 'Code CPV', 'montant_millions': 'Montant (M€)'})
st.plotly_chart(fig)