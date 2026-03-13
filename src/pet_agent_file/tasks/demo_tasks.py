"""示例 Celery 任务

用于验证 Celery + Redis 架构是否正常工作。
业务任务（文档解析、embedding 等）将在后续迭代中接入。
"""
from pet_agent_file.tasks.celery_app import celery_app


@celery_app.task(name="demo.echo")
def demo_echo(message: str) -> str:
    """示例任务：回显消息"""
    return f"Echo: {message}"
