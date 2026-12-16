
import streamlit as st
import hashlib

from legallens.rag_pipeline import generate_answer
from legallens.document_loader import load_document
from legallens.text_splitter import split_documents
from legallens.vector_store import create_vector_store


st.set_page_config(
    page_title="ClauseSentinel",
    page_icon="⚖️",
    layout="wide"
)

st.title("⚖️ ClauseSentinel")
st.subheader("AI-Powered Contract Intelligence")
st.caption("Analyze. Understand. Identify Risks.")

st.info(
    "Use public or sample contracts only. "
    "Retrieved contract text is sent to Groq for AI analysis."
)

uploaded_file = st.file_uploader(
    "Upload your legal contract",
    type=["pdf", "docx"]
)


# Clear vector database when document is removed
if uploaded_file is None:

    if "vector_store" in st.session_state:
        st.session_state.vector_store.delete_collection()

    for key in ["vector_store", "file_id"]:
        st.session_state.pop(key, None)


# Process uploaded document
if uploaded_file is not None:

    try:

        documents = load_document(uploaded_file)

        if documents:

            chunks = split_documents(documents)

            st.success("Document processed successfully!")

            total_text = " ".join(
                doc.page_content for doc in documents
            )

            label = (
                "Pages Extracted"
                if uploaded_file.name.lower().endswith(".pdf")
                else "Paragraphs Extracted"
            )

            # Document statistics
            col1, col2, col3, col4 = st.columns(4)

            col1.metric(label, len(documents))
            col2.metric("Total Words", len(total_text.split()))
            col3.metric("Total Characters", len(total_text))
            col4.metric("Generated Chunks", len(chunks))

            # Display extracted text
            with st.expander("View Extracted Text"):

                for doc in documents:

                    st.write(doc.metadata)
                    st.write(doc.page_content)
                    st.divider()

            # Display generated chunks
            with st.expander("View Generated Chunks"):

                for i, chunk in enumerate(chunks, start=1):

                    st.markdown(f"**Chunk {i}**")
                    st.write(chunk.metadata)
                    st.write(chunk.page_content)
                    st.divider()

            # Generate unique document ID
            file_id = hashlib.sha256(
                uploaded_file.getvalue()
                + uploaded_file.name.encode("utf-8")
            ).hexdigest()

            # Create vector database
            if st.session_state.get("file_id") != file_id:

                if "vector_store" in st.session_state:

                    st.session_state.vector_store.delete_collection()
                    del st.session_state["vector_store"]

                st.session_state.pop("file_id", None)

                with st.spinner("Generating contract embeddings..."):

                    st.session_state.vector_store = (
                        create_vector_store(chunks)
                    )

                    st.session_state.file_id = file_id

            st.success("Contract indexed successfully!")

            st.divider()

            # RAG question-answering interface
            st.header("🤖 Ask ClauseSentinel")

            query = st.text_input(
                "Ask a question about your contract",
                placeholder="What is the security deposit?"
            )

            # Generate AI answer
            if st.button("Analyze Contract", type="primary"):

                if query.strip():

                    with st.spinner("Generating AI answer..."):

                        answer, sources = generate_answer(
                            st.session_state.vector_store,
                            query.strip(),
                            k=min(5, len(chunks))
                        )

                    # Display AI-generated answer
                    st.subheader("AI Answer")

                    with st.container(border=True):
                        st.markdown(answer)

                    # Display supporting evidence
                    st.subheader("Supporting Evidence")

                    for i, source in enumerate(sources, start=1):

                        location = (
                            f"Page {source.metadata['page']}"
                            if "page" in source.metadata
                            else f"Paragraph {source.metadata.get('paragraph', 'Unknown')}"
                        )

                        with st.expander(f"Source {i} — {location}"):

                            st.write(source.page_content)
                            st.caption(str(source.metadata))

                else:

                    st.warning("Please enter a question.")

        else:

            st.warning("No readable text found.")

    except Exception as e:

        st.exception(e)


st.divider()

st.caption(
    "ClauseSentinel provides AI-generated information "
    "for educational purposes only. Not legal advice."
)
