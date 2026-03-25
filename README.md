# 简历优化 AI Agent 项目

一个从零构建的全栈 AI 简历优化系统，集成本地 Ollama 模型。
目前start.py可以启动后台，Windows环境下前端需要手动用命令行自行启动。

## 项目结构

```
resume_optimizer/
├── backend/
│   ├── main.py              # FastAPI 后端服务
│   └── requirements.txt     # Python 依赖
├── frontend/
│   ├── package.json         # 前端依赖配置
│   ├── index.html           # 入口HTML
│   └── vite.config.js       # Vite 配置
└── README.md               # 项目说明
```

## 功能特性

- 🤖 AI 智能简历优化
- 📊 简历评分系统
- 🎯 按职位/领域定制优化
- 💡 具体优化建议
- 📈 优化前后对比
- 🔄 实时交互界面

## 快速开始

### 前置要求

1. Python 3.9
2. Node.js 20.20.1
3. Ollama 已安装并运行
4. 已下载 qwen2.5 模型（运行：`ollama pull qwen2.5`）

### 后端启动

```bash
cd backend
pip install -r requirements.txt
python main.py
```

后端服务将在 `http://localhost:8000` 启动

### 前端启动

```bash
cd frontend
npm install
npm run dev
```

前端服务将在 `http://localhost:5173` 启动

## API 端点

- `POST /optimize` - 简历优化
- `GET /health` - 健康检查
- `GET /` - 服务状态

## 技术栈

**后端：**
- FastAPI
- Ollama Python SDK
- Pydantic

**前端：**
- React
- Vite
- TailwindCSS
- Axios

## 使用说明

1. 在前端界面输入简历内容
2. 可选：填写目标职位和重点关注领域
3. 选择输出模板（可选）并点击开始优化简历
4. 查看优化结果、建议和改进部分
5、可复制对应内容或导出成word或pdf格式下载到本地
