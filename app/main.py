from fastapi import FastAPI, Depends, HTTPException, status
from sqlalchemy.orm import Session
from . import models, schemas, crud, auth
from .database import engine, Base, get_db
from .dependencies import get_current_user

Base.metadata.create_all(bind=engine)

app = FastAPI(title="Study Planner")

# --- Auth ---
@app.post("/signup", response_model=schemas.UserResponse)
def signup(user: schemas.UserCreate, db: Session = Depends(get_db)):
    if crud.get_user_by_username(db, user.username):
        raise HTTPException(status_code=400, detail="Username already exists")
    return crud.create_user(db, user)

@app.post("/login")
def login(user: schemas.Login, db: Session = Depends(get_db)):
    db_user = crud.get_user_by_username(db, user.username)
    if not db_user or not auth.verify_password(user.password, db_user.hashed_password):
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid credentials")
    token = auth.create_access_token({"sub": db_user.username})
    return {"access_token": token, "token_type": "bearer"}

# --- Study Plans ---
@app.post("/plans", response_model=schemas.StudyPlanResponse)
def create_plan(plan: schemas.StudyPlanCreate, db: Session = Depends(get_db), current_user=Depends(get_current_user)):
    return crud.create_plan(db, plan, current_user.id)

@app.get("/plans", response_model=list[schemas.StudyPlanResponse])
def read_plans(db: Session = Depends(get_db), current_user=Depends(get_current_user)):
    return crud.get_plans(db, current_user.id)

# --- Tasks ---
@app.post("/plans/{plan_id}/tasks", response_model=schemas.TaskResponse)
def create_task(plan_id: int, task: schemas.TaskCreate, db: Session = Depends(get_db), current_user=Depends(get_current_user)):
    plan = crud.get_plans(db, current_user.id)
    if not any(p.id == plan_id for p in plan):
        raise HTTPException(status_code=404, detail="Plan not found")
    return crud.create_task(db, task, plan_id)

@app.get("/plans/{plan_id}/tasks", response_model=list[schemas.TaskResponse])
def read_tasks(plan_id: int, db: Session = Depends(get_db), current_user=Depends(get_current_user)):
    plan = crud.get_plans(db, current_user.id)
    if not any(p.id == plan_id for p in plan):
        raise HTTPException(status_code=404, detail="Plan not found")
    return crud.get_tasks(db, plan_id)