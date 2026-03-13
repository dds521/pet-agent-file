# pet-agent-file 架构概要

## 技术栈
- **Web**：FastAPI
- **任务队列**：Celery + Redis（由外部提供）
- **向量数据库**：Milvus 云（Zilliz Cloud）
- **AI/RAG**：LangChain、LlamaIndex
- **文档解析**：python-docx、openpyxl、mistune

## 中间件
Redis、MySQL、Celery Worker 由部署环境提供，本项目中不启动。

## Milvus 云访问
配置 `MILVUS_URI`、`MILVUS_TOKEN`、`MILVUS_DB_NAME`，通过 `pet_agent_file.core.get_milvus_client()` 获取客户端。
## 统一响应格式
所有 API 返回 `{ code, message, data }` 结构，便于 Java 等客户端解析。`code=0` 表示成功。

