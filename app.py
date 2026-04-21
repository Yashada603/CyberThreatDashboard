import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
from data_fetcher import fetch_threat_data

st.set_page_config(page_title="Cyber Threat Intelligence Dashboard", layout="wide")

st.title("🔐 Cyber Threat Intelligence Dashboard")


df = fetch_threat_data()

st.subheader("📊 Raw Threat Data")
st.dataframe(df)

st.subheader("📈 Threat Type Distribution")
threat_counts = df["Threat Type"].value_counts()

fig1, ax1 = plt.subplots()
ax1.pie(threat_counts, labels=threat_counts.index, autopct='%1.1f%%')
st.pyplot(fig1)

st.subheader("⚠️ Severity Analysis")

fig2, ax2 = plt.subplots()
df.groupby("Threat Type")["Severity"].mean().plot(kind="bar", ax=ax2)
st.pyplot(fig2)

st.subheader("🌍 Attacks by Country")
country_counts = df["Country"].value_counts()

fig3, ax3 = plt.subplots()
country_counts.plot(kind="bar", ax=ax3)
st.pyplot(fig3)