import streamlit as st

st.set_page_config(
    page_title="RAG Analyzer Pro | Froma Data Solutions",
    page_icon="🧠",
    layout="wide",
    initial_sidebar_state="collapsed"
)

pages = [
    st.Page("pages/1_Home.py", title="Home", default=True),
    st.Page("pages/2_Features.py", title="Features"),
    st.Page("pages/3_Pricing.py", title="Pricing"),
    st.Page("pages/4_FAQ.py", title="FAQ"),
    st.Page("pages/5_Contact.py", title="Contact"),
]

pg = st.navigation(pages, position="top")
pg.run()