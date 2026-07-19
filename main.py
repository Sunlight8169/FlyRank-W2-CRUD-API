from fastapi import FastAPI, HTTPException, status
from pydantic import BaseModel

app = FastAPI()

tasks = [
    {
        "id":1,
        "title":"Learn FastAPI",
        "done":False
    },
    {
        "id":2,
        "title":"Build CRUD API",
        "done": False
    },
    {
        "id":3,
        "title":"Push to GitHub",
        "done":True     
    }
]

# You're creating a new class named TaskCreate.
# why basemodel-This is called inheritance.
# --TaskCreate should have all the features of Pydantic's BaseModel.


class TaskCreate(BaseModel): 
    title: str
    

# Model for updating an existing task
class TaskUpdate(BaseModel): 
    title: str
    done: bool


# Root endpoint
@app.get("/",
        summary = "Root Endpoint",
        description= "Show API information."
        )
def home():
    
    return {
        "name":"Task API",
        "version":"1.0",
        "endpoints":[
            "/tasks"
        ]       
    }


# Health endpoint
@app.get("/health",
        summary="Health Check",
        description="Checks if the API is running."
        )
def health():
    return {
        "status":"ok"
    }


# Get all tasks
@app.get("/tasks",
        summary="Get all tasks",
        description="Returns a list of all tasks."
        )
def get_tasks():
    return tasks


# Exception for 404 erro, not found task
@app.get("/tasks/{id}",
        summary="Get Task by ID",
        description="Returns a single task using its ID."
        )
def get_task(id: int):
    for task in tasks:
        if task["id"] == id:
            return task
        
    raise HTTPException(
        status_code = 404,
        detail="Task not found"
    )


# Create a new task
@app.post("/tasks",
        status_code=status.HTTP_201_CREATED,
        summary="Create Task",
        description="Creates a new task"
        )
def create_task(task: TaskCreate):
    
    new_task = {
        "id": len(tasks) + 1,
        "title": task.title,
        "done": False
        }
    
    tasks.append(new_task)
    return new_task


# Update an existing task
@app.put("/tasks/{id}",
        summary="Update Task",
        description="Updates an existing task."
        )
def update_task(id: int, task: TaskUpdate):

    # Search task by ID
    for existing_task in tasks:

        # If task found
        if existing_task["id"] == id:

            # Update task data
            existing_task["title"] = task.title
            existing_task["done"] = task.done

            # Return updated task
            return existing_task

    # If task not found
    raise HTTPException(
        status_code=404,
        detail="Task not found"
    )


# Delete a task
@app.delete("/tasks/{id}",
        summary="Delete Task",
        description="Deletes a task by ID."
        )
def delete_task(id: int):
    
    # Search task by ID
    for task in tasks:
        
        # If task found
        if task["id"] == id:
            
           # Remove task from list
           tasks.remove(task)
           
           # Success message
           return {
               "message": "Task deleted successfully"
            }
        
    # if task not found
    raise HTTPException(
        status_code = 404,
        detail = "Task not found"
    )