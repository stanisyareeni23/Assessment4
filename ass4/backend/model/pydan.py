from pydantic import BaseModel
from datetime import date

class UserCreate(BaseModel):
    email: str
    password:str

class TaskCreate(BaseModel):
    title:str
    description: str
    due_date:date
    priority: str

class TaskUpdate(BaseModel):
    title: str
    description:str
    due_date: date
    priority:str
    status:str
