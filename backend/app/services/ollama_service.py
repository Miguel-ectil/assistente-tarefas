
import httpx


OLLAMA_URL = "http://host.docker.internal:11434/api/chat"
MODEL = "qwen3:4b-instruct"


TOOLS = [
    {
        "type": "function",
        "function": {
            "name": "criar_tarefa",
            "description": "Cria uma nova tarefa.",
            "parameters": {
                "type": "object",
                "properties": {
                    "titulo": {
                        "type": "string",
                        "description": "Título da tarefa."
                    },
                    "descricao": {
                        "type": "string",
                        "description": "Descrição da tarefa."
                    },
                    "prioridade": {
                        "type": "string",
                        "enum": ["baixa", "media", "alta"]
                    },
                    "categoria": {
                        "type": "string",
                        "description": "Categoria da tarefa."
                    }
                },
                "required": ["titulo"]
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "listar_tarefas",
            "description": "Lista as tarefas cadastradas.",
            "parameters": {
                "type": "object",
                "properties": {},
                "required": []
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "concluir_tarefa",
            "description": "Marca uma tarefa existente como concluída.",
            "parameters": {
                "type": "object",
                "properties": {
                    "tarefa_id": {
                        "type": "integer",
                        "description": "ID da tarefa que será concluída."
                    }
                },
                "required": ["tarefa_id"]
            }
        }
    }
]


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
            "tools": TOOLS,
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

    mensagem = resultado["message"]
    chamadas = mensagem.get("tool_calls", [])
    if chamadas:
        return f"Ferramentas solicitadas: {chamadas}"

    return mensagem.get("content", "")
