import os
from dotenv import load_dotenv
import streamlit as st

# Laad .env lokaal in VS Code; op Hetzner (Docker/systemd) blijven
# de bestaande environment variables gewoon intact (override=False).
load_dotenv()

def get_stripe_links(plan: str, default_link: str = "") -> str:
    
    try:
        env_links=os.getenv(plan)
        
        if env_links:
            return env_links
        secret_links=st.secrets(plan)
        
        return secret_links if secret_links else default_link
    
    except Exception as e:
        return default_link
    
    
# ============================================================
# RAG ANALYZER PRO - PRICING PAGE
# FROMA DATA SOLUTIONS
# ============================================================

st.caption("FROMA DATA SOLUTIONS  /  SIMPLE, TRANSPARENT PRICING")
st.title("Choose the plan that fits your workflow")
st.write(
    "Start small and upgrade as your document intelligence needs grow. "
    "No hidden fees—clear monthly usage limits and flexible monthly billing."
)

# Stripe payment links (eerst uit .env, anders de opgegeven live links)
STARTER_LINK = get_stripe_links(
    "STRIPE_LINK_STARTER",
    "https://buy.stripe.com/4gM00d5IJ2mEbFWcOJ8EM0c",
).strip()
PRO_LINK = get_stripe_links(
    "STRIPE_LINK_PRO",
    "https://buy.stripe.com/bJebIV1stbXe39qeWR8EM0d",
).strip()
BUSINESS_LINK = get_stripe_links(
    "STRIPE_LINK_BUSINESS",
    "https://buy.stripe.com/6oU8wJdbbgdu11i01X8EM0e",
).strip()

st.write("")

col1, col2, col3 = st.columns(3, gap="large")

# ============================================================
# STARTER
# ============================================================
with col1:
    with st.container(border=True):
        st.subheader("Starter")
        st.markdown(
            "## €19 <span style='font-size:1rem;color:gray;'>/ month</span>",
            unsafe_allow_html=True,
        )
        st.caption("Billed monthly · Cancel anytime")
        st.write("For individuals getting started with AI document search.")
        st.divider()
        st.markdown(
            """
            - **25** documents / month
            - **150** AI questions / month
            - Semantic vector search
            - PDF & Office document support
            - Email support
            """
        )
        st.write("")
        st.link_button("Get Starter →", STARTER_LINK, use_container_width=True)

# ============================================================
# PRO
# ============================================================
with col2:
    with st.container(border=True):
        st.subheader("Pro ⭐")
        st.markdown(
            "## €49 <span style='font-size:1rem;color:gray;'>/ month</span>",
            unsafe_allow_html=True,
        )
        st.caption("Billed monthly · Cancel anytime")
        st.write("For power users, analysts and document-intensive research.")
        st.divider()
        st.markdown(
            """
            - **150** documents / month
            - **1,000** AI questions / month
            - Deep Research & Deep Analysis
            - Exportable summaries & reports
            - Priority email support
            """
        )
        st.write("")
        st.link_button(
            "Get Pro →",
            PRO_LINK,
            type="primary",
            use_container_width=True,
        )

# ============================================================
# BUSINESS
# ============================================================
with col3:
    with st.container(border=True):
        st.subheader("Business")
        st.markdown(
            "## €129 <span style='font-size:1rem;color:gray;'>/ month</span>",
            unsafe_allow_html=True,
        )
        st.caption("Billed monthly · Cancel anytime")
        st.write("For teams and organizations with higher document volumes.")
        st.divider()
        st.markdown(
            """
            - **500** documents / month
            - **4,000** AI questions / month
            - Audio & video transcription workflows
            - Priority developer support
            - Custom integrations on request
            """
        )
        st.write("")
        st.link_button(
            "Get Business →",
            BUSINESS_LINK,
            use_container_width=True,
        )

st.write("")
st.divider()

# ============================================================
# NOTES & LINKS
# ============================================================
st.info(
    "Prices exclude VAT (btw) where applicable. "
    "Need custom deployment, higher limits, or a short demo with your own documents? "
    "Get in touch via the Contact page."
)

c1, c2, c3 = st.columns(3)
with c1:
    st.page_link("pages/2_Features.py", label="Explore features →", use_container_width=True)
with c2:
    st.page_link("pages/4_FAQ.py", label="Read the FAQ →", use_container_width=True)
with c3:
    st.page_link("pages/5_Contact.py", label="Request a demo →", use_container_width=True)