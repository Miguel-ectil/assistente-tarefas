import json
import httpx

from sqlalchemy.orm import Session
from app.schemas.tarefa import TarefaCreate, TarefaUpdate, TarefaResponse
from app.services import tarefa_service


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

def executar_ferramenta(nome: str, argumentos: dict, db: Session):
    if nome == "criar_tarefa":
        dados = TarefaCreate(**argumentos)
        tarefa = tarefa_service.criar_tarefa(db, dados)
        return TarefaResponse.model_validate(tarefa).model_dump(mode="json")

    if nome == "listar_tarefas":
        tarefas = tarefa_service.listar_tarefas(db)
        return [
            TarefaResponse.model_validate(tarefa).model_dump(mode="json")
            for tarefa in tarefas
        ]

    if nome == "concluir_tarefa":
        tarefa_id = argumentos["tarefa_id"]
        tarefa = tarefa_service.buscar_tarefa(db, tarefa_id)

        if not tarefa:
            return {"erro": "Tarefa não encontrada."}

        dados = TarefaUpdate(concluida=True)
        tarefa = tarefa_service.atualizar_tarefa(db, tarefa, dados)

        return TarefaResponse.model_validate(tarefa).model_dump(mode="json")

    return {"erro": f"Ferramenta desconhecida: {nome}"}


def conversar(mensagem: str, db: Session) -> str:
    mensagens = [
        {
            "role": "system",
            "content": (
                "Você é um assistente de tarefas. "
                "Responda sempre em português brasileiro. "
                "Seja direto e objetivo. "
                "Use as ferramentas quando o usuário solicitar "
                "criar, listar ou concluir tarefas. "
                "Nunca diga que realizou uma ação sem receber "
                "o resultado da ferramenta."
            )
        },
        {"role": "user", "content": mensagem}
    ]

    for _ in range(5):
        response = httpx.post(
            OLLAMA_URL,
            json={
                "model": MODEL,
                "messages": mensagens,
                "tools": TOOLS,
                "stream": False,
                "options": {
                    "temperature": 0.2,
                    "num_predict": 512
                }
            },
            timeout=httpx.Timeout(300, connect=10)
        )

        response.raise_for_status()
        resultado = response.json()
        resposta_modelo = resultado["message"]

        chamadas = resposta_modelo.get("tool_calls", [])

        if not chamadas:
            return resposta_modelo.get("content", "")

        mensagens.append(resposta_modelo)

        for chamada in chamadas:
            funcao = chamada["function"]
            nome = funcao["name"]
            argumentos = funcao.get("arguments", {})

            try:
                resultado_ferramenta = executar_ferramenta(
                    nome, argumentos, db
                )
            except (ValueError, KeyError) as erro:
                resultado_ferramenta = {"erro": str(erro)}

            mensagens.append({
                "role": "tool",
                "content": json.dumps(
                    resultado_ferramenta,
                    ensure_ascii=False
                )
            })

    return "Não consegui concluir a solicitação. Tente novamente."