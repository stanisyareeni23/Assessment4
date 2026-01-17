from fastapi import APIRouter,Depends,UploadFile,File
from sqlalchemy.orm import Session
from database.dep import get_db
from model.pydan import UserCreate,TaskCreate,TaskUpdate
from services.service import signup_user,login_user, create_task,get_tasks,update_task,delete_task,save_task_file

router = APIRouter()

@router.post("/signup")
def signup(user:UserCreate, db:Session= Depends(get_db)):
    return signup_user(db, user)

@router.post("/login")
def login(user:UserCreate,db:Session=Depends(get_db)):
    return login_user(db,user.email,user.password)

@router.post("/tasks")
def add_task(task:TaskCreate,user_id:int,db:Session=Depends(get_db)):
    return create_task(db, task, user_id)

@router.get("/tasks")
def view_tasks(user_id:int,sort_by:str,db:Session=Depends(get_db)):
    return get_tasks(db, user_id, sort_by)

@router.put("/tasks/{task_id}")
def edit_task(task_id:int,task:TaskUpdate,db:Session=Depends(get_db)):
    return update_task(db,task_id,task)

@router.delete("/tasks/{task_id}")
def remove_task(task_id:int,db: Session=Depends(get_db)):
    return delete_task(db, task_id)

@router.post("/tasks/upload")
def upload_file(file:UploadFile =File(...)):
    return save_task_file(file)
