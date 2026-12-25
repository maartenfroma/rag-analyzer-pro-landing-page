import os
from pathlib import Path

import streamlit as st


# ============================================================
# RAG ANALYZER PRO - HOME PAGE
# FROMA DATA SOLUTIONS
# ============================================================

ASSETS_DIR = Path(__file__).resolve().parent.parent / "assets"
APP_URL = (
    os.getenv("RAG_APP_URL", "https://rag.fromadatasolutions.nl").strip()
)


def show_demo_image(filename, caption):
    image_path = ASSETS_DIR / filename

    if image_path.is_file():
        st.image(
            str(image_path),
            caption=caption,
            use_container_width=True
        )
    else:
        st.warning(f"Screenshot missing: assets/{filename}")


# ============================================================
# HERO SECTION
# ============================================================

st.caption(
    "FROMA DATA SOLUTIONS  /  AI DOCUMENT INTELLIGENCE"
)

hero_left, hero_right = st.columns(
    [1.25, 1],
    gap="large"
)

with hero_left:

    st.title(
        "Stop searching through documents. "
        "Start finding answers."
    )

    st.markdown(
        """
        RAG Analyzer Pro helps you turn complex documents
        into useful knowledge.

        Upload files, ask focused questions and explore
        AI-generated insights with retrieval-augmented
        generation (RAG).
        """
    )

    st.write(
        "**Spend less time looking for information "
        "and more time using it.**"
    )

    c1, c2 = st.columns(2)

    with c1:
        st.page_link(
            "pages/2_Features.py",
            label="Explore features →",
            use_container_width=True
        )

    with c2:
        st.page_link(
            "pages/3_Pricing.py",
            label="View pricing →",
            use_container_width=True
        )

    if APP_URL.startswith(("https://", "http://")):

        st.link_button(
            "Launch RAG Analyzer Pro ↗",
            APP_URL,
            type="primary",
            use_container_width=True
        )

    else:

        st.page_link(
            "pages/5_Contact.py",
            label="Request a demo",
            use_container_width=True
        )


with hero_right:

    with st.container(border=True):

        st.subheader(
            "From documents to decisions"
        )

        st.markdown(
            "**01**  Upload your files"
        )

        st.markdown(
            "**02**  Ask a research question"
        )

        st.markdown(
            "**03**  Retrieve relevant context"
        )

        st.markdown(
            "**04**  Review AI-generated insights"
        )

        st.divider()

        st.caption(
            "Semantic search · Deep Research · "
            "Context-aware analysis"
        )


st.write("")
st.divider()


# ============================================================
# BUSINESS VALUE / TIME SAVINGS
# ============================================================

st.caption("WHY IT MATTERS")

st.header(
    "Less manual research. More meaningful work."
)

st.write(
    "When important information is spread across reports "
    "and other files, finding and comparing it can consume "
    "valuable time. RAG Analyzer Pro brings retrieval "
    "and analysis into one workflow."
)


benefits = [

    (
        "⏱️ Save research time",
        "Find relevant passages through questions instead "
        "of reading every document from start to finish."
    ),

    (
        "🎯 Focus on essential insights",
        "Investigate business drivers, risks and trends "
        "with a question-led approach."
    ),

    (
        "📚 Work across documents",
        "Explore information from an indexed collection "
        "rather than repeatedly opening separate files."
    ),

    (
        "📤 Move insights forward",
        "Review your findings and use supported exports "
        "to prepare reports or further analysis."
    )

]


for index in range(0, len(benefits), 2):

    columns = st.columns(
        2,
        gap="large"
    )

    for column, (title, description) in zip(
        columns,
        benefits[index:index + 2]
    ):

        with column:

            with st.container(border=True):

                st.subheader(title)

                st.write(description)


st.write("")
st.divider()


# ============================================================
# REAL PRODUCT DEMONSTRATION
# ============================================================

st.caption("REAL PRODUCT SCREENSHOTS")

st.header(
    "See RAG Analyzer Pro in action"
)

st.write(
    "This example shows financial documents being uploaded "
    "and analyzed using Deep Research and Deep Analysis, "
    "followed by a structured AI response."
)


# ============================================================
# WORKFLOW WITH SCREENSHOTS
# ============================================================

steps = [

    (
        "1. Upload your documents",

        "Bring several documents into a single analysis "
        "workspace. The example shows financial reports "
        "ready for processing.",

        "upload_demo.png",

        "Document upload and workspace in RAG Analyzer Pro"
    ),

    (
        "2. Ask a complex research question",

        "Ask a question about earnings growth and risk "
        "factors. The Deep Research process retrieves "
        "context and prepares an outline.",

        "ask_load_response_demo.png",

        "Deep Research processing a financial-analysis question"
    ),

    (
        "3. Review a structured AI response",

        "Explore a generated summary of business performance "
        "and risk drivers. Check important details against "
        "the original source documents.",

        "reply_demo.png",

        "AI-generated financial summary and risk analysis"
    ),

    (
        "4. Export and use your findings",

        "Where supported, export your results for reporting, "
        "collaboration or additional analysis. Contact us "
        "for details about available formats.",

        None,

        None
    )

]


for title, description, filename, caption in steps:

    with st.expander(
        title,
        expanded=(filename is not None)
    ):

        st.write(description)

        if filename:

            show_demo_image(
                filename,
                caption
            )


st.caption(
    "Screenshots show an actual application demonstration. "
    "AI-generated responses can be incomplete or incorrect "
    "and should be verified. Time savings depend on the "
    "number and complexity of documents and the level "
    "of human review required."
)


st.write("")
st.divider()


# ============================================================
# BUSINESS USE CASES
# ============================================================

st.header(
    "Designed for document-intensive work"
)


use_cases = [

    (
        "Financial research",
        "Explore reported performance, anticipated "
        "developments and risk factors."
    ),

    (
        "Business knowledge",
        "Ask questions across policies, reference "
        "material and internal documentation."
    ),

    (
        "Report preparation",
        "Organize relevant information before drafting "
        "and validating business reports."
    )

]


columns = st.columns(
    3,
    gap="large"
)


for column, (title, description) in zip(
    columns,
    use_cases
):

    with column:

        with st.container(border=True):

            st.subheader(title)

            st.write(description)


st.write("")


# ============================================================
# FINAL CALL TO ACTION
# ============================================================

with st.container(border=True):

    st.subheader(
        "Ready to turn your documents into actionable knowledge?"
    )

    st.write(
        "Explore the features, compare plans or request "
        "a personalized demonstration."
    )

    c1, c2, c3 = st.columns(3)

    with c1:

        st.page_link(
            "pages/2_Features.py",
            label="Features",
            use_container_width=True
        )

    with c2:

        st.page_link(
            "pages/3_Pricing.py",
            label="Pricing",
            use_container_width=True
        )

    with c3:

        st.page_link(
            "pages/5_Contact.py",
            label="Request a demo",
            use_container_width=True
        )

    if APP_URL.startswith(("https://", "http://")):

        st.link_button(
            "Launch RAG Analyzer Pro ↗",
            APP_URL,
            type="primary",
            use_container_width=True
        )
