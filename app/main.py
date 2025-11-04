"""
Application definition.
"""

import yaml
from fastapi import FastAPI

__all__ = ["app"]

# relative to the CWD, i.e., project root
with open("metadata.yaml", "r", encoding="utf-8") as file:
    metadata = yaml.safe_load(file)

app = FastAPI(**metadata)


@app.get("/")
def root():
    return {"Hello": "World"}
