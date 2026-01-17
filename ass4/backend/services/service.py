from model.table import User, Task
from auth.auth import create_access_token

def signup_user(db, user):
    new_user=User(email=user.email,password=user.password)
    db.add(new_user)
    db.commit()
    return {"message":"User registered successfully"}

def login_user(db,email,password):
    user=db.query(User).filter(User.email==email,User.password==password).first()
    if user:
        token =create_access_token({"user_id": user.id})
        return {"token": token}
    return {"message": "Invalid credentials"}

def create_task(db, task, user_id):
    new_task=Task(title=task.title,description=task.description,due_date=task.due_date,priority=task.priority,status="Pending",user_id=user_id)
    db.add(new_task)
    db.commit()
    return {"message": "Task created successfully"}

def get_tasks(db, user_id, sort_by=None):
    query= db.query(Task).filter(Task.user_id== user_id)
    if sort_b=="due_date":
        query=query.order_by(Task.due_date)
    elif sort_by=="priority":
        query=query.order_by(Task.priority)
    return query.all()


def update_task(db, task_id, task):
    existing_task =db.query(Task).filter(Task.id==task_id).first()
    existing_task.title= task.title
    existing_task.description =task.description
    existing_task.due_date=task.due_date
    existing_task.priority=task.priority
    existing_task.status=task.status
    db.commit()
    return {"message":"Task updated successfully"}

def delete_task(db,task_id):
    task=db.query(Task).filter(Task.id==task_id).first()
    db.delete(task)
    db.commit()
    return {"message":"Task deleted successfully"}

def save_task_file(file):
    file_path=f"uploads/{file.filename}"
    with open(file_path,"wb") as f:
        f.write(file.file.read())
    return {"filename": file.filename}
