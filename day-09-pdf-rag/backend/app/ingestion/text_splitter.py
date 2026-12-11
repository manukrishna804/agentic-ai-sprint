from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_core.documents import Document


def split_documents(pages, document_id, filename):

    # Initialize text splitter

    splitter = RecursiveCharacterTextSplitter(
        chunk_size=500,
        chunk_overlap=100,
        separators=["\n\n", "\n", " ", ""]
    )

    documents = []

    # Convert extracted pages into LangChain Documents

    for page in pages:

        doc = Document(
            page_content=page["content"],
            metadata={
                "page_number": page["page_number"],
                "document_id": document_id,
                "filename": filename
            }
        )

        documents.append(doc)

    # Split documents into chunks

    chunks = splitter.split_documents(documents)

    # Assign unique chunk IDs

    for index, chunk in enumerate(chunks):

        chunk.metadata["chunk_id"] = f"{document_id}_{index}"

    return chunks