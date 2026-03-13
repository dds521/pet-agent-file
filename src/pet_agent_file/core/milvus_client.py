"""Milvus 云向量数据库访问

通过 MilvusClient 连接 Zilliz Cloud，用于向量存储与相似检索。
访问方式：在 .env 中配置 MILVUS_URI、MILVUS_TOKEN 后调用 get_milvus_client()。
"""
from typing import Optional

from pymilvus import MilvusClient

from pet_agent_file.config import settings


def get_milvus_client() -> MilvusClient:
    """获取 Milvus 云客户端实例

    需在 .env 中配置：
        MILVUS_URI: 集群端点，如 https://xxx.zillizcloud.com:19540
        MILVUS_TOKEN: API Key 或 username:password
        MILVUS_DB_NAME: 数据库名，默认 default
    """
    if not settings.MILVUS_URI or not settings.MILVUS_TOKEN:
        raise ValueError("请配置 MILVUS_URI 和 MILVUS_TOKEN")
    return MilvusClient(
        uri=settings.MILVUS_URI,
        token=settings.MILVUS_TOKEN,
        db_name=settings.MILVUS_DB_NAME,
    )
