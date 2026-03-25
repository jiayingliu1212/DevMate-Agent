# DevMate —— 本地工业级 AI Coding Agent

DevMate 是一个面向工程实践设计的 **本地 AI 编程智能体系统**。
项目目标是构建具备真实生产环境特征的 Agent 架构，使大语言模型能够完成：

* 任务理解与规划
* 工具调用
* 本地知识检索
* 代码生成与工程落地
* 多步自主执行

---

## 项目整体能力

### 一、本地大模型推理 Agent

* 基于 Ollama 部署 Qwen2.5-7B 模型
* ReAct 推理模式实现任务分解与决策
* 支持多工具选择与链式推理执行
* 支持多轮任务状态管理
---

### 二、MCP 工具调用体系

* 基于 FastAPI 构建 Streamable HTTP MCP Server
* 接入 Tavily Web Search 实现实时联网能力
* 统一工具调用协议，解耦模型与工具实现
* 支持多工具扩展与标准化接入

该体系使 Agent 具备真实环境信息获取能力。

---

### 三、本地 RAG 知识增强系统

* 文档加载与分块处理（Recursive Chunking）
* 向量化建模与 Chroma 持久化存储
* 语义检索增强 Agent 推理上下文
* 支持工程知识库构建与持续扩展

实现了企业级 AI 应用中常见的「私有知识增强」能力。

---

### 四、Workspace Coding Agent 能力

* 工程目录结构感知
* 自动创建文件与编辑代码
* 项目级代码生成能力
* 安全工作区路径控制

该模块使 Agent 能够直接生成可运行工程项目。

---

### 五、Skills 记忆与能力进化系统

* 自动学习历史任务解决方案
* 向量语义检索技能记忆
* 推理阶段动态注入技能上下文
* 支持 Agent 能力持续进化

实现从「一次性回答模型」向「可成长 Agent」的工程跃迁。

---

### 六、自主执行循环机制

系统实现完整 Agent Runtime Loop：

任务理解
→ 规划执行
→ 工具调用
→ 观察反馈
→ 再次决策

支持复杂多步开发任务自动完成。

---

### 七、Docker 工程化部署

* 完整容器化运行环境
* 支持本地私有化部署
* 可复现 AI Agent 工程运行体系
* 接近真实企业级 AI 应用部署模式

---

## 工程目录结构

```
src/devmate/

agent/        智能体推理与规划核心  
tools/        MCP 与 RAG 工具封装  
rag/          文档解析与向量检索  
skills/       Agent 技能记忆系统  
mcp/          工具服务端实现  
runtime/      配置加载与日志系统  
cli/          命令行入口  
```

---

## 快速启动

### 1 安装依赖

```
uv sync
```

### 2 启动本地模型

```
ollama run qwen2.5:7b-instruct
```

### 3 启动 MCP 工具服务

```
uv run uvicorn devmate.mcp.server:app --reload --app-dir src
```

### 4 启动 Coding Agent

```
uv run --directory src python -m devmate.cli.main
```

示例输入：

```
帮我构建一个 FastAPI 用户系统
```

Agent 将自动：

* 进行任务规划
* 检索知识
* 生成工程代码
* 创建可运行项目结构

---

## Docker 部署运行

### 1 构建镜像
在项目根目录执行：

```
docker compose build
```

### 2 启动服务

```
docker compose up -d
```

### 3 进入 Agent 容器交互

```
docker exec -it devmate-agent bash
```

然后运行：
```
uv run python -m devmate.cli.main
```
即可开始使用 Coding Agent。

### 4 停止服务

```
docker compose down
```

## 项目工程价值

该项目重点展示：

* AI Agent 系统架构设计能力
* 本地大模型工程化落地能力
* RAG 企业级知识系统构建能力
* Tool-Augmented 推理架构实践经验
* 工业级 Python 项目结构设计能力

适用于：

AI 应用工程岗位
Agent 系统工程岗位
大模型工程化岗位

---

## 作者

刘嘉颖
利兹大学 计算机科学硕士

研究方向：

AI Agent 系统
RAG 架构
大模型工程化
自主编程智能体

---
