import os
from google import genai
from dotenv import load_dotenv

load_dotenv()

# Inicializa o cliente com a sua chave
client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

print("Buscando modelos disponíveis para a sua chave...")

try:
    # Acessa a lista de modelos permitidos
    for modelo in client.models.list():
        # Filtra para mostrar apenas os que têm 'flash' ou 'pro' no nome
        if "flash" in modelo.name or "pro" in modelo.name:
             print(f"Nome para usar no código: {modelo.name}")
except Exception as e:
    print(f"Erro ao consultar a API: {e}")