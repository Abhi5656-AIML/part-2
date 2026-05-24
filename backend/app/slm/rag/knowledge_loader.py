import os
from pypdf import PdfReader
from pypdf.errors import PdfStreamError


class KnowledgeLoader:

    @staticmethod
    def load_pdfs(directory):

        documents = []

        for filename in os.listdir(directory):

            if filename.endswith(".pdf"):

                path = os.path.join(
                    directory,
                    filename
                )

                try:
                    reader = PdfReader(path)

                    text = ""

                    for page in reader.pages:

                        extracted = (
                            page.extract_text()
                        )

                        if extracted:
                            text += extracted

                    documents.append({

                        "source": filename,

                        "content": text
                    })
                except (PdfStreamError, Exception) as e:
                    print(f"Warning: Skipping {filename} - {type(e).__name__}: {str(e)}")
                    continue

        return documents
