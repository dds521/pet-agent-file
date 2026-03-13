"""Celery 应用配置

定义 Broker(Redis)、Backend、任务发现与序列化等。
Worker 启动命令（项目根目录，且 PYTHONPATH=src）:
    celery -A pet_agent_file.tasks.celery_app worker -l info
"""
from celery import Celery

from pet_agent_file.config import settings

celery_app = Celery(
    "pet_agent_file",
    broker=settings.CELERY_BROKER_URL,
    backend=settings.CELERY_RESULT_BACKEND,
    include=["pet_agent_file.tasks.demo_tasks"],
)

celery_app.conf.update(
    task_serializer="json",
    accept_content=["json"],
    result_serializer="json",
    timezone="Asia/Shanghai",
    enable_utc=True,
)
