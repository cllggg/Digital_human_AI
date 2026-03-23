from fastapi import FastAPI
from contextlib import asynccontextmanager
from app.core.config import settings
from app.api.router import api_router
from app.tasks.sync_scheduler import start_scheduler

@asynccontextmanager
async def lifespan(app: FastAPI):
    # 启动时执行
    start_scheduler()
    yield
    # 关闭时执行
    pass

app = FastAPI(
    title=settings.PROJECT_NAME,
    openapi_url=f"{settings.API_V1_STR}/openapi.json",
    lifespan=lifespan
)

app.include_router(api_router, prefix=settings.API_V1_STR)

@app.get("/")
async def root():
    return {
        "message": f"Welcome to {settings.PROJECT_NAME}",
        "docs_url": "/docs"
    }

if __name__ == "__main__":
    import uvicorn
    uvicorn.run("app.main:app", host="0.0.0.0", port=8000, reload=True)
