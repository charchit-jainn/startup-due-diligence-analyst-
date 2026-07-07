from fastapi import APIRouter, Request
from fastapi.responses import RedirectResponse
from fastapi.templating import Jinja2Templates

router = APIRouter(
    tags=["Frontend"],
)

templates = Jinja2Templates(
    directory="frontend/templates",
)


@router.get("/")
async def home(request: Request):

    if "user" not in request.session:

        return RedirectResponse(
            url="/login",
            status_code=302,
        )

    return templates.TemplateResponse(
        request=request,
        name="dashboard.html",
    )


@router.get("/upload")
async def upload(request: Request):

    return templates.TemplateResponse(
        request=request,
        name="upload.html",
    )


@router.get("/chat")
async def chat(request: Request):

    return templates.TemplateResponse(
        request=request,
        name="chat.html",
    )


@router.get("/report")
async def report(request: Request):

    return templates.TemplateResponse(
        request=request,
        name="report.html",
    )


@router.get("/login")
async def login_page(request: Request):

    return templates.TemplateResponse(
        request=request,
        name="login.html",
    )


@router.get("/register")
async def register_page(request: Request):

    return templates.TemplateResponse(
        request=request,
        name="register.html",
    )