# Desafio MBA Engenharia de Software com IA - Full Cycle

Sistema de Ingestão e Busca em Documentos PDF com IA Generativa

## 📋 Descrição do Projeto

Este projeto implementa um sistema completo de **Retrieval-Augmented Generation (RAG)** que permite:

- **Ingestão** de documentos PDF em um banco de dados vetorial
- **Busca semântica** de conteúdo usando embeddings de IA
- **Chat inteligente** que responde perguntas com base no documento ingerido

### Tecnologias Utilizadas

- **Python 3.10+**
- **LangChain**: Framework para aplicações com IA
- **Google Generative AI (Gemini)**: Embeddings e modelo de linguagem
- **PostgreSQL + pgvector**: Banco de dados vetorial
- **Docker**: Orquestração de serviços
- **asyncpg**: Driver assíncrono para PostgreSQL

## 🚀 Configuração Inicial

### 1. Pré-requisitos

- Python 3.10 ou superior
- Docker e Docker Compose instalados
- Chave de API do Google Generative AI
- Git (opcional)

### 2. Clonar/Preparar o Projeto

```bash
cd mba-ia-desafio-ingestao-busca
```

### 3. Configurar Variáveis de Ambiente

Crie um arquivo `.env` na raiz do projeto com as seguintes variáveis:

```env
# Google Generative AI
GOOGLE_API_KEY=sua_chave_de_api_google_aqui
GOOGLE_EMBEDDING_MODEL=models/gemini-embedding-2

# Banco de Dados
DATABASE_URL=postgresql+psycopg://postgres:postgres@localhost:5432/rag
PG_VECTOR_COLLECTION_NAME=documents

# Caminho do PDF
PDF_PATH=./document.pdf
```

**Como obter a chave da API do Google:**
1. Acesse [Google AI Studio](https://aistudio.google.com)
2. Clique em "Get API Key"
3. Crie uma nova chave de API
4. Copie-a e cole no arquivo `.env`

## 💻 Executar o Projeto

### Passo 1: Criar e Ativar o Ambiente Virtual

**No Windows (PowerShell):**
```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
```

**No Windows (CMD):**
```cmd
python -m venv venv
venv\Scripts\activate.bat
```

**No macOS/Linux:**
```bash
python3 -m venv venv
source venv/bin/activate
```

### Passo 2: Instalar Dependências

Com o ambiente virtual ativado:

```bash
pip install -r requirements.txt
```

### Passo 3: Subir o Banco de Dados

```bash
docker compose up -d
```

Este comando irá:
- Criar um container PostgreSQL 17 com suporte a vetores (pgvector)
- Criar uma extensão `vector` no banco de dados
- Expor o banco na porta 5432

Para verificar o status:
```bash
docker compose ps
```

Para visualizar logs:
```bash
docker compose logs -f postgres
```

### Passo 4: Executar a Ingestão do PDF

```bash
python src/ingest.py
```

Este script irá:
1. Ler o arquivo PDF especificado em `PDF_PATH`
2. Dividir o documento em chunks de 1000 caracteres com sobreposição de 150 caracteres
3. Gerar embeddings usando Google Generative AI
4. Armazenar os chunks no banco PostgreSQL com seus vetores

**Saída esperada:**
```
Aplicação iniciada
Iniciando ingestão de X blocos...
Processando lote 0 a 10...
Processando lote 10 a 20...
...
Ingestão concluída com sucesso!
```

### Passo 5: Executar o Chat

```bash
python src/chat.py
```

Este script irá:
1. Fazer uma busca vetorial por documentos relevantes 
2. Recuperar os 3 documentos mais relevantes
3. Enviar o contexto e a pergunta para o modelo Gemini
4. Exibir a resposta com base apenas no conteúdo do PDF

**Saída esperada:**
```
==================================================
Documento 1 (score: 0.XXXX) - fonte: ./document.pdf page: X
[Conteúdo do documento...]

==================================================
RESPOSTA DA LLM:
==================================================
[Resposta gerada pela IA]
```

## 📦 Estrutura do Projeto

```
mba-ia-desafio-ingestao-busca/
├── docker-compose.yml          # Configuração do PostgreSQL
├── requirements.txt             # Dependências Python
├── .env                         # Variáveis de ambiente (criar)
├── document.pdf                 # Documento a ser ingerido
├── README.md                    # Este arquivo
└── src/
    ├── ingest.py               # Script de ingestão do PDF
    ├── chat.py                 # Interface de chat
    └── search.py               # Funções de busca e prompt
```

## 🔧 Solução de Problemas

### Erro: "Environment variable GOOGLE_API_KEY is not set"

**Solução:** Certifique-se de que o arquivo `.env` está criado e contém a chave de API do Google.

### Erro: "Could not connect to database"

**Solução:** 
1. Verifique se o Docker está rodando: `docker ps`
2. Reinicie os containers: `docker compose restart`
3. Verifique a porta 5432: `docker compose ps`

### Erro: "Database 'rag' does not exist"

**Solução:** Aguarde alguns segundos após executar `docker compose up -d` e tente novamente. O banco demora alguns momentos para inicializar.

### Erro: "FileNotFoundError: document.pdf"

**Solução:** Certifique-se de que:
1. O arquivo PDF está no diretório raiz do projeto
2. O caminho em `PDF_PATH` no `.env` está correto
3. O arquivo não está corrompido

### Timeout no Google API

**Solução:** A ingestão foi implementada com lotes de 10 documentos e pausa de 5 segundos entre eles para respeitar os limites de taxa (RPM) da API.

## 📝 Dicas de Uso

```

### Aumentar/Diminuir Similaridade

Altere o parâmetro `k` em `src/chat.py`:
```python
results = store.similarity_search_with_score(query, k=5)  # Busca 5 documentos em vez de 3
```

### Limpar o Banco de Dados

Para remover todos os dados e reiniciar:
```bash
docker compose down -v
docker compose up -d
```

## ✅ Checklist de Execução

- [ ] Python 3.10+ instalado
- [ ] Docker e Docker Compose instalados
- [ ] Chave da API do Google obtida
- [ ] Arquivo `.env` criado com as configurações
- [ ] `docker compose up -d` executado com sucesso
- [ ] `pip install -r requirements.txt` completado
- [ ] `python src/ingest.py` executado com sucesso
- [ ] `python src/chat.py` respondeu corretamente

## 📚 Referências

- [MBA Engenharia de software com IA](https://ia.fullcycle.com.br/mba-ia/)
- [LangChain Documentation](https://python.langchain.com/)
- [Google Generative AI](https://ai.google.dev/)
- [pgvector Documentation](https://github.com/pgvector/pgvector)
- [Docker Documentation](https://docs.docker.com/)
