from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session
from database import engine, get_db
import models

models.Base.metadata.create_all(bind=engine)

app = FastAPI(title="Task API", version="1.0.0")


@app.get("/tasks")
def listar_tasks(
    status: str | None = None,
    prioridade: str | None = None,
    db: Session = Depends(get_db)
):
    query = db.query(models.Task)
    if status:
        query = query.filter(models.Task.status == status)
    if prioridade:
        query = query.filter(models.Task.prioridade == prioridade)
    return query.all()


@app.post("/tasks", status_code=201)
def criar_task(dados: dict, db: Session = Depends(get_db)):
    task = models.Task(**dados)
    db.add(task)
    db.commit()
    db.refresh(task)
    return task


@app.get("/tasks/{task_id}")
def buscar_task(task_id: int, db: Session = Depends(get_db)):
    task = db.query(models.Task).filter(models.Task.id == task_id).first()
    if not task:
        raise HTTPException(status_code=404, detail="Task não encontrada")
    return task


@app.put("/tasks/{task_id}")
def atualizar_task(task_id: int, dados: dict, db: Session = Depends(get_db)):
    task = db.query(models.Task).filter(models.Task.id == task_id).first()
    if not task:
        raise HTTPException(status_code=404, detail="Task não encontrada")
    for campo, valor in dados.items():
        setattr(task, campo, valor)
    db.commit()
    db.refresh(task)
    return task


@app.put("/tasks/{task_id}/status")
def atualizar_status(task_id: int, dados: dict, db: Session = Depends(get_db)):
    task = db.query(models.Task).filter(models.Task.id == task_id).first()
    if not task:
        raise HTTPException(status_code=404, detail="Task não encontrada")
    if "status" not in dados:
        raise HTTPException(status_code=400, detail="Campo 'status' obrigatório")
    task.status = dados["status"]
    db.commit()
    db.refresh(task)
    return task


@app.delete("/tasks/{task_id}", status_code=204)
def deletar_task(task_id: int, db: Session = Depends(get_db)):
    task = db.query(models.Task).filter(models.Task.id == task_id).first()
    if not task:
        raise HTTPException(status_code=404, detail="Task não encontrada")
    db.delete(task)
    db.commit()