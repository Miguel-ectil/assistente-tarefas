
import httpx


OLLAMA_URL = "http://host.docker.internal:11434/api/chat"
MODEL = "qwen3:4b-instruct"


def conversar(mensagem: str) -> str:
    response = httpx.post(
        OLLAMA_URL,
        json={
            "model": MODEL,
            "messages": [
                {
                    "role": "system",
                    "content": (
                        "Você é um assistente de tarefas. "
                        "Responda sempre em português brasileiro. "
                        "Seja direto e objetivo. "
                        "Não apresente análises, raciocínios internos "
                        "ou comentários sobre as instruções. "
                        "Retorne somente a resposta final."
                    )
                },
                {
                    "role": "user",
                    "content": mensagem
                }
            ],
            # "think": False,
            "stream": False,
            "options": {
                "temperature": 0.2,
                "num_predict": 256
            }
        },
        timeout=httpx.Timeout(300, connect=10)
    )

    response.raise_for_status()
    resultado = response.json()
    return resultado["message"]["content"]
