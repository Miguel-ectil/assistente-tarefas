
# 🤖 Assistente de Tarefas com IA

Assistente inteligente para gerenciamento de tarefas utilizando **Python, FastAPI, SQLite e um modelo de linguagem local executado pelo Ollama**.

O projeto permite gerenciar tarefas por meio de uma API REST e utilizar linguagem natural para solicitar operações ao assistente.

## 🚀 Tecnologias

| Tecnologia | Descrição |
|---|---|
| Python 3.12 | Linguagem principal |
| FastAPI | Construção da API REST |
| SQLAlchemy | ORM e comunicação com o banco de dados |
| SQLite | Persistência dos dados |
| Pydantic | Validação e estruturação dos dados |
| Ollama | Execução local do modelo de IA |
| Qwen3 4B Instruct | Modelo de linguagem utilizado pelo assistente |
| Docker | Ambiente de execução do backend |
| Pytest | Testes automatizados |

## ✨ Funcionalidades implementadas

### 📋 Gerenciamento de tarefas

- Criar tarefas.
- Listar tarefas.
- Consultar tarefa por ID.
- Atualizar tarefas.
- Excluir tarefas.
- Definir prioridade e categoria.
- Marcar tarefas como concluídas.

### 🧠 Assistente inteligente

O assistente utiliza **Tool Calling** para interpretar solicitações em linguagem natural e selecionar ferramentas disponíveis no backend.

#### Ferramentas implementadas

| Ferramenta | Descrição |
|---|---|
| `criar_tarefa` | Cria uma nova tarefa. |
| `listar_tarefas` | Lista as tarefas cadastradas. |
| `concluir_tarefa` | Marca uma tarefa como concluída. |

O modelo não acessa diretamente o banco de dados. As operações são executadas pelo backend Python, que utiliza os serviços existentes e valida os argumentos recebidos.

## 🏗️ Arquitetura

```text
Usuário
   |
   v
FastAPI
   |
   v
Agente de IA (Ollama)
   |
   v
Tool Calling
   |
   v
Despachante de ferramentas
   |
   v
Serviços Python
   |
   v
SQLAlchemy
   |
   v
SQLite
```

## 📁 Estrutura do projeto

```text
assistente-tarefas/
│
├── backend/
│   ├── app/
│   │   ├── database/
│   │   ├── models/
│   │   ├── schemas/
│   │   ├── services/
│   │   └── main.py
│   │
│   ├── tests/
│   ├── requirements.txt
│   └── pytest.ini
│
├── frontend/
│
├── docker-compose.yml
└── README.md
```

## ⚙️ Pré-requisitos

- Python 3.12 ou superior.
- Docker Desktop com integração WSL2.
- Ollama instalado e em execução.
- Modelo `qwen3:4b-instruct` disponível no Ollama.

### 📥 Download do modelo

```bash
ollama pull qwen3:4b-instruct
```

## ▶️ Executando o projeto

Na raiz do repositório, execute:

```bash
docker compose up --build
```

O backend ficará disponível em:

- **API:** http://localhost:8000
- **Documentação interativa (Swagger):** http://localhost:8000/docs

## 🧪 Testes

Para executar os testes automatizados:

```bash
docker compose exec backend pytest -v
```

## 💬 Exemplo de utilização do assistente

**Endpoint:**

`POST /chat`

### Criando uma tarefa

**Requisição:**

```json
{
  "mensagem": "Crie uma tarefa chamada estudar Python com prioridade alta."
}
```

### Listando tarefas

```json
{
  "mensagem": "Liste minhas tarefas."
}
```

### Concluindo uma tarefa

```json
{
  "mensagem": "Conclua a tarefa de ID 1."
}
```

<!-- ## 🔮 Próximas evoluções

- [ ] Histórico e contexto de conversas.
- [ ] Aprimoramento da interpretação de linguagem natural.
- [ ] Novas ferramentas para gerenciamento de tarefas.
- [ ] Ampliação dos testes automatizados.
- [ ] Interface web com React.
- [ ] Melhorias de segurança e validação.
- [ ] Melhorias de observabilidade. -->

## 🎯 Objetivo do projeto

Desenvolver um assistente inteligente local, com arquitetura modular, capaz de interpretar solicitações em linguagem natural e executar operações reais por meio de ferramentas controladas pelo backend.

O projeto também serve como estudo prático de integração de **LLMs, agentes, Tool Calling, APIs REST e automação com Python**.

---

**Desenvolvido como projeto de estudo e aplicação prática de Inteligência Artificial com Python.**
