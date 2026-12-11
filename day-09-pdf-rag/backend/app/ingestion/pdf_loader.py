from langchain_community.document_loaders import PyPDFLoader


def extract_pdf_content(file_path: str):

    loader = PyPDFLoader(file_path)

    documents = loader.load()

    extracted_pages = []

    for document in documents:

        page_number = document.metadata.get("page", 0) + 1

        page_content = document.page_content

        extracted_pages.append({
            "page_number": page_number,
            "content": page_content,
            "metadata": document.metadata
        })

    return extracted_pages