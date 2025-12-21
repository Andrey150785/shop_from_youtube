from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from .config import settings
from .database import init_db
from .routers import products, categories, cart
from pathlib import Path


app = FastAPI(
    title=settings.app_name,
    debug=settings.debug,
    version="0.0.1",
    docs_url="/api/docs",
    redoc_url="/api/redoc"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.cors_origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(products.router)
app.include_router(categories.router)
app.include_router(cart.router)



# Создать директорию static, если её нет
static_path = Path(settings.static_dir)
static_path.mkdir(parents=True, exist_ok=True)

app.mount("/static", StaticFiles(directory=settings.static_dir), name="static")
app.mount("/static", StaticFiles(directory=settings.static_dir), name="static")


@app.on_event("startup")
def startup():
    init_db()


@app.get("/")
def root():
    return {"message": "Welcome to FastAPI shop API",
            "version": "0.0.1",
            "docs": "api/docs"}


@app.get("/health")
def health_check():
    return {"status": "ok"}
