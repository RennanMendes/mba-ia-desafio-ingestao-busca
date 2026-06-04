from langchain_google_genai import ChatGoogleGenerativeAI

TEST_MODELS = [
    "gemini-1.5-flash",
    "gemini-1.5",
    "models/gemini-1.5",
    "gemini-1.5-pro",
    "gemini-1.5-mini",
]


def test_model(name):
    try:
        print(f"\n== Tentando modelo: {name} ==")
        llm = ChatGoogleGenerativeAI(model=name)
        # Uso de invoke que funciona em várias versões do cliente
        response = llm.invoke("Diga apenas 'ok'")
        # Muitas versões retornam .content no objeto de resposta
        try:
            text = response.content
        except Exception:
            text = str(response)
        print("SUCESSO. Resposta:", text)
    except Exception as e:
        print("FALHOU:", repr(e))


if __name__ == "__main__":
    for m in TEST_MODELS:
        test_model(m)

