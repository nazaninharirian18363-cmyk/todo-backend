from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from .database import SessionLocal
from . import models, schemas

router = APIRouter(prefix="/todos", tags=["Todos"])

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.post("/", response_model=schemas.TodoResponse)
def create(todo: schemas.TodoCreate, db: Session = Depends(get_db)):
    item = models.Todo(title=todo.title)
    db.add(item)
    db.commit()
    db.refresh(item)
    return item

@router.get("/", response_model=list[schemas.TodoResponse])
def read_all(db: Session = Depends(get_db)):
    return db.query(models.Todo).all()

@router.get("/{todo_id}", response_model=schemas.TodoResponse)
def read(todo_id: int, db: Session = Depends(get_db)):
    item = db.query(models.Todo).filter(models.Todo.id == todo_id).first()
    if not item:
        raise HTTPException(status_code=404, detail="Todo not found")
    return item

@router.put("/{todo_id}", response_model=schemas.TodoResponse)
def update(todo_id: int, data: schemas.TodoUpdate, db: Session = Depends(get_db)):
    item = db.query(models.Todo).filter(models.Todo.id == todo_id).first()
    if not item:
        raise HTTPException(status_code=404, detail="Todo not found")

    item.title = data.title
    item.completed = data.completed
    db.commit()
    db.refresh(item)
    return item

@router.delete("/{todo_id}")
def delete(todo_id: int, db: Session = Depends(get_db)):
    item = db.query(models.Todo).filter(models.Todo.id == todo_id).first()
    if not item:
        raise HTTPException(status_code=404, detail="Todo not found")

    db.delete(item)
    db.commit()
    return {"message": "Todo deleted"}
