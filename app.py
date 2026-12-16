
import streamlit as st
from legallens.document_loader import load_document

st.set_page_config(
    page_title="LegalLens",
    page_icon="⚖️",
    layout="wide"
)

st.title("⚖️ LegalLens")
st.subheader("AI-Powered Contract Risk Analyzer")

uploaded_file = st.file_uploader(
    "Upload your legal contract",
    type=["pdf", "docx"]
)

if uploaded_file is not None:
    try:
        documents = load_document(uploaded_file)

        if documents:
            st.success("Document extracted successfully!")

            col1, col2 = st.columns(2)

            col1.metric("Document sections", len(documents))
            col2.metric(
                "Total characters",
                sum(len(doc.page_content) for doc in documents)
            )

            with st.expander("View extracted text"):
                for doc in documents:
                    st.write(doc.metadata)
                    st.write(doc.page_content)
                    st.divider()
        else:
            st.warning("No readable text found.")

    except Exception as e:
        st.error(f"Error: {e}")

st.caption("For informational purposes only. Not legal advice.")
