from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

# 1. Describe what a to-do looks like
class Todo(BaseModel):
    title: str
    done: bool = False   # optional; defaults to False

# 2. A plain list to store to-dos (temporary, until we add a database)
todos = []



@app.get("/")
def home():
    return {"message": "Hello, backend!"}

# 3. Get all to-dos
@app.get("/todos")
def get_todos():
    return todos

# 4. Create a new to-do
@app.post("/todos")
def create_todo(todo: Todo):
    todos.append(todo)
    return {"message": "To-do added", "todo": todo}