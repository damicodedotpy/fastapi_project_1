from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles

from db import connection_engine
from routes.home import router as HomeRouter
from routes.auth import router as AuthRouter
from models.User import Base as UserBaseModel
from models.Task import Base as TaskBaseModel
from routes.todos import router as TodosRouter
from routes.testing import router as TestingRouter

app = FastAPI()

app.mount("/static", StaticFiles(directory="static"), name="static")

UserBaseModel.metadata.create_all(bind=connection_engine)
TaskBaseModel.metadata.create_all(bind=connection_engine)

app.include_router(router=HomeRouter)
app.include_router(router=AuthRouter)
app.include_router(router=TodosRouter)
app.include_router(router=TestingRouter)