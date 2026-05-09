# 🤝 贡献指南

感谢您对 ML-Interview-Assistant 的关注！

## 如何贡献

### 1. 添加面试题

在 `data/` 目录下添加题库文件：

```json
{
  "id": "your_id",
  "type": "machine_learning",
  "difficulty": "medium",
  "question": "你的问题",
  "answer": "参考答案",
  "hints": ["提示1", "提示2"],
  "keywords": ["关键词1", "关键词2"],
  "follow_ups": ["追问1"]
}
```

### 2. 提交代码

1. Fork 本仓库
2. 创建功能分支 (`git checkout -b feature/amazing-feature`)
3. 提交更改 (`git commit -m 'Add amazing feature'`)
4. 推送到分支 (`git push origin feature/amazing-feature`)
5. 创建 Pull Request

### 3. 报告问题

请在 Issue 中详细描述：
- 问题描述
- 复现步骤
- 期望行为
- 实际行为

## 开发环境

```bash
# 克隆项目
git clone https://github.com/ENDcodeworld/ml-interview-assistant.git

# 安装依赖
pip install -r requirements.txt

# 运行后端
python src/api/main.py

# 运行前端
cd src/web && npm install && npm start
```

---

<p align="center">
  <strong>每一条 Star 都是支持！🚀</strong>
</p>
