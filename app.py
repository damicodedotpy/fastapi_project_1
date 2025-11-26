from fastapi import FastAPI

from routes.testing import router as TestingRouter

app = FastAPI()

app.include_router(router=TestingRouter)

