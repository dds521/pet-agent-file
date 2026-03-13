"""统一响应格式

便于 Java 等客户端统一解析，结构固定：code、message、data。
"""
from typing import Any, Optional

from pydantic import BaseModel, Field


class R(BaseModel):
    """统一响应模型"""

    code: int = Field(0, description="业务状态码，0 表示成功")
    message: str = Field("success", description="提示信息")
    data: Optional[Any] = Field(default=None, description="业务数据")

    class Config:
        json_schema_extra = {
            "example": {"code": 0, "message": "success", "data": {"status": "ok"}},
        }


def success(data: Any = None, message: str = "success") -> dict:
    """构造成功响应

    Args:
        data: 业务数据，可为 None
        message: 提示信息

    Returns:
        符合 R 结构的字典
    """
    return {"code": 0, "message": message, "data": data}


def fail(code: int = -1, message: str = "error", data: Any = None) -> dict:
    """构造失败响应

    Args:
        code: 业务错误码，非 0 表示失败
        message: 错误提示
        data: 可选附加数据

    Returns:
        符合 R 结构的字典
    """
    return {"code": code, "message": message, "data": data}
