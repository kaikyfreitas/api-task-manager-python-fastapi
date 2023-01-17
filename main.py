from fastapi import FastAPI, HTTPException, status
from pydantic import BaseModel
from typing import List, Optional

# --- Modelos de Dados (Pydantic) ---
# Pydantic força a validação dos tipos de dados.
# Isso garante que quem consome a API envie os dados corretos.

class Task(BaseModel):
    id: int
    title: str
    description: Optional[str] = None # Campo opcional
    completed: bool = False

class TaskCreate(BaseModel):
    # O ID será gerado automaticamente, então não pedimos na criação.
    title: str
    description: Optional[str] = None

# --- Aplicação FastAPI ---
app = FastAPI()

# --- "Banco de Dados" em Memória ---
# Em uma aplicação real, isso seria um banco de dados como PostgreSQL ou MongoDB.
tasks_db = {
    1: Task(id=1, title="Estudar FastAPI", description="Ler a documentação oficial."),
    2: Task(id=2, title="Criar projeto base", description="Estruturar o projeto de task manager.", completed=True),
}
next_task_id = 3

# --- Endpoints da API ---

@app.get("/")
def read_root():
    return {"message": "Bem-vindo à API do Gerenciador de Tarefas!"}

# READ all tasks
@app.get("/tasks", response_model=List[Task])
def get_all_tasks():
    return list(tasks_db.values())

# READ a single task by ID
@app.get("/tasks/{task_id}", response_model=Task)
def get_task(task_id: int):
    task = tasks_db.get(task_id)
    if not task:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Tarefa não encontrada.")
    return task

# CREATE a new task
@app.post("/tasks", response_model=Task, status_code=status.HTTP_201_CREATED)
def create_task(task_data: TaskCreate):
    global next_task_id
    new_task = Task(id=next_task_id, **task_data.dict())
    tasks_db[next_task_id] = new_task
    next_task_id += 1
    return new_task

# UPDATE a task
@app.put("/tasks/{task_id}", response_model=Task)
def update_task(task_id: int, task_data: TaskCreate):
    task = tasks_db.get(task_id)
    if not task:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Tarefa não encontrada.")

    task.title = task_data.title
    task.description = task_data.description
    tasks_db[task_id] = task
    return task

# DELETE a task
@app.delete("/tasks/{task_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_task(task_id: int):
    if task_id not in tasks_db:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Tarefa não encontrada.")
    del tasks_db[task_id]
    return