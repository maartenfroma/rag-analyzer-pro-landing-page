import streamlit as st
st.markdown('<div class="hero-tag">PLATFORM CAPABILITIES</div>',unsafe_allow_html=True)
st.title("An intelligent layer over your information")
st.markdown('<p class="lead">From ingestion and indexing to retrieval, AI-assisted analysis, and export. One coherent workflow built around understanding your content.</p>',unsafe_allow_html=True)
features=[
 ("📥 Document ingestion","Upload and process business files using format-specific handlers. Intended use includes PDFs, Word documents, spreadsheets and presentations, depending on the enabled processors."),
 ("🎙️ Media processing","Audio/video workflows can support spoken-content analysis where transcription and format handlers are configured."),
 ("🧠 Embeddings and vector search","Transform text into vectors and search for semantically related passages across your indexed content."),
 ("💬 Context-aware Q&A","Ask natural-language questions and generate responses informed by the most relevant retrieved document sections."),
 ("🔍 Reviewable analysis","Inspect retrieved context and assess AI output before relying on it for important decisions."),
 ("📤 Results and reporting","Use available report and export functions to carry findings into your next workflow."),
]
for start in range(0,len(features),2):
    cols=st.columns(2,gap="large")
    for col,(title,body) in zip(cols, features[start:start+2]):
        with col:
            with st.container(border=True): st.subheader(title);st.write(body)
st.divider()
st.header("Made for practical business scenarios")
a,b,c=st.columns(3)
for col,title,body in [(a,"Policy & knowledge bases","Find relevant details faster across handbooks and internal guides."),(b,"Research & due diligence","Ask targeted questions across lengthy source material."),(c,"Document exploration","Uncover themes and prepare summaries from large collections.")]:
    with col:
        st.subheader(title);st.write(body)
st.info("Availability of individual file types, models, and exports depends on the version deployed. Contact us to confirm requirements before purchase.")
st.page_link("pages/3_Pricing.py",label="Compare plans →")
