#!/bin/bash
# TradingAgents-CN All-in-One 一键启动脚本
# 功能：自动检测环境、配置并启动服务

set -e

# 颜色定义
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
NC='\033[0m'

# 项目目录
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
cd "$SCRIPT_DIR"

# 默认端口
DEFAULT_PORT=8088

echo -e "${BLUE}╔════════════════════════════════════════════════════════════╗${NC}"
echo -e "${BLUE}║     TradingAgents-CN All-in-One Docker 启动脚本           ║${NC}"
echo -e "${BLUE}╚════════════════════════════════════════════════════════════╝${NC}"
echo ""

# 检查 Docker
check_docker() {
    if ! command -v docker &> /dev/null; then
        echo -e "${RED}❌ Docker 未安装，请先安装 Docker${NC}"
        exit 1
    fi
    
    if ! docker info &> /dev/null; then
        echo -e "${RED}❌ Docker 服务未运行，请启动 Docker${NC}"
        exit 1
    fi
    
    echo -e "${GREEN}✓ Docker 环境正常${NC}"
}

# 检查 docker-compose
check_compose() {
    if command -v docker-compose &> /dev/null; then
        COMPOSE_CMD="docker-compose"
    elif docker compose version &> /dev/null; then
        COMPOSE_CMD="docker compose"
    else
        echo -e "${RED}❌ docker-compose 未安装${NC}"
        exit 1
    fi
    echo -e "${GREEN}✓ Docker Compose 可用${NC}"
}

# 检查端口
check_port() {
    local port=$1
    if ss -tlnp 2>/dev/null | grep -q ":${port} " || netstat -tlnp 2>/dev/null | grep -q ":${port} "; then
        return 1
    fi
    return 0
}

# 查找可用端口
find_available_port() {
    local port=$DEFAULT_PORT
    while ! check_port $port; do
        echo -e "${YELLOW}⚠ 端口 $port 已被占用${NC}"
        port=$((port + 1))
        if [ $port -gt 9000 ]; then
            echo -e "${RED}❌ 无法找到可用端口${NC}"
            exit 1
        fi
    done
    echo $port
}

# 创建环境文件
setup_env() {
    if [ ! -f ".env.allinone" ]; then
        if [ -f ".env.allinone.example" ]; then
            cp .env.allinone.example .env.allinone
            echo -e "${GREEN}✓ 已创建 .env.allinone 配置文件${NC}"
        fi
    fi
    
    # 设置端口
    export PORT=$(find_available_port)
    echo -e "${GREEN}✓ 使用端口: $PORT${NC}"
}

# 创建必要目录
setup_dirs() {
    mkdir -p logs data config
    mkdir -p /tmp/tradingagents
    echo -e "${GREEN}✓ 目录结构已创建${NC}"
}

# 构建镜像
build_image() {
    echo -e "${BLUE}📦 构建 Docker 镜像...${NC}"
    docker build -f Dockerfile.allinone -t tradingagents-allinone:latest .
    echo -e "${GREEN}✓ 镜像构建完成${NC}"
}

# 启动服务
start_services() {
    echo -e "${BLUE}🚀 启动服务...${NC}"
    
    # 停止旧容器
    docker rm -f tradingagents-allinone 2>/dev/null || true
    
    # 启动新容器
    docker run -d \
        --name tradingagents-allinone \
        -p 0.0.0.0:${PORT}:8088 \
        -v "$(pwd)/logs:/app/logs" \
        -v "$(pwd)/data:/app/data" \
        -v "$(pwd)/config:/app/config" \
        -v "/tmp/tradingagents:/tmp/tradingagents" \
        --env-file .env.allinone \
        --restart unless-stopped \
        tradingagents-allinone:latest
    
    echo -e "${GREEN}✓ 服务已启动${NC}"
}

# 等待服务就绪
wait_for_service() {
    echo -e "${BLUE}⏳ 等待服务就绪...${NC}"
    local max_wait=120
    local waited=0
    
    while [ $waited -lt $max_wait ]; do
        if curl -s "http://localhost:${PORT}/api/health" > /dev/null 2>&1; then
            echo -e "${GREEN}✓ 服务已就绪${NC}"
            return 0
        fi
        sleep 2
        waited=$((waited + 2))
        echo -ne "\r⏳ 已等待 ${waited}s..."
    done
    
    echo -e "${YELLOW}⚠ 服务启动超时，请检查日志${NC}"
    return 1
}

# 显示访问信息
show_info() {
    local ip=$(hostname -I 2>/dev/null | awk '{print $1}' || echo "localhost")
    
    echo ""
    echo -e "${GREEN}╔════════════════════════════════════════════════════════════╗${NC}"
    echo -e "${GREEN}║                    🎉 启动成功！                           ║${NC}"
    echo -e "${GREEN}╚════════════════════════════════════════════════════════════╝${NC}"
    echo ""
    echo -e "${BLUE}📊 Web UI:${NC}      http://${ip}:${PORT}"
    echo -e "${BLUE}📡 API 文档:${NC}    http://${ip}:${PORT}/docs"
    echo -e "${BLUE}🔧 健康检查:${NC}    http://${ip}:${PORT}/api/health"
    echo ""
    echo -e "${YELLOW}📝 MCP 配置:${NC}"
    echo '{'
    echo '  "mcpServers": {'
    echo '    "tradingagents": {'
    echo '      "command": "docker",'
    echo "      \"args\": [\"exec\", \"-i\", \"tradingagents-allinone\", \"python\", \"mcp_server.py\"]"
    echo '    }'
    echo '  }'
    echo '}'
    echo ""
    echo -e "${BLUE}📋 常用命令:${NC}"
    echo "  查看日志: docker logs -f tradingagents-allinone"
    echo "  停止服务: docker stop tradingagents-allinone"
    echo "  重启服务: docker restart tradingagents-allinone"
    echo ""
}

# 主流程
main() {
    check_docker
    check_compose
    setup_env
    setup_dirs
    build_image
    start_services
    wait_for_service
    show_info
}

main "$@"
