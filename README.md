# pet-agent-file

宠物知识库智能化平台 · 基于 Python 技术栈，支持文档解析、向量化与 RAG 检索。

## 技术栈

- **Web**：FastAPI
- **任务队列**：Celery + Redis
- **向量数据库**：Milvus 云（Zilliz Cloud）
- **AI/RAG**：LangChain、LlamaIndex
- **文档解析**：python-docx、openpyxl、mistune
- **中间件**：Redis、MySQL（由外部环境提供，本项目中不启动）

## 项目结构

```
pet-agent-file/
├── docs/
│   ├── ARCHITECTURE.md      # 架构概要
│   └── 技术架构分析.md      # 详细技术选型分析
├── src/pet_agent_file/
│   ├── api/v1/              # API 路由
│   ├── api/schemas/          # 统一响应等模型
│   ├── config/              # 配置
│   ├── core/                # 核心模块（含 Milvus 客户端）
│   ├── services/            # 业务服务
│   ├── tasks/               # Celery 任务
│   └── utils/               # 工具
├── requirements.txt
└── README.md
```

## 快速开始

### 1. 创建虚拟环境并安装依赖

```bash
python -m venv .venv
source .venv/bin/activate   # Windows: .venv\\Scripts\\activate
pip install -r requirements.txt
```

### 2. 配置环境变量

复制 `.env.example` 为 `.env` 并修改：

```bash
cp .env.example .env
```

**Milvus 云**：从 Zilliz Cloud 控制台获取集群端点与 API Key，配置 `MILVUS_URI`、`MILVUS_TOKEN`。

### 3. 运行 FastAPI

（Redis、MySQL、Celery 等中间件需在外部环境中已启动）

```bash
PYTHONPATH=src uvicorn pet_agent_file.main:app --reload --host 0.0.0.0 --port 8000
```

- API 文档：http://localhost:8000/docs
- 健康检查：http://localhost:8000/api/v1/health

## API Key 鉴权

请求需在 Header 中携带 `X-API-Key`，非法或黑名单 Key 将被拒绝。

| 环境变量 | 说明 |
|----------|------|
| API_KEY_ENABLED | 是否启用鉴权，默认 true |
| API_KEYS | 合法 Key，逗号分隔 |
| API_KEY_BLACKLIST | 黑名单 Key，逗号分隔 |
| API_KEY_EXEMPT_PATHS | 免鉴权路径，逗号分隔 |

健康检查 `/api/v1/health` 默认免鉴权。

## Milvus 云访问方式

在 `.env` 中配置：

| 变量 | 说明 |
|------|------|
| MILVUS_URI | 集群端点，如 `https://xxx.zillizcloud.com:19540` |
| MILVUS_TOKEN | API Key 或 `username:password` |
| MILVUS_DB_NAME | 数据库名，默认 `default` |

代码中通过 `pet_agent_file.core.get_milvus_client()` 获取 MilvusClient 实例。

## 环境变量一览

| 变量 | 说明 |
|------|------|
| MILVUS_URI | Milvus 云集群端点 |
| MILVUS_TOKEN | Milvus 云认证 Token |
| REDIS_URL | Redis 连接 |
| CELERY_BROKER_URL | Celery Broker |
| MYSQL_HOST | MySQL 主机 |
| MYSQL_DATABASE | 数据库名 |

## 输出情况说明

| 产出 | 说明 |
|------|------|
| 技术架构文档 | `docs/技术架构分析.md`、`docs/ARCHITECTURE.md` |
| API Key 鉴权 | 请求头 X-API-Key，支持黑名单 |
| 统一响应格式 | `{ code, message, data }`，所有接口一致 |
| 健康检查 API | `GET /api/v1/health`、`GET /api/v1/health/ready` |
| API 文档 | http://localhost:8000/docs |
| Milvus 客户端 | `pet_agent_file.core.get_milvus_client()`
