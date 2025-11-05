"""
Application definition.
"""

from pathlib import Path

import yaml
from fastapi import Depends, FastAPI, Request
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates

from .authentication import authenticate

__all__ = ["app"]

# relative to the CWD, i.e., project root
with open("metadata.yaml", "r", encoding="utf-8") as file:
    metadata = yaml.safe_load(file)

app = FastAPI(**metadata)
app.mount("/static", StaticFiles(directory="static"), name="static")
templates = Jinja2Templates(directory="templates/")


@app.get("/", include_in_schema=False)
async def read_root(request: Request):
    """
    Return the homepage template.
    """
    return templates.TemplateResponse(
        request=request, name="index.html", context=metadata
    )


@app.get("/changelog", include_in_schema=False)
async def read_changelog(request: Request):
    """
    Return the changelog template.

    Changelog files are assumed to be stored in templates/changelogs directory.
    The files should be named using semantic versioning, e.g., 0.1.0, 1.2.3, 4.5.67.
    """
    file_paths = sorted(
        Path("templates", "changelogs").glob("*.html"),
        reverse=True,
        key=lambda path: tuple(map(int, path.with_suffix("").name.split("."))),
    )
    file_names = [file_path.name for file_path in file_paths]
    return templates.TemplateResponse(
        request=request,
        name="changelog.html",
        context=metadata | {"file_names": file_names},
    )


@app.get("/favicon.ico", include_in_schema=False)
async def favicon():
    """
    Use to display the favicon in the homepage. For favicon on the documentation pages,
    an override of /docs and /redoc endpoints is required.
    """
    return FileResponse("./static/favicon.ico")


@app.get(path="/foo/{bar}", dependencies=[Depends(authenticate)])
async def quux(bar: int, baz: str | None = None):
    """
    Example endpoint.
    """
    return {"bar": bar, "baz": baz}
