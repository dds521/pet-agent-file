"""健康检查与就绪检查接口"""
from fastapi import APIRouter

from pet_agent_file.api.schemas.response import R, success

router = APIRouter()


@router.get("", response_model=R)
def health():
    """健康检查"""
    return success(data={"status": "ok", "service": "pet-agent-file"})


@router.get("/ready", response_model=R)
def ready():
    """就绪检查（可扩展：检测 Redis/MySQL 连接）"""
    return success(data={"status": "ready"})
