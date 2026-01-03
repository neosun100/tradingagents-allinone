[English](#english) | [简体中文](#简体中文) | [繁體中文](#繁體中文) | [日本語](#日本語)

---

# English

# TradingAgents-CN All-in-One Docker

[![Docker](https://img.shields.io/badge/Docker-Ready-blue?logo=docker)](https://hub.docker.com/r/neosun/tradingagents-allinone)
[![License](https://img.shields.io/badge/License-Apache%202.0-blue.svg)](https://opensource.org/licenses/Apache-2.0)
[![Python](https://img.shields.io/badge/Python-3.10%2B-blue.svg)](https://www.python.org/)
[![Vue](https://img.shields.io/badge/Vue-3.x-green.svg)](https://vuejs.org/)

> 🚀 **All-in-One Docker Image** for TradingAgents-CN - Multi-Agent Stock Analysis Platform with UI, API & MCP Support

## ✨ Features

- 🤖 **Multi-Agent Analysis** - AI-powered stock analysis with multiple specialized agents
- 🌐 **Web UI** - Modern Vue 3 + Element Plus frontend
- 🔌 **RESTful API** - FastAPI backend with comprehensive endpoints
- 🔧 **MCP Support** - Model Context Protocol for AI assistant integration
- 📊 **Multi-Market** - Support for A-shares, HK stocks, and US stocks
- 🐳 **One-Click Deploy** - Single Docker image with all components

## 🚀 Quick Start

### Docker Run (Simplest)

```bash
# Pull and run
docker pull neosun/tradingagents-allinone:latest

docker run -d \
  --name tradingagents \
  -p 8088:8088 \
  -e MONGODB_HOST=your-mongodb-host \
  -e MONGODB_PORT=27017 \
  -e MONGODB_DATABASE=tradingagents \
  -e REDIS_HOST=your-redis-host \
  -e REDIS_PORT=6379 \
  -e JWT_SECRET=your-jwt-secret \
  neosun/tradingagents-allinone:latest
```

### Docker Compose (Recommended)

```yaml
version: '3.8'
services:
  tradingagents:
    image: neosun/tradingagents-allinone:latest
    ports:
      - "8088:8088"
    environment:
      MONGODB_HOST: mongodb
      MONGODB_PORT: "27017"
      MONGODB_DATABASE: tradingagents
      REDIS_HOST: redis
      REDIS_PORT: "6379"
      JWT_SECRET: your-secure-jwt-secret
    depends_on:
      - mongodb
      - redis

  mongodb:
    image: mongo:4.4
    environment:
      MONGO_INITDB_ROOT_USERNAME: admin
      MONGO_INITDB_ROOT_PASSWORD: your-password
    volumes:
      - mongodb_data:/data/db

  redis:
    image: redis:7-alpine
    command: redis-server --requirepass your-password
    volumes:
      - redis_data:/data

volumes:
  mongodb_data:
  redis_data:
```

```bash
docker-compose up -d
```

## 🔧 Configuration

### Environment Variables

| Variable | Description | Default |
|----------|-------------|---------|
| `MONGODB_HOST` | MongoDB host | localhost |
| `MONGODB_PORT` | MongoDB port | 27017 |
| `MONGODB_DATABASE` | Database name | tradingagents |
| `REDIS_HOST` | Redis host | localhost |
| `REDIS_PORT` | Redis port | 6379 |
| `JWT_SECRET` | JWT secret key | (required) |

### Ports

| Port | Service |
|------|---------|
| 8088 | Web UI + API (Nginx) |
| 8000 | Backend API (internal) |
| 3100 | MCP Server (internal) |

## 📖 Usage

### Web Interface
Access the web UI at `http://localhost:8088`

### API Endpoints
- Health Check: `GET /api/health`
- Stock Analysis: `POST /api/analysis/start`
- API Docs: `GET /api/docs`

### MCP Integration
Configure in your AI assistant:
```json
{
  "mcpServers": {
    "tradingagents": {
      "command": "docker",
      "args": ["exec", "-i", "tradingagents", "python", "mcp_server.py"]
    }
  }
}
```

## 🏗️ Tech Stack

- **Backend**: FastAPI + Uvicorn
- **Frontend**: Vue 3 + Vite + Element Plus
- **Database**: MongoDB + Redis
- **AI**: LangGraph + Multi-LLM Support
- **Container**: Docker + Supervisor + Nginx

## 📄 License

Apache 2.0 - See [LICENSE](LICENSE)

---

# 简体中文

# TradingAgents-CN 一体化 Docker 镜像

[![Docker](https://img.shields.io/badge/Docker-Ready-blue?logo=docker)](https://hub.docker.com/r/neosun/tradingagents-allinone)
[![License](https://img.shields.io/badge/License-Apache%202.0-blue.svg)](https://opensource.org/licenses/Apache-2.0)
[![Python](https://img.shields.io/badge/Python-3.10%2B-blue.svg)](https://www.python.org/)
[![Vue](https://img.shields.io/badge/Vue-3.x-green.svg)](https://vuejs.org/)

> 🚀 **一体化 Docker 镜像** - 包含 UI、API、MCP 的多智能体股票分析平台

## ✨ 功能特性

- 🤖 **多智能体分析** - AI 驱动的股票分析，包含多个专业智能体
- 🌐 **Web 界面** - 现代化 Vue 3 + Element Plus 前端
- 🔌 **RESTful API** - FastAPI 后端，提供完整 API
- 🔧 **MCP 支持** - 模型上下文协议，支持 AI 助手集成
- 📊 **多市场支持** - 支持 A 股、港股、美股
- 🐳 **一键部署** - 单一 Docker 镜像包含所有组件

## 🚀 快速开始

### Docker 运行（最简单）

```bash
# 拉取并运行
docker pull neosun/tradingagents-allinone:latest

docker run -d \
  --name tradingagents \
  -p 8088:8088 \
  -e MONGODB_HOST=your-mongodb-host \
  -e MONGODB_PORT=27017 \
  -e MONGODB_DATABASE=tradingagents \
  -e REDIS_HOST=your-redis-host \
  -e REDIS_PORT=6379 \
  -e JWT_SECRET=your-jwt-secret \
  neosun/tradingagents-allinone:latest
```

### Docker Compose（推荐）

```yaml
version: '3.8'
services:
  tradingagents:
    image: neosun/tradingagents-allinone:latest
    ports:
      - "8088:8088"
    environment:
      MONGODB_HOST: mongodb
      MONGODB_PORT: "27017"
      MONGODB_DATABASE: tradingagents
      REDIS_HOST: redis
      REDIS_PORT: "6379"
      JWT_SECRET: your-secure-jwt-secret
    depends_on:
      - mongodb
      - redis

  mongodb:
    image: mongo:4.4
    environment:
      MONGO_INITDB_ROOT_USERNAME: admin
      MONGO_INITDB_ROOT_PASSWORD: your-password
    volumes:
      - mongodb_data:/data/db

  redis:
    image: redis:7-alpine
    command: redis-server --requirepass your-password
    volumes:
      - redis_data:/data

volumes:
  mongodb_data:
  redis_data:
```

```bash
docker-compose up -d
```

## 🔧 配置说明

### 环境变量

| 变量 | 说明 | 默认值 |
|------|------|--------|
| `MONGODB_HOST` | MongoDB 主机 | localhost |
| `MONGODB_PORT` | MongoDB 端口 | 27017 |
| `MONGODB_DATABASE` | 数据库名 | tradingagents |
| `REDIS_HOST` | Redis 主机 | localhost |
| `REDIS_PORT` | Redis 端口 | 6379 |
| `JWT_SECRET` | JWT 密钥 | (必填) |

### 端口说明

| 端口 | 服务 |
|------|------|
| 8088 | Web UI + API (Nginx) |
| 8000 | 后端 API (内部) |
| 3100 | MCP 服务器 (内部) |

## 📖 使用方法

### Web 界面
访问 `http://localhost:8088`

### API 接口
- 健康检查: `GET /api/health`
- 股票分析: `POST /api/analysis/start`
- API 文档: `GET /api/docs`

### MCP 集成
在 AI 助手中配置：
```json
{
  "mcpServers": {
    "tradingagents": {
      "command": "docker",
      "args": ["exec", "-i", "tradingagents", "python", "mcp_server.py"]
    }
  }
}
```

## 🏗️ 技术栈

- **后端**: FastAPI + Uvicorn
- **前端**: Vue 3 + Vite + Element Plus
- **数据库**: MongoDB + Redis
- **AI**: LangGraph + 多 LLM 支持
- **容器**: Docker + Supervisor + Nginx

## 📄 许可证

Apache 2.0 - 详见 [LICENSE](LICENSE)

---

# 繁體中文

# TradingAgents-CN 一體化 Docker 映像

[![Docker](https://img.shields.io/badge/Docker-Ready-blue?logo=docker)](https://hub.docker.com/r/neosun/tradingagents-allinone)
[![License](https://img.shields.io/badge/License-Apache%202.0-blue.svg)](https://opensource.org/licenses/Apache-2.0)
[![Python](https://img.shields.io/badge/Python-3.10%2B-blue.svg)](https://www.python.org/)
[![Vue](https://img.shields.io/badge/Vue-3.x-green.svg)](https://vuejs.org/)

> 🚀 **一體化 Docker 映像** - 包含 UI、API、MCP 的多智能體股票分析平台

## ✨ 功能特性

- 🤖 **多智能體分析** - AI 驅動的股票分析，包含多個專業智能體
- 🌐 **Web 介面** - 現代化 Vue 3 + Element Plus 前端
- 🔌 **RESTful API** - FastAPI 後端，提供完整 API
- 🔧 **MCP 支援** - 模型上下文協議，支援 AI 助手整合
- 📊 **多市場支援** - 支援 A 股、港股、美股
- 🐳 **一鍵部署** - 單一 Docker 映像包含所有元件

## 🚀 快速開始

### Docker 執行（最簡單）

```bash
# 拉取並執行
docker pull neosun/tradingagents-allinone:latest

docker run -d \
  --name tradingagents \
  -p 8088:8088 \
  -e MONGODB_HOST=your-mongodb-host \
  -e MONGODB_PORT=27017 \
  -e MONGODB_DATABASE=tradingagents \
  -e REDIS_HOST=your-redis-host \
  -e REDIS_PORT=6379 \
  -e JWT_SECRET=your-jwt-secret \
  neosun/tradingagents-allinone:latest
```

### Docker Compose（推薦）

```yaml
version: '3.8'
services:
  tradingagents:
    image: neosun/tradingagents-allinone:latest
    ports:
      - "8088:8088"
    environment:
      MONGODB_HOST: mongodb
      MONGODB_PORT: "27017"
      MONGODB_DATABASE: tradingagents
      REDIS_HOST: redis
      REDIS_PORT: "6379"
      JWT_SECRET: your-secure-jwt-secret
    depends_on:
      - mongodb
      - redis

  mongodb:
    image: mongo:4.4
    environment:
      MONGO_INITDB_ROOT_USERNAME: admin
      MONGO_INITDB_ROOT_PASSWORD: your-password
    volumes:
      - mongodb_data:/data/db

  redis:
    image: redis:7-alpine
    command: redis-server --requirepass your-password
    volumes:
      - redis_data:/data

volumes:
  mongodb_data:
  redis_data:
```

```bash
docker-compose up -d
```

## 🔧 配置說明

### 環境變數

| 變數 | 說明 | 預設值 |
|------|------|--------|
| `MONGODB_HOST` | MongoDB 主機 | localhost |
| `MONGODB_PORT` | MongoDB 連接埠 | 27017 |
| `MONGODB_DATABASE` | 資料庫名稱 | tradingagents |
| `REDIS_HOST` | Redis 主機 | localhost |
| `REDIS_PORT` | Redis 連接埠 | 6379 |
| `JWT_SECRET` | JWT 金鑰 | (必填) |

## 📄 授權條款

Apache 2.0 - 詳見 [LICENSE](LICENSE)

---

# 日本語

# TradingAgents-CN オールインワン Docker

[![Docker](https://img.shields.io/badge/Docker-Ready-blue?logo=docker)](https://hub.docker.com/r/neosun/tradingagents-allinone)
[![License](https://img.shields.io/badge/License-Apache%202.0-blue.svg)](https://opensource.org/licenses/Apache-2.0)
[![Python](https://img.shields.io/badge/Python-3.10%2B-blue.svg)](https://www.python.org/)
[![Vue](https://img.shields.io/badge/Vue-3.x-green.svg)](https://vuejs.org/)

> 🚀 **オールインワン Docker イメージ** - UI、API、MCP を含むマルチエージェント株式分析プラットフォーム

## ✨ 機能

- 🤖 **マルチエージェント分析** - AI による株式分析、複数の専門エージェント搭載
- 🌐 **Web UI** - モダンな Vue 3 + Element Plus フロントエンド
- 🔌 **RESTful API** - FastAPI バックエンド
- 🔧 **MCP サポート** - AI アシスタント統合用モデルコンテキストプロトコル
- 📊 **マルチマーケット** - A株、香港株、米国株対応
- 🐳 **ワンクリックデプロイ** - 全コンポーネント含む単一 Docker イメージ

## 🚀 クイックスタート

### Docker 実行（最も簡単）

```bash
docker pull neosun/tradingagents-allinone:latest

docker run -d \
  --name tradingagents \
  -p 8088:8088 \
  -e MONGODB_HOST=your-mongodb-host \
  -e MONGODB_PORT=27017 \
  -e MONGODB_DATABASE=tradingagents \
  -e REDIS_HOST=your-redis-host \
  -e REDIS_PORT=6379 \
  -e JWT_SECRET=your-jwt-secret \
  neosun/tradingagents-allinone:latest
```

### Docker Compose（推奨）

```bash
docker-compose up -d
```

## 🔧 設定

### 環境変数

| 変数 | 説明 | デフォルト |
|------|------|-----------|
| `MONGODB_HOST` | MongoDB ホスト | localhost |
| `MONGODB_PORT` | MongoDB ポート | 27017 |
| `MONGODB_DATABASE` | データベース名 | tradingagents |
| `REDIS_HOST` | Redis ホスト | localhost |
| `REDIS_PORT` | Redis ポート | 6379 |
| `JWT_SECRET` | JWT シークレット | (必須) |

## 📄 ライセンス

Apache 2.0 - [LICENSE](LICENSE) を参照

---

## ⭐ Star History

[![Star History Chart](https://api.star-history.com/svg?repos=neosun100/tradingagents-allinone&type=Date)](https://star-history.com/#neosun100/tradingagents-allinone)

## 📱 关注公众号 / Follow Us

![公众号](https://img.aws.xin/uPic/扫码_搜索联合传播样式-标准色版.png)
