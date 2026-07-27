import os
from google import genai
from dotenv import load_dotenv

load_dotenv()
client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

def analisar_email(remetente, assunto, corpo):
    # Cortamos para 800 caracteres. Suficiente para saber se é importante ou não.
    corpo_truncado = corpo[:800] 

    prompt = f"""
    Resuma o e-mail abaixo em apenas UMA frase curta e direta. 
    Classifique como [IMPORTANTE] (ex: propostas, contas, pessoas reais, trabalho) ou [DESCARTÁVEL] (ex: spam não filtrado, avisos genéricos).

    De: {remetente}
    Assunto: {assunto}
    Texto: {corpo_truncado}

    Formato da sua resposta EXATAMENTE assim:
    CLASSIFICAÇÃO - Resumo do que se trata.
    """

    try:
        response = client.models.generate_content(
            model='gemini-2.5-flash',
            contents=prompt
        )
        return response.text.strip()
    except Exception as e:
        return f"Erro na IA: {e}"