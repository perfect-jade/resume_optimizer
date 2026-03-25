# 部署指南

## 前置要求检查清单

### 1. Ollama 安装和配置

**安装 Ollama:**
- macOS: `brew install ollama`
- Linux: `curl -fsSL https://ollama.com/install.sh | sh`
- Windows: 从 https://ollama.com/download 下载安装

**启动 Ollama 服务:**
```bash
# macOS/Linux
ollama serve

# Windows
# 直接启动 Ollama 应用程序即可
```

**下载 qwen2.5 模型:**
```bash
ollama pull qwen2.5
```

**验证 Ollama:**
```bash
# 检查服务状态
curl http://localhost:11434/api/tags

# 测试模型
ollama run qwen2.5 "Hello"
```

### 2. Python 环境准备

**检查 Python 版本:**
```bash
python --version
# 需要 Python 3.9
```

**创建虚拟环境（推荐）:**
```bash
# 创建虚拟环境
python -m venv venv

# 激活虚拟环境
# macOS/Linux:
source venv/bin/activate

# Windows:
venv\Scripts\activate
```

### 3. Node.js 环境准备

**检查 Node.js 版本:**
```bash
node --version
# 需要 Node.js 20.20.1
npm --version
```

## 快速启动

### 方法一：使用一键启动脚本（推荐）

```bash
cd resume_optimizer
python start.py
```

脚本会自动：
- 检查 Ollama 服务状态
- 检查 qwen2.5 模型是否已下载
- 安装 Python 和 Node.js 依赖
- 启动后端和前端服务

### 方法二：手动启动

**启动后端:**
```bash
cd backend
pip install -r requirements.txt
python main.py
```

**启动前端（新开一个终端）:**
```bash
cd frontend
npm install
npm run dev
```

## 访问地址

- 前端界面: http://localhost:5173
- 后端 API: http://localhost:8000
- API 文档: http://localhost:8000/docs

## 故障排除

### 问题1: Ollama 连接失败

**症状：** 前端显示 "Ollama 未连接"

**解决方案:**
1. 确认 Ollama 服务正在运行
2. 检查端口 11434 是否被占用
3. 在终端运行: `curl http://localhost:11434/api/tags`

### 问题2: Python 依赖安装失败

**症状：** `pip install` 报错

**解决方案:**
1. 升级 pip: `pip install --upgrade pip`
2. 使用国内镜像: `pip install -r requirements.txt -i https://pypi.tuna.tsinghua.edu.cn/simple`

### 问题3: Node.js 依赖安装失败

**症状：** `npm install` 报错

**解决方案:**
1. 清除缓存: `npm cache clean --force`
2. 使用国内镜像: `npm install --registry=https://registry.npmmirror.com`

### 问题4: 端口被占用

**症状：** 启动时提示端口已被使用

**解决方案:**
- 修改 `backend/main.py` 中的端口号
- 修改 `frontend/vite.config.js` 中的端口号
- 或终止占用端口的进程

## 生产部署

### 使用 Gunicorn 部署后端

```bash
cd backend
pip install gunicorn
gunicorn -w 4 -k uvicorn.workers.UvicornWorker main:app --bind 0.0.0.0:8000
```

### 使用 Nginx 反向代理

配置示例:
```nginx
server {
    listen 80;
    server_name your-domain.com;

    location / {
        proxy_pass http://localhost:5173;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
    }

    location /api {
        proxy_pass http://localhost:8000;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
    }
}
```

### 使用 Docker 部署

```dockerfile
# Dockerfile 示例
FROM python:3.9-slim

WORKDIR /app

# 安装 Python 依赖
COPY backend/requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# 复制后端代码
COPY backend/ .

# 暴露端口
EXPOSE 8000

# 启动服务
CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]
```

## 性能优化建议

1. **后端优化:**
   - 使用 Gunicorn 多进程部署
   - 启用响应压缩
   - 使用 Redis 缓存常用优化结果

2. **Ollama 优化:**
   - 根据硬件选择合适的模型量化版本
   - 调整 Ollama 的内存和线程配置

3. **前端优化:**
   - 构建生产版本: `npm run build`
   - 使用 CDN 加速静态资源
   - 启用浏览器缓存

## 安全建议

1. 在生产环境中不要使用 `allow_origins=["*"]`
2. 添加 API 认证和限流
3. 对用户输入进行严格验证
4. 定期更新依赖包
5. 使用 HTTPS 加密通信
