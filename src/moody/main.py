import os
from contextlib import asynccontextmanager
from pathlib import Path

from dotenv import load_dotenv
from fastapi import Depends, FastAPI, Request
from fastapi.responses import HTMLResponse, RedirectResponse
from fastapi.staticfiles import StaticFiles
from starlette.middleware.sessions import SessionMiddleware
from fastapi.templating import Jinja2Templates

load_dotenv()

SESSION_SECRET = os.getenv("SESSION_SECRET")
if not SESSION_SECRET:
    raise RuntimeError("Set SESSION_SECRET in the environment before starting Moody.")

from moody.database import Base, engine
from moody.dependencies import get_optional_current_user
from moody.routers import auth, entries, users
from moody.models import User
import moody.models  # Register the models with Base.metadata

PROJECT_ROOT = Path(__file__).resolve().parents[2]
templates = Jinja2Templates(directory=PROJECT_ROOT / "templates")


@asynccontextmanager
async def lifespan(app: FastAPI):
    Base.metadata.create_all(bind=engine)
    yield


app = FastAPI(title="Moody", lifespan=lifespan)

app.add_middleware(
    SessionMiddleware,
    secret_key=SESSION_SECRET,
)
app.mount(
    "/static",
    StaticFiles(directory=PROJECT_ROOT / "static"),
    name="static",
)

app.include_router(auth.router)
app.include_router(users.router)
app.include_router(entries.router)


@app.get("/", response_class=HTMLResponse)
def root(request: Request):
    return templates.TemplateResponse(
        request=request,
        name="index.html",
        context={},
    )


@app.get("/home", response_class=HTMLResponse)
def home(
    request: Request,
    user: User | None = Depends(get_optional_current_user),
):
    if user is None:
        return RedirectResponse(url="/auth/google/login", status_code=303)

    return templates.TemplateResponse(
        request=request,
        name="home.html",
        context={"user": user},
    )