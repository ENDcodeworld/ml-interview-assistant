# 🤖 ML-Interview-Assistant

> AI-Powered Interview Assistant — 智能面试助手，助你斩获Offer

[![Stars](https://img.shields.io/github/stars/ENDcodeworld/ml-interview-assistant?style=social)](https://github.com/ENDcodeworld/ml-interview-assistant/stargazers)
[![Python](https://img.shields.io/badge/Python-3.9+-blue.svg)](https://python.org)
[![License](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)

---

## 🎯 项目简介

ML-Interview-Assistant 是一个基于机器学习的智能面试辅助系统，支持：

- 📝 **题库管理** — 覆盖算法/机器学习/系统设计高频题
- 🎤 **AI模拟面试** — GPT风格对话，实时评估回答
- 📊 **表现分析** — 多维度评估面试表现
- 🔄 **错题复习** — 智能生成复习计划

---

## ✨ 核心功能

| 模块 | 功能 |
|------|------|
| `question_bank` | 面试题库管理（算法/ML/SQL/系统设计） |
| `ai_interviewer` | AI模拟面试官，智能追问 |
| `performance_tracker` | 面试表现追踪与可视化 |
| `resume_optimizer` | 简历关键词优化建议 |

---

## 🛠️ 技术栈

```
后端: Python 3.9+ | FastAPI | PyTorch
前端: React + TypeScript
数据库: SQLite (开发) | PostgreSQL (生产)
AI模型: GPT-Neo / LLaMA / 本地模型支持
```

---

## 🚀 快速开始

### 安装

```bash
git clone https://github.com/ENDcodeworld/ml-interview-assistant.git
cd ml-interview-assistant
pip install -r requirements.txt
```

### 运行

```bash
# 启动后端API
python src/api/main.py

# 启动前端
cd src/web && npm install && npm run dev
```

---

## 📂 项目结构

```
ml-interview-assistant/
├── src/
│   ├── api/              # FastAPI 后端
│   ├── core/             # 核心逻辑
│   ├── models/           # ML模型
│   ├── data/             # 题库数据
│   └── web/              # React前端
├── tests/                # 单元测试
├── docs/                 # 文档
└── README.md
```

---

## 📈 支持的面试类型

- 🧠 **机器学习/深度学习**
- 💻 **算法与数据结构**
- 🗄️ **SQL与数据库**
- 🏗️ **系统设计**
- 🌐 **全栈开发**
- 📱 **移动端开发**

---

## 🤝 贡献

欢迎提交PR！请先阅读 [CONTRIBUTING.md](CONTRIBUTING.md)

---

## 📜 许可证

MIT License — 详见 [LICENSE](LICENSE)

---

<p align="center">
  <strong>⭐ 如果对你有帮助，请给我们一个 Star！</strong>
</p>
