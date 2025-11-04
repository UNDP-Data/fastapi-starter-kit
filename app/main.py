"""
Application definition.
"""

from fastapi import FastAPI

__all__ = ["app"]
app = FastAPI()


@app.get("/")
def root():
    return {"Hello": "World"}
