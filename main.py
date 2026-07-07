import uvicorn
from fastapi import FastAPI

from utils.app_utils import addControllers


app = FastAPI()
addControllers(app)


if __name__ == "__main__":
    uvicorn.run("main:app", reload=True)
