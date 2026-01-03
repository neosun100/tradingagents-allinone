# TradingAgents-CN MCP 使用指南

## 概述

TradingAgents-CN 提供 MCP (Model Context Protocol) 接口，允许 AI 助手直接调用股票分析功能。

## 可用工具

### 1. analyze_stock - 股票分析
分析指定股票，返回基本面、技术面、新闻等综合分析结果。

**参数:**
- `stock_code` (必需): 股票代码，如 "000001", "600519", "AAPL"
- `research_depth` (可选): 研究深度 1-5，默认 3
- `market_type` (可选): 市场类型 "A"/"HK"/"US"，默认 "A"

**示例:**
```python
result = await analyze_stock(
    stock_code="000001",
    research_depth=3,
    market_type="A"
)
```

### 2. get_stock_info - 获取股票信息
获取股票基本信息，包括名称、行业、市值等。

**参数:**
- `stock_code` (必需): 股票代码
- `market_type` (可选): 市场类型

### 3. get_stock_quotes - 获取实时行情
获取股票实时价格、涨跌幅等行情数据。

**参数:**
- `stock_code` (必需): 股票代码
- `market_type` (可选): 市场类型

### 4. search_stocks - 搜索股票
根据关键词搜索股票。

**参数:**
- `keyword` (必需): 搜索关键词
- `market_type` (可选): 市场类型
- `limit` (可选): 返回数量，默认 20

### 5. get_analysis_reports - 获取分析报告
获取历史分析报告列表。

**参数:**
- `stock_code` (可选): 股票代码，不填则获取所有
- `market_type` (可选): 市场类型
- `limit` (可选): 返回数量，默认 10

### 6. screen_stocks - 股票筛选
根据财务指标筛选股票。

**参数:**
- `market_type` (可选): 市场类型
- `pe_min/pe_max` (可选): 市盈率范围
- `pb_min/pb_max` (可选): 市净率范围
- `roe_min` (可选): 最小 ROE
- `limit` (可选): 返回数量

### 7. get_system_health - 系统健康检查
获取系统运行状态。

### 8. get_llm_providers - 获取 LLM 提供商
获取可用的 LLM 提供商配置。

### 9. get_data_sources - 获取数据源状态
获取数据源配置和状态信息。

## MCP 配置

### Claude Desktop 配置

在 `claude_desktop_config.json` 中添加:

```json
{
  "mcpServers": {
    "tradingagents": {
      "command": "docker",
      "args": ["exec", "-i", "tradingagents-allinone", "python", "mcp_server.py"]
    }
  }
}
```

### 本地开发配置

```json
{
  "mcpServers": {
    "tradingagents": {
      "command": "python",
      "args": ["/path/to/TradingAgents-CN/mcp_server.py"],
      "env": {
        "API_BASE_URL": "http://localhost:8088"
      }
    }
  }
}
```

## 与 API 的区别

| 特性 | MCP | REST API |
|------|-----|----------|
| 访问方式 | AI 助手直接调用 | HTTP 请求 |
| 认证 | 无需认证 | 需要 JWT Token |
| 适用场景 | AI 对话集成 | 程序化访问 |
| 返回格式 | 结构化 Dict | JSON |

## 注意事项

1. MCP 服务器需要后端 API 服务正常运行
2. 分析任务可能需要较长时间（1-5分钟）
3. 建议在分析前先检查系统健康状态
4. 股票代码格式：A股6位数字，港股5位数字，美股字母代码
