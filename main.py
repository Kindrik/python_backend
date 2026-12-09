from fastapi import FastAPI, HTTPException, Depends
from sqlmodel import SQLModel, Field, Session, create_engine, select

app = FastAPI()

# 1. The model: this class is also the database table
class Todo(SQLModel, table=True):
    id: int | None = Field(default=None, primary_key=True)
    title: str
    done: bool = False

# 2. Connect to a SQLite file (created automatically)
engine = create_engine("sqlite:///todos.db")

# 3. Create the table when the app starts
@app.on_event("startup")
def on_startup():
    SQLModel.metadata.create_all(engine)

# 4. A "session" is a conversation with the database
def get_session():
    with Session(engine) as session:
        yield session

@app.get("/")
def home():
    return {"message": "Hello, backend!"}

@app.get("/todos")
def get_todos(session: Session = Depends(get_session)):
    return session.exec(select(Todo)).all()

@app.get("/todos/{todo_id}")
def get_todo(todo_id: int, session: Session = Depends(get_session)):
    todo = session.get(Todo, todo_id)
    if not todo:
        raise HTTPException(status_code=404, detail="To-do not found")
    return todo

@app.post("/todos")
def create_todo(todo: Todo, session: Session = Depends(get_session)):
    session.add(todo)
    session.commit()
    session.refresh(todo)
    return todo

@app.put("/todos/{todo_id}")
def update_todo(todo_id: int, updated: Todo, session: Session = Depends(get_session)):
    todo = session.get(Todo, todo_id)
    if not todo:
        raise HTTPException(status_code=404, detail="To-do not found")
    todo.title = updated.title
    todo.done = updated.done
    session.add(todo)
    session.commit()
    session.refresh(todo)
    return todo

@app.delete("/todos/{todo_id}")
def delete_todo(todo_id: int, session: Session = Depends(get_session)):
    todo = session.get(Todo, todo_id)
    if not todo:
        raise HTTPException(status_code=404, detail="To-do not found")
    session.delete(todo)
    session.commit()
    return {"message": "To-do deleted"}