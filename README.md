# Task API — Estudos em Python

API RESTful simples de gerenciamento de tarefas desenvolvida em Python com **FastAPI**, **SQLAlchemy** e **SQLite**.

## Tecnologias
- **Python** `>= 3.14` (gerenciamento com `uv` via `pyproject.toml` e `uv.lock`)
- **FastAPI** (`>= 0.135.1`) e **Uvicorn** (`>= 0.42.0`)
- **SQLAlchemy** com banco **SQLite** (`sqlite:///./tasks.db`)

## Estrutura (`teste python/`)
- `main.py` — instância `FastAPI(title="Task API", version="1.0.0")` e rotas da API
- `models.py` — tabela `tasks` (`Task`) com os campos `id`, `titulo`, `descricao`, `status`, `prioridade`, `prazo`, `criado_em` e os enums `Status` (`pendente`, `em_andamento`, `concluida`) e `Prioridade` (`baixa`, `media`, `alta`)
- `database.py` — configuração do `engine`, `SessionLocal`, `Base` e dependência `get_db`
- `pyproject.toml` / `uv.lock` — metadados e dependências do projeto

## Endpoints
- `GET /tasks` — lista as tarefas cadastradas (filtros opcionais por query params: `status` e `prioridade`)
- `POST /tasks` — cria uma nova tarefa (HTTP `201`)
- `GET /tasks/{task_id}` — retorna uma tarefa pelo `id` (`404` se não encontrada)
- `PUT /tasks/{task_id}` — atualiza campos de uma tarefa existente (`404` se não encontrada)
- `PUT /tasks/{task_id}/status` — atualiza o `status` da tarefa (`400` se `status` não for informado; `404` se não encontrada)
- `DELETE /tasks/{task_id}` — remove uma tarefa pelo `id` (HTTP `204`)

## Como rodar localmente
```bash
cd "teste python"
uv sync
uv run uvicorn main:app --reload
```
*(Alternativamente, com ambiente virtual Python e `fastapi`, `uvicorn` e `sqlalchemy` instalados, execute `uvicorn main:app --reload` dentro de `teste python/`.)*

Com o servidor ativo, a documentação interativa gerada pelo FastAPI pode ser acessada em `http://127.0.0.1:8000/docs`.
