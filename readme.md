# 🛡️ Automated API Health Monitor (全自动接口监控与预警系统)

## 📖 简介 (Introduction)
这是一个基于 Python 开发的轻量级 API 监控系统。它通过读取外部 JSON 配置文件，定时巡检目标接口的可用性、响应时间和状态码。当接口出现超时或状态码异常时，系统会自动捕获错误信息。

本项目致力于打造一个“开发-监控-诊断”一体化的微型 DevOps 工具，后续将集成大语言模型（LLM）实现智能故障根因分析（RCA）。

## ✨ 核心特性 (Features)
- **动态配置 (Configuration-Driven)**：监控目标完全由 `targets.json` 决定，无需修改核心代码，方便随时增减监控对象。
- **异常捕获与超时控制 (Robust Error Handling)**：精准识别 HTTP 状态码错误（如 404, 500）和网络超时（Timeout），防止监控进程阻塞。
- **高扩展性架构 (Scalable Architecture)**：代码采用模块化设计，后续可无缝接入 SQLite 数据库存储历史记录，并调用 AI API 生成故障诊断报告。

## 🛠️ 技术栈 (Tech Stack)
- **Language**: Python 3.10+
- **Network Requests**: `Requests` (处理 HTTP 请求与 Timeout 控制)
- **Data Format**: `JSON` (数据配置分离)
- **Future Integrations**: SQLite (数据持久化), Zhipu LLM (智能分析), GitHub Actions (云端定时任务)

## 📁 项目结构 (Project Structure)
```text
API_Monitor/
├── targets.json      # 监控接口清单（配置文件）
├── monitor.py        # 核心监控脚本
├── README.md         # 项目说明文档
└── .gitignore        # Git 忽略配置（防止敏感信息泄露）