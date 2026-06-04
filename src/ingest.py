import os
import time
from pathlib import Path
from dotenv import load_dotenv

from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_google_genai import GoogleGenerativeAIEmbeddings
from langchain_core.documents import Document
from langchain_postgres import PGVector

load_dotenv()

PDF_PATH = os.getenv("PDF_PATH")

def ingest_pdf():
    load_dotenv()
    for k in ("GOOGLE_API_KEY", "DATABASE_URL", "PG_VECTOR_COLLECTION_NAME"):
        if not os.getenv(k):
            raise RuntimeError(f"Environment variable {k} is not set")

    # Path to document.pdf is in the root of the project (parent of src/)
    pdf_path = os.getenv("PDF_PATH")

    docs = PyPDFLoader(str(pdf_path)).load()

    splits = RecursiveCharacterTextSplitter(
        chunk_size=1000,
        chunk_overlap=150, add_start_index=False).split_documents(docs)
    if not splits:
        raise SystemExit(0)

    enriched = [
        Document(
            page_content=d.page_content,
            metadata={k: v for k, v in d.metadata.items() if v not in ("", None)}
        )
        for d in splits
    ]

    ids = [f"doc-{i}" for i in range(len(enriched))]

    embeddings = GoogleGenerativeAIEmbeddings(model=os.getenv("GOOGLE_EMBEDDING_MODEL", "models/gemini-embedding-2"))

    store = PGVector(
        embeddings=embeddings,
        collection_name=os.getenv("PG_VECTOR_COLLECTION_NAME"),
        connection=os.getenv("DATABASE_URL"),
        use_jsonb=True,
    )

    # Inserir em lotes com pausas para respeitar o limite de RPM
    batch_size = 10  # Envia 10 blocos por vez

    print(f"Iniciando ingestão de {len(enriched)} blocos...")

    for i in range(0, len(enriched), batch_size):
        batch_docs = enriched[i: i + batch_size]
        batch_ids = ids[i: i + batch_size]

        print(f"Processando lote {i} a {i + len(batch_docs)}...")
        store.add_documents(documents=batch_docs, ids=batch_ids)

        # Pausa de 5 segundos entre lotes para não estourar as 15 requisições por minuto
        time.sleep(5)

    print("Ingestão concluída com sucesso!")


if __name__ == "__main__":
    print("Aplicação iniciada")
    ingest_pdf()