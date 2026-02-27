from sqlalchemy.orm import Session
from . import models, schemas, auth

# Users
def create_user(db: Session, user: schemas.UserCreate):
    hashed_pw = auth.hash_password(user.password)
    db_user = models.User(username=user.username, email=user.email, hashed_password=hashed_pw)
    db.add(db_user)
    db.commit()
    db.refresh(db_user)
    return db_user

def get_user_by_username(db: Session, username: str):
    return db.query(models.User).filter(models.User.username == username).first()

# Study Plans
def create_plan(db: Session, plan: schemas.StudyPlanCreate, user_id: int):
    db_plan = models.StudyPlan(**plan.dict(), owner_id=user_id)
    db.add(db_plan)
    db.commit()
    db.refresh(db_plan)
    return db_plan

def get_plans(db: Session, user_id: int):
    return db.query(models.StudyPlan).filter(models.StudyPlan.owner_id == user_id).all()

# Tasks
def create_task(db: Session, task: schemas.TaskCreate, plan_id: int):
    db_task = models.Task(**task.dict(), plan_id=plan_id)
    db.add(db_task)
    db.commit()
    db.refresh(db_task)
    return db_task

def get_tasks(db: Session, plan_id: int):
    return db.query(models.Task).filter(models.Task.plan_id == plan_id).all()