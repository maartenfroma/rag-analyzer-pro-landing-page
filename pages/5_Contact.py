import streamlit as st
 
 
# =====================================================
# CONTACT HEADER
# =====================================================
 
st.title("📬 Contact")
 
st.write(
    "Interested in RAG Analyzer Pro, AI-powered document "
    "intelligence, knowledge retrieval, or custom AI-powered "
    "business tools?"
)
 
st.subheader("Let's connect.")
 
 
# =====================================================
# ABOUT RAG ANALYZER PRO
# =====================================================
 
st.header("About RAG Analyzer Pro")
 
st.write(
    "RAG Analyzer Pro is an AI-powered document intelligence "
    "application designed to simplify document analysis, "
    "knowledge retrieval and AI-assisted research."
)
 
st.write(
    "By combining document processing, embeddings, "
    "semantic search and Large Language Models (LLMs), "
    "RAG Analyzer Pro enables users to upload documents, "
    "ask questions and receive context-aware answers "
    "based on retrieved information."
)
 
 
# =====================================================
# CONTACT INFORMATION
# =====================================================
 
st.header("Contact Information")
 
st.subheader("👤 Founder")
 
st.write("**Maarten Froma**")
st.write("Froma Data Solutions")
st.write("Castricum, Netherlands")
 
st.subheader("📧 Email")
 
st.markdown(
    "[maartenfroma@hotmail.com]"
    "(mailto:maartenfroma@hotmail.com)"
)
 
 
# =====================================================
# PROFESSIONAL PROFILES
# =====================================================
 
st.header("Professional Profiles")
 
st.write(
    "Connect with me or explore my Python, "
    "AI and software development projects."
)
 
col1, col2 = st.columns(2, gap="medium")
 
with col1:
 
    st.link_button(
        "🔗 LinkedIn Profile",
        "https://www.linkedin.com/in/maarten-froma",
        use_container_width=True
    )
 
with col2:
 
    st.link_button(
        "💻 GitHub Portfolio",
        "https://github.com/maartenfroma",
        use_container_width=True
    )
 
 
# =====================================================
# BUSINESS INQUIRIES
# =====================================================
 
st.header("Business Inquiries")
 
st.write(
    "Interested in RAG Analyzer Pro, Retrieval-Augmented "
    "Generation (RAG), AI-powered document processing, "
    "semantic search or custom business software?"
)
 
st.write("Feel free to get in touch.")
 
 
# =====================================================
# FREELANCE PROJECTS
# =====================================================
 
st.header("Available For Freelance Projects")
 
services = [
    "✅ AI Automation",
    "✅ RAG Applications",
    "✅ LLM Integration",
    "✅ Document Intelligence",
    "✅ Semantic Search",
    "✅ Embeddings & Vector Search",
    "✅ Python Development",
    "✅ Data Extraction",
    "✅ Streamlit Applications",
    "✅ PostgreSQL",
    "✅ Workflow Automation",
    "✅ Custom Business Tools"
]
 
for service in services:
    st.write(service)
 
 
# =====================================================
# FEATURE REQUESTS & FEEDBACK
# =====================================================
 
st.header("💡 Feature Requests & Feedback")
 
st.write(
    "RAG Analyzer Pro is continuously improving."
)
 
st.write(
    "Suggestions for new functionality, workflow improvements, "
    "integrations, document processing capabilities "
    "and user experience enhancements are always welcome."
)
 
st.write(
    "User feedback plays an important role in shaping future "
    "releases. If there is a feature you would like to see, "
    "let us know."
)
 
 
# =====================================================
# FINAL CONTACT SECTION
# =====================================================
 
st.header("Interested in RAG Analyzer Pro?")
 
st.write(
    "Whether you are looking for an AI-powered document "
    "intelligence solution, a custom RAG application, "
    "or a freelance developer for your project, "
    "feel free to get in touch."
)
 
st.link_button(
    "📧 Contact Maarten",
    "mailto:maartenfroma@hotmail.com",
    type="primary"
)
 
st.write("")
 
st.caption(
    "Open to freelance projects, collaborations, "
    "feature requests and SaaS partnerships "
    "for RAG Analyzer Pro."
)
