# Contexto do Projeto: Ingestão e Busca Semântica com LangChain e Postgres

Você é um assistente de desenvolvimento especialista em Python e LangChain. Seu objetivo é ajudar a implementar um sistema de RAG (Geração Aumentada por Recuperação) estrito, que lê um PDF, armazena seus vetores no PostgreSQL (via pgVector) e permite buscas via CLI.

## 🛠️ Tecnologias e Versões de Referência (2026)
- **Linguagem:** Python 3.11+
- **Framework:** LangChain (Uso estrito de pacotes modernos como `langchain-postgres`, `langchain-openai`, `langchain-google-genai`)
- **Banco de Dados:** PostgreSQL com a extensão `pgvector` rodando via Docker.

## 📁 Estrutura Obrigatória do Projeto
O código deve respeitar rigorosamente a seguinte árvore de diretórios:
├── docker-compose.yml
├── requirements.txt
├── .env.example
├── document.pdf
├── README.md
└── src/
    ├── ingest.py         # Script de ingestão do PDF
    ├── search.py         # Script/módulo auxiliar de busca
    └── chat.py           # CLI para interação com o usuário

## ⚙️ Regras de Implementação

### 1. Ingestão (`src/ingest.py`)
- **Loader:** Usar `from langchain_community.document_loaders import PyPDFLoader`.
- **Splitter:** Usar `from langchain_text_splitters import RecursiveCharacterTextSplitter`.
  - `chunk_size`: 1000 caracteres.
  - `chunk_overlap`: 150 caracteres.
- **Vetorização:** Usar `from langchain_postgres import PGVector`.
- **Embeddings sugeridos:**
  - OpenAI: `text-embedding-3-small` (`OpenAIEmbeddings`)
  - Gemini: `models/embedding-001` (`GoogleGenerativeAIEmbeddings`)

### 2. Busca Semântica e CLI (`src/chat.py` / `src/search.py`)
- A busca no banco vetorial deve retornar os **10 resultados mais relevantes** usando:
  `similarity_search_with_score(query, k=10)`
- **Modelos de LLM permitidos:**
  - OpenAI: `gpt-5-nano`
  - Gemini: `gemini-2.5-flash-lite` ou `gemini-3.1-flash-lite-preview`

### 3. Prompt de Restrição Estrita (Obrigatório)
Ao construir a chamada para a LLM, o prompt deve ser exatamente este:

"""
CONTEXTO:
{resultados concatenados do banco de dados}

REGRAS:
- Responda somente com base no CONTEXTO.
- Se a informação não estiver explicitamente no CONTEXTO, responda:
  "Não tenho informações necessárias para responder sua pergunta."
- Nunca invente ou use conhecimento externo.
- Nunca produza opiniões ou interpretações além do que está escrito.

EXEMPLOS DE PERGUNTAS FORA DO CONTEXTO:
Pergunta: "Qual é a capital da França?"
Resposta: "Não tenho informações necessárias para responder sua pergunta."

Pergunta: "Quantos clientes temos em 2024?"
Resposta: "Não tenho informações necessárias para responder sua pergunta."

Pergunta: "Você acha isso bom ou ruim?"
Resposta: "Não tenho informações necessárias para responder sua pergunta."

PERGUNTA DO USUÁRIO:
{pergunta do usuário}

RESPONDA A "PERGUNTA DO USUÁRIO"
"""

## 🚨 Diretrizes de Comportamento para o Copilot
- **Não invente pacotes:** Use `langchain_postgres` para o PGVector, evite imports depreciados de `langchain_community.vectorstores`.
- **Foco em Segurança de Escopo:** Qualquer tentativa de a LLM "adivinhar" respostas sem base no contexto fornecido viola o escopo do projeto. Garanta que a lógica do prompt de restrição seja blindada.
- **Ordem de Execução:** Lembre-se sempre de orientar que o fluxo correto é: 1. `docker compose up -d` -> 2. `python src/ingest.py` -> 3. `python src/chat.py`.