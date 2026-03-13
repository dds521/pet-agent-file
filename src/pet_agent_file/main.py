"""FastAPI 应用入口

知识库智能平台 Web API 主入口，提供健康检查、文档解析、RAG 检索等接口。

启动命令（在项目根目录）:
    PYTHONPATH=src uvicorn pet_agent_file.main:app --reload --host 0.0.0.0 --port 8000

API 文档:
    - Swagger UI: http://localhost:8000/docs
    - ReDoc:      http://localhost:8000/redoc
"""
from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
from fastapi.exceptions import RequestValidationError
from starlette.exceptions import HTTPException as StarletteHTTPException

from starlette.middleware.base import BaseHTTPMiddleware

from pet_agent_file.config import settings
from pet_agent_file.api.v1 import router as api_v1_router
from pet_agent_file.api.schemas.response import fail
from pet_agent_file.core.api_key import validate_api_key


class APIKeyMiddleware(BaseHTTPMiddleware):
    """API Key 鉴权中间件：非法或黑名单 Key 拒绝访问"""

    async def dispatch(self, request, call_next):
        if not settings.API_KEY_ENABLED:
            return await call_next(request)
        path = request.url.path
        exempt = [p.strip() for p in settings.API_KEY_EXEMPT_PATHS.split(",") if p.strip()]
        if any(path == ex or path.startswith(ex.rstrip("/") + "/") for ex in exempt):
            return await call_next(request)
        api_key = request.headers.get(settings.API_KEY_HEADER, "").strip()
        ok, msg = validate_api_key(api_key)
        if not ok:
            status = 403 if "禁用" in msg else 401
            return JSONResponse(status_code=status, content=fail(code=status, message=msg))
        return await call_next(request)


def create_app() -> FastAPI:
    """创建 FastAPI 应用实例

    注册路由、中间件及全局配置。
    """
    app = FastAPI(
        title=settings.APP_NAME,
        description="知识库智能平台 API",
        version="0.1.0",
        docs_url="/docs",
        redoc_url="/redoc",
    )
    app.add_middleware(APIKeyMiddleware)
    app.add_middleware(
        CORSMiddleware,
        allow_origins=["*"],
        allow_credentials=True,
        allow_methods=["*"],
        allow_headers=["*"],
    )
    app.include_router(api_v1_router, prefix="/api/v1", tags=["v1"])

    @app.exception_handler(StarletteHTTPException)
    async def http_exception_handler(
        _request: Request, exc: StarletteHTTPException
    ) -> JSONResponse:
        """HTTPException 时返回统一格式"""
        return JSONResponse(
            status_code=exc.status_code,
            content=fail(code=exc.status_code, message=exc.detail or "请求错误"),
        )

    @app.exception_handler(RequestValidationError)
    async def validation_exception_handler(
        _request: Request, exc: RequestValidationError
    ) -> JSONResponse:
        """请求校验失败时返回统一格式"""
        return JSONResponse(
            status_code=400,
            content=fail(code=400, message="参数校验失败", data=exc.errors()),
        )

    @app.exception_handler(Exception)
    async def generic_exception_handler(
        _request: Request, exc: Exception
    ) -> JSONResponse:
        """未捕获异常时返回统一格式"""
        return JSONResponse(
            status_code=500,
            content=fail(code=500, message=str(exc) or "服务器内部错误"),
        )

    return app


app = create_app()
