import streamlit as st
st.markdown('<div class="hero-tag">QUESTIONS & ANSWERS</div>',unsafe_allow_html=True)
st.title("Frequently asked questions")
st.markdown('<p class="lead">The essentials about how RAG Analyzer Pro works, what to expect, and how subscriptions will operate.</p>',unsafe_allow_html=True)
faqs=[
 ("What is RAG Analyzer Pro?","A document intelligence application built around retrieval-augmented generation (RAG). It helps users explore uploaded information through semantic search and context-informed AI responses."),
 ("What does RAG mean?","Retrieval-augmented generation: before producing an answer, the system looks up relevant material in an indexed collection and gives that content to the language model as context."),
 ("Which file types can I upload?","The platform is designed for PDFs and common office documents. Audio/video support depends on configured processors. Ask for confirmation of your exact format and size requirements."),
 ("Can it answer questions about several documents?","The design supports searching indexed content. Quality depends on document preparation, indexing setup and the relevance of retrieved passages."),
 ("Does the AI always provide correct answers?","No. AI output can be incomplete or incorrect. Important conclusions should be checked against the underlying documents."),
 ("What counts as a document or AI question?","Proposed billing units: one successfully processed upload counts as a document, and one submitted RAG question counts as a question. Exact counting rules must be implemented and published before launch."),
 ("Can I change or cancel my subscription?","Subscriptions will use the applicable Stripe checkout and billing process. Self-service plan changes and cancellation options will be confirmed when the customer portal and backend are connected."),
 ("Are uploads protected?","Security depends on the actual hosting configuration, permissions, retention settings and model provider. Request details before uploading sensitive data."),
 ("What happens if I reach my monthly allowance?","The proposed paid tiers have usage caps. Enforcement, renewal dates and upgrade behavior must be activated in the application before public sales."),
 ("Can I request a demo or custom deployment?","Yes. Use the Contact page to discuss workflows, deployment needs and a tailored pilot."),
]
for q,a in faqs:
    with st.expander(q): st.write(a)
st.divider()
st.subheader("Still have questions?")
st.page_link("pages/5_Contact.py",label="Get in touch →")
