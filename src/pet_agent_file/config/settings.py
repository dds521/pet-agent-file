"""应用配置

从环境变量和 .env 文件加载配置，支持 Docker 与本地开发。
配置项可通过环境变量覆盖，例如 MYSQL_HOST、CELERY_BROKER_URL 等。
"""
from pydantic_settings import BaseSettings
from functools import lru_cache


class Settings(BaseSettings):
    """应用配置项"""

    # 应用
    APP_NAME: str = "pet-agent-file"
    DEBUG: bool = False

    # API Key 鉴权
    API_KEY_ENABLED: bool = True
    API_KEY_HEADER: str = "X-API-Key"
    API_KEYS: str = ""  # 合法 Key，逗号分隔，如 key1,key2
    API_KEY_BLACKLIST: str = ""  # 黑名单 Key，逗号分隔
    API_KEY_EXEMPT_PATHS: str = "/api/v1/health,/docs,/redoc,/openapi.json"

    # Redis
    REDIS_URL: str = "redis://localhost:6379/0"
    CELERY_BROKER_URL: str = "redis://localhost:6379/0"
    CELERY_RESULT_BACKEND: str = "redis://localhost:6379/1"

    # Milvus 云（向量数据库）
    # 真实连接信息通过环境变量或 .env 配置，避免在代码中重复维护或泄露
    MILVUS_URI: str = ""  # 集群端点，如 https://xxx.zillizcloud.com:19540
    MILVUS_TOKEN: str = ""  # API Key 或 username:password
    MILVUS_DB_NAME: str = "default"

    # MySQL（默认开发配置，真实环境建议通过环境变量覆盖）
    MYSQL_HOST: str = "localhost"
    MYSQL_PORT: int = 3306
    MYSQL_USER: str = "pet_agent"
    MYSQL_PASSWORD: str = "pet_agent123"
    MYSQL_DATABASE: str = "pet_agent_file"

    @property
    def MYSQL_URI(self) -> str:
        """SQLAlchemy 使用的 MySQL 连接 URI"""
        return (
            f"mysql+pymysql://{self.MYSQL_USER}:{self.MYSQL_PASSWORD}"
            f"@{self.MYSQL_HOST}:{self.MYSQL_PORT}/{self.MYSQL_DATABASE}"
        )

    class Config:
        env_file = ".env"
        extra = "ignore"


@lru_cache
def get_settings() -> Settings:
    """获取单例配置"""
    return Settings()


settings = get_settings()
