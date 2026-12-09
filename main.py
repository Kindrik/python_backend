from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI()

# 1. Describe what a to-do looks like
class Todo(BaseModel):
    title: str
    done: bool = False   # optional; defaults to False

# Store to-dos in a dict: {id: todo}
todos = {}
next_id = 1

@app.get("/")
def home():
    return {"message": "Hello, backend!"}

# 3. Get all to-dos
@app.get("/todos")
def get_todos():
    return todos

@app.post("/todos")
def create_todo(todo: Todo):
    global next_id
    todos[next_id] = todo
    created = {"id": next_id, "todo": todo}
    next_id += 1
    return created

@app.put("/todos/{todo_id}")
def update_todo(todo_id: int, todo: Todo):
    if todo_id not in todos:
        raise HTTPException(status_code=404, detail="To-do not found")
    todos[todo_id] = todo
    return {"id": todo_id, "todo": todo}

@app.delete("/todos/{todo_id}")
def delete_todo(todo_id: int):
    if todo_id not in todos:
        raise HTTPException(status_code=404, detail="To-do not found")
    del todos[todo_id]
    return {"message": "To-do deleted"}