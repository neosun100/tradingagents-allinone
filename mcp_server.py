#!/usr/bin/env python3
"""
TradingAgents-CN MCP Server
Model Context Protocol 服务器，提供程序化访问接口

功能:
- 股票分析工具
- 数据查询工具
- 系统状态查询
"""

import os
import sys
import asyncio
import httpx
from typing import Optional, Dict, Any, List
from datetime import datetime

# 添加项目路径
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

try:
    from fastmcp import FastMCP
except ImportError:
    print("请安装 fastmcp: pip install fastmcp")
    sys.exit(1)

# 创建 MCP 服务器
mcp = FastMCP("TradingAgents-CN")

# 后端 API 地址
API_BASE = os.getenv("API_BASE_URL", "http://127.0.0.1:8000")


async def _api_request(method: str, endpoint: str, **kwargs) -> Dict[str, Any]:
    """发送 API 请求"""
    async with httpx.AsyncClient(timeout=300.0) as client:
        url = f"{API_BASE}{endpoint}"
        response = await client.request(method, url, **kwargs)
        if response.status_code == 200:
            return response.json()
        return {"error": f"API error: {response.status_code}", "detail": response.text}


@mcp.tool()
async def analyze_stock(
    stock_code: str,
    research_depth: int = 3,
    market_type: str = "A"
) -> Dict[str, Any]:
    """
    分析股票
    
    Args:
        stock_code: 股票代码 (如 000001, 600519, AAPL)
        research_depth: 研究深度 1-5，默认3
        market_type: 市场类型 A/HK/US，默认A股
    
    Returns:
        分析结果，包含基本面、技术面、新闻等分析
    """
    try:
        result = await _api_request(
            "POST",
            "/api/analysis/analyze",
            json={
                "stock_code": stock_code,
                "research_depth": research_depth,
                "market_type": market_type
            }
        )
        return {"status": "success", "result": result}
    except Exception as e:
        return {"status": "error", "error": str(e)}


@mcp.tool()
async def get_stock_info(stock_code: str, market_type: str = "A") -> Dict[str, Any]:
    """
    获取股票基本信息
    
    Args:
        stock_code: 股票代码
        market_type: 市场类型 A/HK/US
    
    Returns:
        股票基本信息
    """
    try:
        result = await _api_request(
            "GET",
            f"/api/stocks/{stock_code}",
            params={"market_type": market_type}
        )
        return {"status": "success", "data": result}
    except Exception as e:
        return {"status": "error", "error": str(e)}


@mcp.tool()
async def get_stock_quotes(stock_code: str, market_type: str = "A") -> Dict[str, Any]:
    """
    获取股票实时行情
    
    Args:
        stock_code: 股票代码
        market_type: 市场类型 A/HK/US
    
    Returns:
        实时行情数据
    """
    try:
        result = await _api_request(
            "GET",
            f"/api/stocks/{stock_code}/quotes",
            params={"market_type": market_type}
        )
        return {"status": "success", "data": result}
    except Exception as e:
        return {"status": "error", "error": str(e)}


@mcp.tool()
async def search_stocks(
    keyword: str,
    market_type: str = "A",
    limit: int = 20
) -> Dict[str, Any]:
    """
    搜索股票
    
    Args:
        keyword: 搜索关键词（股票代码或名称）
        market_type: 市场类型 A/HK/US
        limit: 返回数量限制
    
    Returns:
        匹配的股票列表
    """
    try:
        result = await _api_request(
            "GET",
            "/api/stocks/search",
            params={
                "keyword": keyword,
                "market_type": market_type,
                "limit": limit
            }
        )
        return {"status": "success", "data": result}
    except Exception as e:
        return {"status": "error", "error": str(e)}


@mcp.tool()
async def get_analysis_reports(
    stock_code: Optional[str] = None,
    market_type: str = "A",
    limit: int = 10
) -> Dict[str, Any]:
    """
    获取分析报告列表
    
    Args:
        stock_code: 股票代码（可选，不填则获取所有）
        market_type: 市场类型
        limit: 返回数量
    
    Returns:
        分析报告列表
    """
    try:
        params = {"market_type": market_type, "limit": limit}
        if stock_code:
            params["stock_code"] = stock_code
        result = await _api_request("GET", "/api/reports", params=params)
        return {"status": "success", "data": result}
    except Exception as e:
        return {"status": "error", "error": str(e)}


@mcp.tool()
async def get_system_health() -> Dict[str, Any]:
    """
    获取系统健康状态
    
    Returns:
        系统健康状态信息
    """
    try:
        result = await _api_request("GET", "/api/health")
        return {"status": "success", "data": result}
    except Exception as e:
        return {"status": "error", "error": str(e)}


@mcp.tool()
async def get_llm_providers() -> Dict[str, Any]:
    """
    获取可用的 LLM 提供商列表
    
    Returns:
        LLM 提供商配置信息
    """
    try:
        result = await _api_request("GET", "/api/config/llm-providers")
        return {"status": "success", "data": result}
    except Exception as e:
        return {"status": "error", "error": str(e)}


@mcp.tool()
async def get_data_sources() -> Dict[str, Any]:
    """
    获取数据源状态
    
    Returns:
        数据源配置和状态信息
    """
    try:
        result = await _api_request("GET", "/api/config/data-sources")
        return {"status": "success", "data": result}
    except Exception as e:
        return {"status": "error", "error": str(e)}


@mcp.tool()
async def screen_stocks(
    market_type: str = "A",
    pe_min: Optional[float] = None,
    pe_max: Optional[float] = None,
    pb_min: Optional[float] = None,
    pb_max: Optional[float] = None,
    roe_min: Optional[float] = None,
    limit: int = 50
) -> Dict[str, Any]:
    """
    股票筛选
    
    Args:
        market_type: 市场类型 A/HK/US
        pe_min: 最小市盈率
        pe_max: 最大市盈率
        pb_min: 最小市净率
        pb_max: 最大市净率
        roe_min: 最小ROE
        limit: 返回数量
    
    Returns:
        符合条件的股票列表
    """
    try:
        params = {"market_type": market_type, "limit": limit}
        if pe_min is not None:
            params["pe_min"] = pe_min
        if pe_max is not None:
            params["pe_max"] = pe_max
        if pb_min is not None:
            params["pb_min"] = pb_min
        if pb_max is not None:
            params["pb_max"] = pb_max
        if roe_min is not None:
            params["roe_min"] = roe_min
        
        result = await _api_request("GET", "/api/screening/filter", params=params)
        return {"status": "success", "data": result}
    except Exception as e:
        return {"status": "error", "error": str(e)}


if __name__ == "__main__":
    print("Starting TradingAgents-CN MCP Server...")
    print(f"API Base: {API_BASE}")
    mcp.run()
