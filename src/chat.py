import os
from dotenv import load_dotenv

from langchain_google_genai import GoogleGenerativeAIEmbeddings
from langchain_postgres import PGVector
from search import search_prompt, answer_from_memories

def main():
    load_dotenv()
    for k in ("GOOGLE_EMBEDDING_MODEL", "DATABASE_URL", "PG_VECTOR_COLLECTION_NAME"):
        if not os.getenv(k):
            raise RuntimeError(f"Environment variable {k} is not set")

    # Solicitar pergunta do usuário
    user_question = input("Digite sua pergunta: ").strip()


    if not user_question:
        print("Erro: Você deve digitar uma pergunta.")
        return

    # Use a pergunta do usuário como consulta para a busca vetorial
    query = user_question

    embeddings = GoogleGenerativeAIEmbeddings(model=os.getenv("GOOGLE_EMBEDDING_MODEL", "models/gemini-embedding-2"))

    store = PGVector(
        embeddings=embeddings,
        collection_name=os.getenv("PG_VECTOR_COLLECTION_NAME"),
        connection=os.getenv("DATABASE_URL"),
        use_jsonb=True,
    )

    results = store.similarity_search_with_score(query, k=3)

    # Montar contexto a partir dos documentos retornados (memórias)
    top_texts = []
    for i, (doc, score) in enumerate(results, start=1):
        text = doc.page_content.strip()
        top_texts.append(text)
        print("=" * 50)
        print(f"Documento {i} (score: {score:.4f}) - fonte: {doc.metadata.get('source')} page: {doc.metadata.get('page')}")
        print(text[:1000])

    contexto = "\n\n---\n\n".join(top_texts)

    # Preencher o template com o contexto recuperado e a pergunta do usuário
    final_prompt = search_prompt(user_question).format(contexto=contexto)

    # Invocar a LLM para obter a resposta
    print("\n" + "=" * 50)
    print("RESPOSTA DA LLM:")
    print("=" * 50)
    response = answer_from_memories(final_prompt)
    print(response)


if __name__ == "__main__":
    main()