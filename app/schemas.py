from pydantic import BaseModel, EmailStr
from typing import List, Optional
from datetime import datetime

# User
class UserCreate(BaseModel):
    username: str
    email: EmailStr
    password: str

class UserResponse(BaseModel):
    id: int
    username: str
    email: str

    class Config:
        orm_mode = True

# Task
class TaskBase(BaseModel):
    title: str
    completed: Optional[bool] = False
    due_date: Optional[datetime]

class TaskCreate(TaskBase):
    pass

class TaskResponse(TaskBase):
    id: int

    class Config:
        orm_mode = True

# StudyPlan
class StudyPlanBase(BaseModel):
    title: str
    description: Optional[str] = None

class StudyPlanCreate(StudyPlanBase):
    pass

class StudyPlanResponse(StudyPlanBase):
    id: int
    tasks: List[TaskResponse] = []

    class Config:
        orm_mode = True

# Login
class Login(BaseModel):
    username: str
    password: str