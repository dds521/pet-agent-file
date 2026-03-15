"""Celery 验证接口

用于触发示例 Celery 任务，并通过日志验证本地 Redis/Celery 是否正常工作。
"""
import logging
from typing import Optional

from fastapi import APIRouter

from pet_agent_file.api.schemas.response import R, success
from pet_agent_file.tasks.demo_tasks import demo_echo

logger = logging.getLogger(__name__)

router = APIRouter()


@router.post("/trigger", response_model=R)
def trigger_celery(message: Optional[str] = "hello from celery"):
    """触发一个简单的 Celery 任务

    - 使用本地 Redis 作为 broker/backend（配置见 settings）
    - 任务为 demo_echo，仅做字符串回显
    - 通过日志记录任务 ID，便于在 worker 日志中验证
    """
    logger.info("[celery-demo] 准备投递任务，message=%s", message)
    async_result = demo_echo.delay(message or "")
    logger.info("[celery-demo] 任务已投递，task_id=%s", async_result.id)
    return success(
        data={"task_id": async_result.id, "message": message},
        message="celery task submitted",
    )
