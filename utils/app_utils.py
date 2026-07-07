import inspect

from fastapi import APIRouter, FastAPI

import controllers


def addControllers(app: FastAPI):

    for name, _ in inspect.getmembers(controllers):
        instance = getattr(controllers, name)
        if isinstance(instance, APIRouter):
            app.include_router(instance, prefix="/api")
