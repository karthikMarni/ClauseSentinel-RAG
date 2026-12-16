
from pypdf import PdfReader
from docx import Document as WordDocument
from langchain_core.documents import Document


def load_document(uploaded_file):
    documents = []
    filename = uploaded_file.name
    uploaded_file.seek(0)

    if filename.lower().endswith(".pdf"):
        reader = PdfReader(uploaded_file)

        for page_number, page in enumerate(reader.pages, start=1):
            text = page.extract_text() or ""

            if text.strip():
                documents.append(
                    Document(
                        page_content=text,
                        metadata={
                            "source": filename,
                            "page": page_number
                        }
                    )
                )

    elif filename.lower().endswith(".docx"):
        doc = WordDocument(uploaded_file)

        for index, paragraph in enumerate(doc.paragraphs, start=1):
            if paragraph.text.strip():
                documents.append(
                    Document(
                        page_content=paragraph.text,
                        metadata={
                            "source": filename,
                            "paragraph": index
                        }
                    )
                )

    else:
        raise ValueError("Unsupported file format")

    return documents
