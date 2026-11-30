"""
Home page of my Streamlit data visualization portfolio.
Run from this folder with:  streamlit run Home.py
The pages/ folder adds the Bio, the Exoplanet project pages, and class labs.
"""
import streamlit as st
from utils import load_data, sidebar_brand, source_caption

# 1. PAGE CONFIG (must be the first Streamlit command)
st.set_page_config(page_title="Corbin Hovasse | Data Visualization Portfolio",
                   page_icon="📊", layout="wide")

# 2. DATA (cached in utils.load_data)
df = load_data()

# 3. HEADER / BRANDING
st.title("📊 Corbin Hovasse")
st.subheader("Data Visualization Portfolio")
st.markdown("Data Science & Machine Learning student at MSU Denver · "
            "[LinkedIn](https://www.linkedin.com/in/corbin-h-923318107/) · "
            "[GitHub](https://github.com/corbinhovasse-prog) · "
            "[Website](https://corbinhovasse-prog.github.io/)")

with st.container(border=True):
    st.markdown("**📄 About me**")
    st.caption("Who I am, my tools, and my visualization philosophy.")
    st.page_link("pages/1_Bio.py", label="Open Bio")

# 4. FEATURED PROJECT: EXOPLANETS
st.divider()
st.markdown("### 🪐 Featured Project: Exploring Exoplanets")
st.markdown(
    "More than 6,000 planets have been confirmed outside our solar system. This project explores "
    "NASA's catalog of those planets: **how they were found, when, and what they are like**, "
    "and how the way we search shapes what we find."
)

c1, c2, c3, c4 = st.columns(4)
c1.metric("Confirmed planets", f"{len(df):,}")
c2.metric("Host stars", f"{df['host_star'].nunique():,}")
c3.metric("Discovery years", f"{df['year'].min()}–{df['year'].max()}")
c4.metric("Discovery methods", df["method_detail"].nunique())

a, b, c = st.columns(3)
with a:
    with st.container(border=True):
        st.markdown("**📊 EDA Gallery**")
        st.caption("Four chart types, each with a guide and observations.")
        st.page_link("pages/2_EDA_Gallery.py", label="Open Gallery")
with b:
    with st.container(border=True):
        st.markdown("**📈 Dashboard**")
        st.caption("Filter the catalog and watch the KPIs and charts update.")
        st.page_link("pages/3_Dashboard.py", label="Open Dashboard")
with c:
    with st.container(border=True):
        st.markdown("**🧭 Future Work**")
        st.caption("Next steps and what changed from my prototype.")
        st.page_link("pages/4_Future_Work.py", label="Open Future Work")

# 5. CLASS LABS
st.divider()
st.markdown("### 🧪 Class Labs")
lab1, lab2, lab3 = st.columns(3)
with lab1:
    with st.container(border=True):
        st.markdown("**🕸️ Lab 6.1: Network Analysis**")
        st.caption("Friendship network: centrality, communities, and the most influential person.")
        st.page_link("pages/5_Lab_6_1_Network_Analysis.py", label="Open Lab 6.1")

st.write("")
source_caption()
sidebar_brand()