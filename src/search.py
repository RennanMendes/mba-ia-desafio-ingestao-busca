from langchain_google_genai import ChatGoogleGenerativeAI
from dotenv import load_dotenv
import os


PROMPT_TEMPLATE = """
CONTEXTO:
{contexto}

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
{pergunta}

RESPONDA A "PERGUNTA DO USUÁRIO"
"""

def search_prompt(question=None):
    """Retorna o template de prompt. Se `question` for fornecida, insere no template e deixa
    o campo {contexto} para ser preenchido depois.
    """
    if question is None:
        return PROMPT_TEMPLATE

    prompt = PROMPT_TEMPLATE.format(contexto="{contexto}", pergunta=question)
    return prompt


def answer_from_memories(prompt):
    """Invoca a LLM para processar o prompt com o contexto e retorna a resposta."""
    load_dotenv()

    google_api_key = os.getenv("GOOGLE_API_KEY")

    # Use the model identifier expected by the Google GenAI API.
    # Try the 'models/' prefix which many clients require.
    llm = ChatGoogleGenerativeAI(
        model="gemini-2.5-flash",
        google_api_key=google_api_key,
        temperature=0.0
    )

    # Invocar a LLM com o prompt completo
    response = llm.invoke(prompt)

    # Retornar o conteúdo da resposta
    return response.content


