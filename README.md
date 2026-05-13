<div align="center">

# 🔧 IndustryForge

**轻量级跨行业 AI 解决方案模板引擎 CLI**

Lightweight Cross-Industry AI Solution Template Engine CLI

輕量級跨行業 AI 解決方案模板引擎 CLI

[简体中文](#简体中文) | [繁體中文](#繁體中文) | [English](#english)

![Python](https://img.shields.io/badge/Python-3.8%2B-blue)
![License](https://img.shields.io/badge/License-MIT-green)
![Templates](https://img.shields.io/badge/Templates-12-orange)
![Zero Deps](https://img.shields.io/badge/Dependencies-0-success)
![Version](https://img.shields.io/badge/Version-1.0.0-9cf)

</div>

---

## 简体中文

### 🎉 项目介绍

**IndustryForge** 是一款专为 AI 开发者打造的轻量级跨行业解决方案模板引擎。只需一行命令，即可为 **12 大行业** 生成完整、可投产的项目脚手架——包含行业专属的 AI 模型、业务服务、工具函数、测试用例、文档、Docker 配置等 **27 个文件**，开箱即用。

#### 🎯 解决的核心痛点

| 痛点 | IndustryForge 的解法 |
|------|---------------------|
| 每次新项目都要从零搭建目录结构 | 一键生成完整项目骨架，27 个文件即刻就绪 |
| 不同行业的 AI 方案缺乏统一规范 | 12 套行业模板，各含专属模型与服务设计 |
| 现有脚手架工具依赖繁重、体积臃肿 | **零外部依赖**，纯 Python 标准库实现 |
| 团队协作缺乏统一的代码组织标准 | 模板内置标准化目录结构、测试框架与文档规范 |
| AI 落地项目缺乏行业最佳实践参考 | 每套模板融入行业 know-how，涵盖典型业务场景 |

#### 🌟 差异化亮点

- **真正的零依赖**：不依赖任何第三方库，纯 Python 3.8+ 标准库实现，安装即用，无版本冲突烦恼
- **行业深度**：不是简单的文件复制，每个行业模板都经过精心设计，包含 3-4 个行业专属 AI 模型和 2-3 个核心业务服务
- **双模式运行**：支持交互式向导和命令行参数两种使用方式，兼顾易用性与自动化
- **内置校验引擎**：生成后可自动校验项目完整性，确保所有文件和依赖正确无误

#### 💭 灵感来源

IndustryForge 的灵感来自日常 AI 项目开发中的重复劳动——我们发现团队在金融风控、医疗影像、智慧教育等不同领域落地 AI 方案时，有大量相似的工程化工作可以标准化。与其每次从零开始，不如把这些最佳实践沉淀为模板，让开发者专注于真正的业务创新。

---

### ✨ 核心特性

#### 🏭 12 大行业模板

| 行业 | 模板标识 | 典型场景 |
|------|---------|---------|
| 💰 **金融科技** | `finance` | 欺诈检测、信用评分、风险评估、投资组合优化、合规检查、舆情分析、自动化报告、反洗钱监控 |
| 🏥 **医疗健康** | `healthcare` | 医学影像分析、电子病历处理、疾病预测、智能分诊、健康监测、药物相互作用检查 |
| 🎓 **教育培训** | `education` | 智能题库、学习路径推荐、自适应引擎、学习分析、自动批改、知识图谱 |
| ⚖️ **法律服务** | `legal` | 合同审查、法律文书生成、案例检索、合规审计、风险评估、法律咨询 |
| 🛒 **电子商务** | `ecommerce` | 智能推荐、价格优化、库存预测、用户画像、评论分析、供应链优化 |
| 🏭 **智能制造** | `manufacturing` | 质量检测、预测性维护、生产优化、供应链预测、缺陷检测、能耗优化 |
| 🏠 **房地产** | `realestate` | 价格预测、投资分析、智能匹配、市场分析、房产估值、风险评估 |
| 👥 **人力资源** | `hr` | 简历筛选、绩效分析、人才匹配、薪资预测、员工流失预警、培训推荐 |
| 📺 **媒体内容** | `media` | 内容推荐、舆情监控、智能创作、内容审核、趋势分析、版权保护 |
| 🚚 **智慧物流** | `logistics` | 路线优化、需求预测、仓储管理、配送调度、车队管理、成本优化 |
| 🌾 **智慧农业** | `agriculture` | 作物监测、产量预测、病虫害识别、土壤分析、气象适应、灌溉优化 |
| 🏛️ **智慧政务** | `government` | 智能审批、舆情分析、公共服务问答、政策影响分析、城市规划、应急响应 |

#### 🚫 零外部依赖

```python
# 整个项目仅使用 Python 标准库
import os        # 文件系统操作
import json      # 数据序列化
import re        # 正则表达式
import shutil    # 文件复制
import argparse  # 命令行解析
# ... 仅此而已，无需 pip install 任何第三方包
```

**这意味着**：
- **安装即用**：`pip install industryforge` 不会引入任何传递依赖
- **环境干净**：不会与你现有的项目依赖产生冲突
- **部署简单**：容器镜像更小，CI/CD 流水线更快
- **维护省心**：不依赖第三方库的版本更新和兼容性问题

#### 🎮 交互式 & 非交互式双模式

**交互式向导**（推荐新手使用）：
```bash
$ industryforge generate
# 或简写
$ iforge gen

🚀 IndustryForge 项目生成向导
═══════════════════════════════════

📋 请选择行业模板:
  [1] 💰 金融科技 (finance)
  [2] 🏥 医疗健康 (healthcare)
  [3] 🎓 教育培训 (education)
  ...
  [12] 🏛️ 智慧政务 (government)

👉 请输入编号 (1-12): 1

📝 请输入项目名称: my-finance-ai
📁 请输入输出目录 (默认: ./output): ./projects

✅ 项目生成成功！
   📂 路径: ./projects/my-finance-ai
   📄 文件数: 27
   🎉 行业: 金融科技
```

**非交互式命令**（适合 CI/CD 和脚本自动化）：
```bash
$ industryforge generate --industry finance --name my-finance-ai --output ./projects
```

#### ✅ 内置项目校验引擎

```bash
$ industryforge validate ./my-finance-ai

🔍 正在校验项目: ./my-finance-ai
═══════════════════════════════════

✅ 目录结构 ........................ 通过
✅ 核心文件 ........................ 通过
✅ 模型文件 ........................ 通过 (4/4)
✅ 服务文件 ........................ 通过 (3/3)
✅ 工具模块 ........................ 通过 (3/3)
✅ 测试文件 ........................ 通过
✅ 配置文件 ........................ 通过
✅ 文档文件 ........................ 通过

🎉 项目校验通过！共检查 27 个文件，全部合规。
```

#### 🔄 智能变量替换

模板中的占位符会自动替换为你的项目信息：

```yaml
# config.yaml 生成结果示例
project:
  name: my-finance-ai        # ← 自动替换
  version: "1.0.0"
  industry: finance           # ← 自动替换
  description: "金融科技 AI 解决方案"
  author: ""                  # ← 可自定义
  created_at: "2026-05-13"   # ← 自动生成
```

#### 🎨 ANSI 彩色终端输出

所有终端输出均带有语义化颜色编码：
- 🟢 **绿色**：成功信息
- 🔴 **红色**：错误提示
- 🟡 **黄色**：警告信息
- 🔵 **蓝色**：信息提示
- 🟣 **紫色**：标题与分隔线

---

### 🚀 快速开始

#### 📋 前置要求

- **Python 3.8+**（已安装并配置到 PATH）
- pip（Python 包管理器）
- 终端 / 命令行工具

> 检查 Python 版本：
> ```bash
> python --version   # 需要 >= 3.8
> ```

#### 📦 安装

```bash
# 从 PyPI 安装（推荐）
pip install industryforge

# 或从源码安装
git clone https://github.com/gitstq/IndustryForge.git
cd IndustryForge
pip install .
```

#### ⚡ 三步上手

**第一步：查看可用模板**
```bash
industryforge list
```

**第二步：生成项目（交互式）**
```bash
industryforge generate
```

**第三步：进入项目并开始开发**
```bash
cd ./output/your-project-name
pip install -r requirements.txt
python main.py
```

#### 🎯 一行命令生成项目

```bash
# 金融科技项目
industryforge generate --industry finance --name smart-fraud-detector --output ./projects

# 医疗健康项目
industryforge generate --industry healthcare --name med-image-analyzer --output ./projects

# 智能制造项目
iforge gen -i manufacturing -n quality-inspector -o ./projects
```

---

### 📖 详细使用指南

#### 🔧 CLI 命令一览

| 命令 | 简写 | 说明 |
|------|------|------|
| `industryforge list` | `iforge list` | 列出所有可用行业模板 |
| `industryforge generate` | `iforge gen` | 交互式项目生成向导 |
| `industryforge generate --industry <name>` | `iforge gen -i <name>` | 非交互式生成项目 |
| `industryforge validate <path>` | `iforge validate <path>` | 校验已生成的项目 |
| `industryforge info <industry>` | `iforge info <industry>` | 查看模板详细信息 |
| `industryforge version` | `iforge version` | 显示版本信息 |

#### 📋 `list` — 列出所有模板

```bash
$ industryforge list

🔧 IndustryForge 可用模板
═══════════════════════════════════

  #  | 行业          | 标识             | 模型数 | 服务数
 ────┼───────────────┼─────────────────┼───────┼───────
  1  | 💰 金融科技    | finance         |   4    |   3
  2  | 🏥 医疗健康    | healthcare      |   4    |   3
  3  | 🎓 教育培训    | education       |   3    |   3
  4  | ⚖️ 法律服务    | legal           |   4    |   2
  5  | 🛒 电子商务    | ecommerce       |   4    |   3
  6  | 🏭 智能制造    | manufacturing   |   4    |   3
  7  | 🏠 房地产      | realestate      |   3    |   3
  8  | 👥 人力资源    | hr              |   3    |   3
  9  | 📺 媒体内容    | media           |   3    |   3
  10 | 🚚 智慧物流    | logistics       |   4    |   3
  11 | 🌾 智慧农业    | agriculture     |   4    |   3
  12 | 🏛️ 智慧政务    | government      |   4    |   3

  共 12 个行业模板可用
```

#### 🏗️ `generate` — 生成项目

**完整参数说明**：

```bash
industryforge generate [OPTIONS]

选项:
  -i, --industry TEXT    行业模板标识（如 finance, healthcare）
  -n, --name TEXT        项目名称（默认: my-project）
  -o, --output PATH      输出目录（默认: ./output）
  -a, --author TEXT      作者名称
  -d, --desc TEXT        项目描述
  --force                强制覆盖已存在的目录
  --dry-run              仅预览，不实际生成文件
```

**使用示例**：

```bash
# 交互式向导
industryforge generate

# 非交互式 — 基本用法
industryforge generate --industry finance --name myproject --output ./output

# 非交互式 — 完整参数
industryforge generate \
  --industry healthcare \
  --name med-ai-platform \
  --output ./projects \
  --author "张三" \
  --desc "医疗影像 AI 分析平台" \
  --force

# 预览模式（不生成文件，仅展示将要创建的文件列表）
industryforge generate --industry ecommerce --name shop-ai --dry-run

# 使用简写命令
iforge gen -i manufacturing -n smart-factory -o ./projects
```

#### 🔍 `info` — 查看模板详情

```bash
$ industryforge info finance

💰 金融科技 (finance) 模板详情
═══════════════════════════════════

📋 行业概述:
  面向金融行业的 AI 解决方案模板，涵盖欺诈检测、信用评分、
  风险评估等核心场景。

🤖 AI 模型 (4):
  ├── fraud_detector.py      — 欺诈检测模型
  ├── credit_scorer.py       — 信用评分模型
  ├── risk_assessor.py       — 风险评估模型
  └── sentiment_analyzer.py  — 舆情分析模型

⚙️ 业务服务 (3):
  ├── compliance_service.py  — 合规检查服务
  ├── report_service.py      — 自动化报告服务
  └── alert_service.py       — 预警通知服务

📁 生成文件: 27 个
📦 外部依赖: 0 个
```

#### ✅ `validate` — 校验项目

```bash
# 校验指定项目
industryforge validate ./my-finance-ai

# 校验并输出详细信息
industryforge validate ./my-finance-ai --verbose
```

#### 📂 生成项目结构详解

每个模板生成的项目结构如下（以金融科技为例）：

```
my-finance-ai/
├── README.md                          # 项目说明文档
├── main.py                            # 应用入口文件
├── config.yaml                        # 配置文件
├── requirements.txt                   # Python 依赖清单
├── .env.example                       # 环境变量模板
├── .gitignore                         # Git 忽略规则
├── docker-compose.yml                 # Docker 编排配置
├── Dockerfile                         # Docker 镜像构建
│
├── src/
│   ├── __init__.py
│   ├── models/                        # 🤖 AI 模型层
│   │   ├── __init__.py
│   │   ├── fraud_detector.py          #   欺诈检测模型
│   │   ├── credit_scorer.py           #   信用评分模型
│   │   ├── risk_assessor.py           #   风险评估模型
│   │   └── sentiment_analyzer.py      #   舆情分析模型
│   │
│   ├── services/                      # ⚙️ 业务服务层
│   │   ├── __init__.py
│   │   ├── compliance_service.py      #   合规检查服务
│   │   ├── report_service.py          #   自动化报告服务
│   │   └── alert_service.py           #   预警通知服务
│   │
│   └── utils/                         # 🔧 工具模块
│       ├── __init__.py
│       ├── data_loader.py             #   数据加载器
│       ├── preprocessing.py           #   数据预处理
│       └── validators.py              #   数据校验器
│
├── tests/                             # 🧪 测试套件
│   ├── __init__.py
│   ├── conftest.py                    #   测试配置与 fixtures
│   ├── test_models.py                 #   模型测试
│   ├── test_services.py               #   服务测试
│   └── test_utils.py                  #   工具测试
│
└── docs/                              # 📚 项目文档
    ├── architecture.md                #   架构设计文档
    └── api.md                         #   API 接口文档
```

> **共 27 个文件**，覆盖模型、服务、工具、测试、文档、部署配置的完整项目骨架。

#### ⚙️ 配置选项

生成的 `config.yaml` 支持以下配置项：

```yaml
project:
  name: "my-finance-ai"           # 项目名称
  version: "1.0.0"                # 项目版本
  industry: "finance"             # 所属行业
  description: ""                 # 项目描述
  author: ""                      # 作者信息
  created_at: "2026-05-13"       # 创建日期

models:
  fraud_detector:
    enabled: true                 # 是否启用
    threshold: 0.85               # 检测阈值
    batch_size: 32                # 批处理大小
  credit_scorer:
    enabled: true
    model_path: ""                # 模型文件路径

services:
  compliance:
    check_interval: 3600          # 检查间隔（秒）
  report:
    format: "pdf"                 # 报告格式
    auto_generate: false          # 是否自动生成

logging:
  level: "INFO"                   # 日志级别
  file: "logs/app.log"            # 日志文件路径
```

#### 🛠️ 自定义模板

你可以基于生成的项目进行自定义开发：

1. **修改模型**：在 `src/models/` 中添加或调整 AI 模型
2. **扩展服务**：在 `src/services/` 中添加新的业务服务
3. **自定义工具**：在 `src/utils/` 中添加行业专属工具函数
4. **更新配置**：修改 `config.yaml` 适配你的业务需求
5. **补充测试**：在 `tests/` 中添加测试用例确保代码质量

#### 🔮 高级用法

```bash
# 在 CI/CD 中批量生成多个行业项目
for industry in finance healthcare education; do
  industryforge generate \
    --industry $industry \
    --name "${industry}-ai-platform" \
    --output ./projects \
    --force
done

# 生成后自动校验
industryforge generate --industry logistics --name log-ai && \
industryforge validate ./log-ai

# 配合 Docker 使用
cd ./my-finance-ai
docker-compose up -d
```

---

### 💡 设计思路与迭代规划

#### 🧠 为什么选择纯 Python 零依赖？

| 考量维度 | 决策理由 |
|---------|---------|
| **安装体验** | `pip install` 一条命令搞定，无需处理依赖冲突 |
| **运行环境** | 不受第三方库版本限制，任何 Python 3.8+ 环境均可运行 |
| **安全审计** | 零外部依赖 = 零供应链攻击面，代码完全可控 |
| **维护成本** | 不需要跟踪和适配第三方库的 breaking changes |
| **学习价值** | 源码本身就是 Python 标准库最佳实践的范例 |
| **部署效率** | 容器镜像更小，冷启动更快，资源占用更低 |

#### 🏗️ 模板引擎架构

```
┌─────────────────────────────────────────────────┐
│                  CLI 入口层                       │
│          (argparse 命令行解析)                    │
├─────────────────────────────────────────────────┤
│                命令路由层                         │
│    list | generate | validate | info | version   │
├─────────────────────────────────────────────────┤
│              模板引擎核心层                       │
│  ┌───────────┐ ┌──────────┐ ┌───────────────┐  │
│  │ 模板加载器 │ │ 变量替换  │ │ 文件生成器     │  │
│  └───────────┘ └──────────┘ └───────────────┘  │
├─────────────────────────────────────────────────┤
│              行业模板数据层                       │
│  12 套行业模板 × (模型 + 服务 + 工具 + 测试 + 文档) │
├─────────────────────────────────────────────────┤
│              输出与校验层                         │
│  ┌───────────┐ ┌──────────┐ ┌───────────────┐  │
│  │ 文件写入   │ │ ANSI 输出 │ │ 项目校验引擎   │  │
│  └───────────┘ └──────────┘ └───────────────┘  │
└─────────────────────────────────────────────────┘
```

#### 🗺️ 迭代规划

| 阶段 | 版本 | 规划内容 |
|------|------|---------|
| **当前** | v1.0.0 | 12 大行业模板、CLI 工具、项目校验引擎 |
| **近期** | v1.1.0 | 模板自定义功能、更多配置选项、输出格式选择 |
| **中期** | v1.2.0 | 插件系统、用户自定义模板、模板市场 |
| **远期** | v2.0.0 | GUI 图形界面、云端模板仓库、团队协作功能 |
| **愿景** | v3.0.0 | AI 驱动的模板智能推荐、自然语言生成项目 |

---

### 📦 打包与部署指南

#### 📥 安装与使用

```bash
# 从 PyPI 安装
pip install industryforge

# 升级到最新版
pip install --upgrade industryforge

# 卸载
pip uninstall industryforge
```

#### 🐳 Docker 使用

```bash
# 使用 IndustryForge 生成项目
docker run --rm -v $(pwd)/output:/output industryforge \
  generate --industry finance --name myproject --output /output

# 进入生成的项目并启动
cd output/myproject
docker-compose up -d
```

生成的项目自带 `Dockerfile` 和 `docker-compose.yml`，可直接容器化部署：

```bash
# 构建镜像
docker build -t my-finance-ai .

# 运行容器
docker run -d -p 8000:8000 --env-file .env my-finance-ai
```

#### 👨‍💻 开发环境搭建

```bash
# 克隆仓库
git clone https://github.com/gitstq/IndustryForge.git
cd IndustryForge

# 安装开发依赖
pip install -e .

# 验证安装
industryforge version

# 运行测试
python -m pytest tests/

# 代码格式检查
python -m flake8 src/
```

#### 🚀 生成项目的部署

```bash
# 1. 生成项目
industryforge generate --industry finance --name prod-ai --output ./projects

# 2. 进入项目目录
cd ./projects/prod-ai

# 3. 安装依赖
pip install -r requirements.txt

# 4. 配置环境变量
cp .env.example .env
# 编辑 .env 文件，填入实际配置

# 5. 运行应用
python main.py

# 6. 或使用 Docker 部署
docker-compose up -d --build
```

---

### 🤝 贡献指南

我们欢迎并感谢所有形式的贡献！无论是提交 Bug 报告、改进文档，还是贡献代码，都是对项目的宝贵支持。

#### 📝 提交 Pull Request

1. **Fork** 本仓库
2. 创建特性分支：`git checkout -b feature/your-feature-name`
3. 提交改动：`git commit -m "feat: 添加你的特性描述"`
4. 推送分支：`git push origin feature/your-feature-name`
5. 提交 **Pull Request**

#### 🐛 报告 Issue

提交 Issue 时，请包含以下信息：

- **问题描述**：清晰描述遇到的问题
- **复现步骤**：详细列出复现问题的操作步骤
- **环境信息**：操作系统、Python 版本、IndustryForge 版本
- **期望行为**：描述你期望的正确行为
- **截图/日志**：如有相关截图或错误日志，请一并提供

#### 📏 代码规范

- 遵循 **PEP 8** 编码规范
- 使用 **类型注解**（Type Hints）
- 编写 **单元测试**，确保测试覆盖率
- 添加清晰的 **文档字符串**（Docstrings）
- Commit 信息遵循 **Conventional Commits** 规范：
  - `feat:` 新功能
  - `fix:` 修复 Bug
  - `docs:` 文档更新
  - `refactor:` 代码重构
  - `test:` 测试相关
  - `chore:` 构建/工具相关

#### 🏗️ 开发环境

```bash
git clone https://github.com/gitstq/IndustryForge.git
cd IndustryForge
pip install -e .
```

---

### 📄 开源协议

本项目基于 **MIT License** 开源。

```
MIT License

Copyright (c) 2026 IndustryForge Contributors

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
```

**简而言之**：你可以自由使用、复制、修改、分发本软件，唯一的要求是保留版权声明和许可声明。商业使用完全没问题。

---

<div align="center">

**如果觉得 IndustryForge 对你有帮助，请给项目一个 ⭐ Star！**

Made with ❤️ by [IndustryForge Contributors](https://github.com/gitstq/IndustryForge)

</div>

---
---

## 繁體中文

### 🎉 專案介紹

**IndustryForge** 是一款專為 AI 開發者打造的輕量級跨行業解決方案模板引擎。只需一行指令，即可為 **12 大行業** 生成完整、可投產的專案腳手架——包含行業專屬的 AI 模型、業務服務、工具函式、測試用例、文件、Docker 設定等 **27 個檔案**，開箱即用。

#### 🎯 解決的核心痛點

| 痛點 | IndustryForge 的解法 |
|------|---------------------|
| 每次新專案都要從零搭建目錄結構 | 一鍵生成完整專案骨架，27 個檔案即刻就緒 |
| 不同行業的 AI 方案缺乏統一規範 | 12 套行業模板，各含專屬模型與服務設計 |
| 現有腳手架工具依賴繁重、體積臃腫 | **零外部依賴**，純 Python 標準函式庫實現 |
| 團隊協作缺乏統一的程式碼組織標準 | 模板內建標準化目錄結構、測試框架與文件規範 |
| AI 落地專案缺乏行業最佳實踐參考 | 每套模板融入行業 know-how，涵蓋典型業務場景 |

#### 🌟 差異化亮點

- **真正的零依賴**：不依賴任何第三方函式庫，純 Python 3.8+ 標準函式庫實現，安裝即用，無版本衝突煩惱
- **行業深度**：不是簡單的檔案複製，每個行業模板都經過精心設計，包含 3-4 個行業專屬 AI 模型和 2-3 個核心業務服務
- **雙模式運行**：支援互動式精靈和命令列參數兩種使用方式，兼顧易用性與自動化
- **內建校驗引擎**：生成後可自動校驗專案完整性，確保所有檔案和依賴正確無誤

#### 💭 靈感來源

IndustryForge 的靈感來自日常 AI 專案開發中的重複勞動——我們發現團隊在金融風控、醫療影像、智慧教育等不同領域落地 AI 方案時，有大量相似的工程化工作可以標準化。與其每次從零開始，不如把這些最佳實踐沉澱為模板，讓開發者專注於真正的業務創新。

---

### ✨ 核心特性

#### 🏭 12 大行業模板

| 行業 | 模板標識 | 典型場景 |
|------|---------|---------|
| 💰 **金融科技** | `finance` | 詐欺偵測、信用評分、風險評估、投資組合最佳化、合規檢查、輿情分析、自動化報告、反洗錢監控 |
| 🏥 **醫療健康** | `healthcare` | 醫學影像分析、電子病歷處理、疾病預測、智慧分診、健康監測、藥物交互作用檢查 |
| 🎓 **教育培訓** | `education` | 智慧題庫、學習路徑推薦、自適應引擎、學習分析、自動批改、知識圖譜 |
| ⚖️ **法律服務** | `legal` | 合同審查、法律文書生成、案例檢索、合規審計、風險評估、法律諮詢 |
| 🛒 **電子商務** | `ecommerce` | 智慧推薦、價格最佳化、庫存預測、用戶畫像、評論分析、供應鏈最佳化 |
| 🏭 **智慧製造** | `manufacturing` | 品質檢測、預測性維護、生產最佳化、供應鏈預測、缺陷偵測、能耗最佳化 |
| 🏠 **房地產** | `realestate` | 價格預測、投資分析、智慧匹配、市場分析、房產估值、風險評估 |
| 👥 **人力資源** | `hr` | 簡歷篩選、績效分析、人才匹配、薪資預測、員工流失預警、培訓推薦 |
| 📺 **媒體內容** | `media` | 內容推薦、輿情監控、智慧創作、內容審核、趨勢分析、版權保護 |
| 🚚 **智慧物流** | `logistics` | 路線最佳化、需求預測、倉儲管理、配送排程、車隊管理、成本最佳化 |
| 🌾 **智慧農業** | `agriculture` | 作物監測、產量預測、病蟲害識別、土壤分析、氣象適應、灌溉最佳化 |
| 🏛️ **智慧政務** | `government` | 智慧審批、輿情分析、公共服務問答、政策影響分析、都市規劃、應急響應 |

#### 🚫 零外部依賴

```python
# 整個專案僅使用 Python 標準函式庫
import os        # 檔案系統操作
import json      # 資料序列化
import re        # 正則表示式
import shutil    # 檔案複製
import argparse  # 命令列解析
# ... 僅此而已，無需 pip install 任何第三方套件
```

**這意味著**：
- **安裝即用**：`pip install industryforge` 不會引入任何傳遞依賴
- **環境乾淨**：不會與你現有的專案依賴產生衝突
- **部署簡單**：容器映像更小，CI/CD 管線更快
- **維護省心**：不依賴第三方函式庫的版本更新和相容性問題

#### 🎮 互動式 & 非互動式雙模式

**互動式精靈**（推薦新手使用）：
```bash
$ industryforge generate
# 或簡寫
$ iforge gen

🚀 IndustryForge 專案生成精靈
═══════════════════════════════════

📋 請選擇行業模板:
  [1] 💰 金融科技 (finance)
  [2] 🏥 醫療健康 (healthcare)
  [3] 🎓 教育培訓 (education)
  ...
  [12] 🏛️ 智慧政務 (government)

👉 請輸入編號 (1-12): 1

📝 請輸入專案名稱: my-finance-ai
📁 請輸入輸出目錄 (預設: ./output): ./projects

✅ 專案生成成功！
   📂 路徑: ./projects/my-finance-ai
   📄 檔案數: 27
   🎉 行業: 金融科技
```

**非互動式指令**（適合 CI/CD 和腳本自動化）：
```bash
$ industryforge generate --industry finance --name my-finance-ai --output ./projects
```

#### ✅ 內建專案校驗引擎

```bash
$ industryforge validate ./my-finance-ai

🔍 正在校驗專案: ./my-finance-ai
═══════════════════════════════════

✅ 目錄結構 ........................ 通過
✅ 核心檔案 ........................ 通過
✅ 模型檔案 ........................ 通過 (4/4)
✅ 服務檔案 ........................ 通過 (3/3)
✅ 工具模組 ........................ 通過 (3/3)
✅ 測試檔案 ........................ 通過
✅ 設定檔案 ........................ 通過
✅ 文件檔案 ........................ 通過

🎉 專案校驗通過！共檢查 27 個檔案，全部合規。
```

#### 🔄 智慧變數替換

模板中的佔位符會自動替換為你的專案資訊：

```yaml
# config.yaml 生成結果範例
project:
  name: my-finance-ai        # ← 自動替換
  version: "1.0.0"
  industry: finance           # ← 自動替換
  description: "金融科技 AI 解決方案"
  author: ""                  # ← 可自訂
  created_at: "2026-05-13"   # ← 自動生成
```

#### 🎨 ANSI 彩色終端輸出

所有終端輸出均帶有語義化色彩編碼：
- 🟢 **綠色**：成功資訊
- 🔴 **紅色**：錯誤提示
- 🟡 **黃色**：警告資訊
- 🔵 **藍色**：資訊提示
- 🟣 **紫色**：標題與分隔線

---

### 🚀 快速開始

#### 📋 前置需求

- **Python 3.8+**（已安裝並設定到 PATH）
- pip（Python 套件管理器）
- 終端 / 命令列工具

> 檢查 Python 版本：
> ```bash
> python --version   # 需要 >= 3.8
> ```

#### 📦 安裝

```bash
# 從 PyPI 安裝（推薦）
pip install industryforge

# 或從原始碼安裝
git clone https://github.com/gitstq/IndustryForge.git
cd IndustryForge
pip install .
```

#### ⚡ 三步上手

**第一步：查看可用模板**
```bash
industryforge list
```

**第二步：生成專案（互動式）**
```bash
industryforge generate
```

**第三步：進入專案並開始開發**
```bash
cd ./output/your-project-name
pip install -r requirements.txt
python main.py
```

#### 🎯 一行指令生成專案

```bash
# 金融科技專案
industryforge generate --industry finance --name smart-fraud-detector --output ./projects

# 醫療健康專案
industryforge generate --industry healthcare --name med-image-analyzer --output ./projects

# 智慧製造專案
iforge gen -i manufacturing -n quality-inspector -o ./projects
```

---

### 📖 詳細使用指南

#### 🔧 CLI 指令一覽

| 指令 | 簡寫 | 說明 |
|------|------|------|
| `industryforge list` | `iforge list` | 列出所有可用行業模板 |
| `industryforge generate` | `iforge gen` | 互動式專案生成精靈 |
| `industryforge generate --industry <name>` | `iforge gen -i <name>` | 非互動式生成專案 |
| `industryforge validate <path>` | `iforge validate <path>` | 校驗已生成的專案 |
| `industryforge info <industry>` | `iforge info <industry>` | 查看模板詳細資訊 |
| `industryforge version` | `iforge version` | 顯示版本資訊 |

#### 📋 `list` — 列出所有模板

```bash
$ industryforge list

🔧 IndustryForge 可用模板
═══════════════════════════════════

  #  | 行業          | 標識             | 模型數 | 服務數
 ────┼───────────────┼─────────────────┼───────┼───────
  1  | 💰 金融科技    | finance         |   4    |   3
  2  | 🏥 醫療健康    | healthcare      |   4    |   3
  3  | 🎓 教育培訓    | education       |   3    |   3
  4  | ⚖️ 法律服務    | legal           |   4    |   2
  5  | 🛒 電子商務    | ecommerce       |   4    |   3
  6  | 🏭 智慧製造    | manufacturing   |   4    |   3
  7  | 🏠 房地產      | realestate      |   3    |   3
  8  | 👥 人力資源    | hr              |   3    |   3
  9  | 📺 媒體內容    | media           |   3    |   3
  10 | 🚚 智慧物流    | logistics       |   4    |   3
  11 | 🌾 智慧農業    | agriculture     |   4    |   3
  12 | 🏛️ 智慧政務    | government      |   4    |   3

  共 12 個行業模板可用
```

#### 🏗️ `generate` — 生成專案

**完整參數說明**：

```bash
industryforge generate [OPTIONS]

選項:
  -i, --industry TEXT    行業模板標識（如 finance, healthcare）
  -n, --name TEXT        專案名稱（預設: my-project）
  -o, --output PATH      輸出目錄（預設: ./output）
  -a, --author TEXT      作者名稱
  -d, --desc TEXT        專案描述
  --force                強制覆蓋已存在的目錄
  --dry-run              僅預覽，不實際生成檔案
```

**使用範例**：

```bash
# 互動式精靈
industryforge generate

# 非互動式 — 基本用法
industryforge generate --industry finance --name myproject --output ./output

# 非互動式 — 完整參數
industryforge generate \
  --industry healthcare \
  --name med-ai-platform \
  --output ./projects \
  --author "張三" \
  --desc "醫療影像 AI 分析平台" \
  --force

# 預覽模式（不生成檔案，僅展示將要建立的檔案清單）
industryforge generate --industry ecommerce --name shop-ai --dry-run

# 使用簡寫指令
iforge gen -i manufacturing -n smart-factory -o ./projects
```

#### 🔍 `info` — 查看模板詳情

```bash
$ industryforge info finance

💰 金融科技 (finance) 模板詳情
═══════════════════════════════════

📋 行業概述:
  面向金融行業的 AI 解決方案模板，涵蓋詐欺偵測、信用評分、
  風險評估等核心場景。

🤖 AI 模型 (4):
  ├── fraud_detector.py      — 詐欺偵測模型
  ├── credit_scorer.py       — 信用評分模型
  ├── risk_assessor.py       — 風險評估模型
  └── sentiment_analyzer.py  — 輿情分析模型

⚙️ 業務服務 (3):
  ├── compliance_service.py  — 合規檢查服務
  ├── report_service.py      — 自動化報告服務
  └── alert_service.py       — 預警通知服務

📁 生成檔案: 27 個
📦 外部依賴: 0 個
```

#### ✅ `validate` — 校驗專案

```bash
# 校驗指定專案
industryforge validate ./my-finance-ai

# 校驗並輸出詳細資訊
industryforge validate ./my-finance-ai --verbose
```

#### 📂 生成專案結構詳解

每個模板生成的專案結構如下（以金融科技為例）：

```
my-finance-ai/
├── README.md                          # 專案說明文件
├── main.py                            # 應用入口檔案
├── config.yaml                        # 設定檔
├── requirements.txt                   # Python 依賴清單
├── .env.example                       # 環境變數模板
├── .gitignore                         # Git 忽略規則
├── docker-compose.yml                 # Docker 編排設定
├── Dockerfile                         # Docker 映像建構
│
├── src/
│   ├── __init__.py
│   ├── models/                        # 🤖 AI 模型層
│   │   ├── __init__.py
│   │   ├── fraud_detector.py          #   詐欺偵測模型
│   │   ├── credit_scorer.py           #   信用評分模型
│   │   ├── risk_assessor.py           #   風險評估模型
│   │   └── sentiment_analyzer.py      #   輿情分析模型
│   │
│   ├── services/                      # ⚙️ 業務服務層
│   │   ├── __init__.py
│   │   ├── compliance_service.py      #   合規檢查服務
│   │   ├── report_service.py          #   自動化報告服務
│   │   └── alert_service.py           #   預警通知服務
│   │
│   └── utils/                         # 🔧 工具模組
│       ├── __init__.py
│       ├── data_loader.py             #   資料載入器
│       ├── preprocessing.py           #   資料前處理
│       └── validators.py              #   資料校驗器
│
├── tests/                             # 🧪 測試套件
│   ├── __init__.py
│   ├── conftest.py                    #   測試設定與 fixtures
│   ├── test_models.py                 #   模型測試
│   ├── test_services.py               #   服務測試
│   └── test_utils.py                  #   工具測試
│
└── docs/                              # 📚 專案文件
    ├── architecture.md                #   架構設計文件
    └── api.md                         #   API 介面文件
```

> **共 27 個檔案**，涵蓋模型、服務、工具、測試、文件、部署設定的完整專案骨架。

#### ⚙️ 設定選項

生成的 `config.yaml` 支援以下設定項：

```yaml
project:
  name: "my-finance-ai"           # 專案名稱
  version: "1.0.0"                # 專案版本
  industry: "finance"             # 所屬行業
  description: ""                 # 專案描述
  author: ""                      # 作者資訊
  created_at: "2026-05-13"       # 建立日期

models:
  fraud_detector:
    enabled: true                 # 是否啟用
    threshold: 0.85               # 偵測閾值
    batch_size: 32                # 批次處理大小
  credit_scorer:
    enabled: true
    model_path: ""                # 模型檔案路徑

services:
  compliance:
    check_interval: 3600          # 檢查間隔（秒）
  report:
    format: "pdf"                 # 報告格式
    auto_generate: false          # 是否自動生成

logging:
  level: "INFO"                   # 日誌等級
  file: "logs/app.log"            # 日誌檔案路徑
```

#### 🛠️ 自訂模板

你可以基於生成的專案進行自訂開發：

1. **修改模型**：在 `src/models/` 中新增或調整 AI 模型
2. **擴展服務**：在 `src/services/` 中新增新的業務服務
3. **自訂工具**：在 `src/utils/` 中新增行業專屬工具函式
4. **更新設定**：修改 `config.yaml` 適配你的業務需求
5. **補充測試**：在 `tests/` 中新增測試用例確保程式碼品質

#### 🔮 進階用法

```bash
# 在 CI/CD 中批次生成多個行業專案
for industry in finance healthcare education; do
  industryforge generate \
    --industry $industry \
    --name "${industry}-ai-platform" \
    --output ./projects \
    --force
done

# 生成後自動校驗
industryforge generate --industry logistics --name log-ai && \
industryforge validate ./log-ai

# 配合 Docker 使用
cd ./my-finance-ai
docker-compose up -d
```

---

### 💡 設計思路與迭代規劃

#### 🧠 為什麼選擇純 Python 零依賴？

| 考量維度 | 決策理由 |
|---------|---------|
| **安裝體驗** | `pip install` 一條指令搞定，無需處理依賴衝突 |
| **運行環境** | 不受第三方函式庫版本限制，任何 Python 3.8+ 環境均可運行 |
| **安全稽核** | 零外部依賴 = 零供應鏈攻擊面，程式碼完全可控 |
| **維護成本** | 不需要追蹤和適配第三方函式庫的 breaking changes |
| **學習價值** | 原始碼本身就是 Python 標準函式庫最佳實踐的範例 |
| **部署效率** | 容器映像更小，冷啟動更快，資源佔用更低 |

#### 🏗️ 模板引擎架構

```
┌─────────────────────────────────────────────────┐
│                  CLI 入口層                       │
│          (argparse 命令列解析)                    │
├─────────────────────────────────────────────────┤
│                指令路由層                         │
│    list | generate | validate | info | version   │
├─────────────────────────────────────────────────┤
│              模板引擎核心層                       │
│  ┌───────────┐ ┌──────────┐ ┌───────────────┐  │
│  │ 模板載入器 │ │ 變數替換  │ │ 檔案生成器     │  │
│  └───────────┘ └──────────┘ └───────────────┘  │
├─────────────────────────────────────────────────┤
│              行業模板資料層                       │
│  12 套行業模板 × (模型 + 服務 + 工具 + 測試 + 文件) │
├─────────────────────────────────────────────────┤
│              輸出與校驗層                         │
│  ┌───────────┐ ┌──────────┐ ┌───────────────┐  │
│  │ 檔案寫入   │ │ ANSI 輸出 │ │ 專案校驗引擎   │  │
│  └───────────┘ └──────────┘ └───────────────┘  │
└─────────────────────────────────────────────────┘
```

#### 🗺️ 迭代規劃

| 階段 | 版本 | 規劃內容 |
|------|------|---------|
| **當前** | v1.0.0 | 12 大行業模板、CLI 工具、專案校驗引擎 |
| **近期** | v1.1.0 | 模板自訂功能、更多設定選項、輸出格式選擇 |
| **中期** | v1.2.0 | 外掛系統、使用者自訂模板、模板市集 |
| **遠期** | v2.0.0 | GUI 圖形介面、雲端模板倉庫、團隊協作功能 |
| **願景** | v3.0.0 | AI 驅動的模板智慧推薦、自然語言生成專案 |

---

### 📦 打包與部署指南

#### 📥 安裝與使用

```bash
# 從 PyPI 安裝
pip install industryforge

# 升級到最新版
pip install --upgrade industryforge

# 解除安裝
pip uninstall industryforge
```

#### 🐳 Docker 使用

```bash
# 使用 IndustryForge 生成專案
docker run --rm -v $(pwd)/output:/output industryforge \
  generate --industry finance --name myproject --output /output

# 進入生成的專案並啟動
cd output/myproject
docker-compose up -d
```

生成的專案自帶 `Dockerfile` 和 `docker-compose.yml`，可直接容器化部署：

```bash
# 建構映像
docker build -t my-finance-ai .

# 運行容器
docker run -d -p 8000:8000 --env-file .env my-finance-ai
```

#### 👨‍💻 開發環境搭建

```bash
# 複製仓库
git clone https://github.com/gitstq/IndustryForge.git
cd IndustryForge

# 安裝開發依賴
pip install -e .

# 驗證安裝
industryforge version

# 執行測試
python -m pytest tests/

# 程式碼格式檢查
python -m flake8 src/
```

#### 🚀 生成專案的部署

```bash
# 1. 生成專案
industryforge generate --industry finance --name prod-ai --output ./projects

# 2. 進入專案目錄
cd ./projects/prod-ai

# 3. 安裝依賴
pip install -r requirements.txt

# 4. 設定環境變數
cp .env.example .env
# 編輯 .env 檔案，填入實際設定

# 5. 運行應用
python main.py

# 6. 或使用 Docker 部署
docker-compose up -d --build
```

---

### 🤝 貢獻指南

我們歡迎並感謝所有形式的貢獻！無論是提交 Bug 回報、改進文件，還是貢獻程式碼，都是對專案的寶貴支持。

#### 📝 提交 Pull Request

1. **Fork** 本倉庫
2. 建立特性分支：`git checkout -b feature/your-feature-name`
3. 提交變更：`git commit -m "feat: 新增你的特性描述"`
4. 推送分支：`git push origin feature/your-feature-name`
5. 提交 **Pull Request**

#### 🐛 回報 Issue

提交 Issue 時，請包含以下資訊：

- **問題描述**：清晰描述遇到的問題
- **重現步驟**：詳細列出重現問題的操作步驟
- **環境資訊**：作業系統、Python 版本、IndustryForge 版本
- **期望行為**：描述你期望的正確行為
- **截圖/日誌**：如有相關截圖或錯誤日誌，請一併提供

#### 📏 程式碼規範

- 遵循 **PEP 8** 編碼規範
- 使用 **型別註解**（Type Hints）
- 撰寫 **單元測試**，確保測試覆蓋率
- 新增清晰的 **文件字串**（Docstrings）
- Commit 訊息遵循 **Conventional Commits** 規範：
  - `feat:` 新功能
  - `fix:` 修復 Bug
  - `docs:` 文件更新
  - `refactor:` 程式碼重構
  - `test:` 測試相關
  - `chore:` 建構/工具相關

#### 🏗️ 開發環境

```bash
git clone https://github.com/gitstq/IndustryForge.git
cd IndustryForge
pip install -e .
```

---

### 📄 開源協議

本專案基於 **MIT License** 開源。

```
MIT License

Copyright (c) 2026 IndustryForge Contributors

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
```

**簡而言之**：你可以自由使用、複製、修改、分發本軟體，唯一的要求是保留著作權聲明和許可聲明。商業使用完全沒問題。

---

<div align="center">

**如果覺得 IndustryForge 對你有幫助，請給專案一個 ⭐ Star！**

Made with ❤️ by [IndustryForge Contributors](https://github.com/gitstq/IndustryForge)

</div>

---
---

## English

### 🎉 Project Introduction

**IndustryForge** is a lightweight cross-industry AI solution template engine built for AI developers. With a single command, it generates complete, production-ready project scaffolding for **12 industries** -- including industry-specific AI models, business services, utility functions, test suites, documentation, Docker configuration, and more -- **27 files** in total, ready to use out of the box.

#### 🎯 Core Pain Points Solved

| Pain Point | IndustryForge's Solution |
|-----------|--------------------------|
| Building project structure from scratch every time | One-click generation of a complete project skeleton with 27 files ready to go |
| Lack of unified standards across industry-specific AI solutions | 12 industry templates, each with dedicated model and service designs |
| Existing scaffolding tools are bloated with heavy dependencies | **Zero external dependencies**, built entirely with Python standard library |
| Teams lack unified code organization standards | Templates include standardized directory structure, test framework, and documentation conventions |
| AI projects lack industry best practice references | Each template incorporates industry know-how covering typical business scenarios |

#### 🌟 Differentiation Highlights

- **Truly Zero Dependencies**: No third-party libraries at all, built entirely with Python 3.8+ standard library. Install and run immediately, no version conflict headaches.
- **Industry Depth**: Not just simple file copying. Each industry template is carefully designed with 3-4 industry-specific AI models and 2-3 core business services.
- **Dual-Mode Operation**: Supports both interactive wizard and command-line argument modes, balancing ease of use with automation.
- **Built-in Validation Engine**: Automatically validates project completeness after generation, ensuring all files and dependencies are correct.

#### 💭 Inspiration

IndustryForge was inspired by the repetitive engineering work we encountered while deploying AI solutions across different domains -- from financial risk control and medical imaging to smart education. We realized that a significant amount of similar scaffolding work could be standardized. Instead of starting from scratch every time, why not distill these best practices into templates and let developers focus on actual business innovation?

---

### ✨ Core Features

#### 🏭 12 Industry Templates

| Industry | Template ID | Typical Scenarios |
|----------|------------|-------------------|
| 💰 **FinTech** | `finance` | Fraud detection, credit scoring, risk assessment, portfolio optimization, compliance checking, sentiment analysis, automated reporting, AML monitoring |
| 🏥 **Healthcare** | `healthcare` | Medical image analysis, EMR processing, disease prediction, triage system, health monitoring, drug interaction checking |
| 🎓 **Education** | `education` | Question bank, learning path recommendation, adaptive engine, learning analytics, auto grading, knowledge graph |
| ⚖️ **Legal** | `legal` | Contract review, legal document generation, case retrieval, compliance audit, risk assessment, legal consultation |
| 🛒 **E-commerce** | `ecommerce` | Smart recommendation, price optimization, inventory prediction, user profiling, review analysis, supply chain optimization |
| 🏭 **Manufacturing** | `manufacturing` | Quality inspection, predictive maintenance, production optimization, supply chain forecasting, defect detection, energy optimization |
| 🏠 **Real Estate** | `realestate` | Price prediction, investment analysis, smart matching, market analysis, property valuation, risk assessment |
| 👥 **Human Resources** | `hr` | Resume screening, performance analysis, talent matching, salary prediction, employee retention, training recommendation |
| 📺 **Media** | `media` | Content recommendation, sentiment monitoring, intelligent creation, content review, trend analysis, copyright protection |
| 🚚 **Logistics** | `logistics` | Route optimization, demand forecasting, warehouse management, delivery scheduling, fleet management, cost optimization |
| 🌾 **Agriculture** | `agriculture` | Crop monitoring, yield prediction, pest identification, soil analysis, weather adaptation, irrigation optimization |
| 🏛️ **Government** | `government` | Smart approval, sentiment analysis, public service QA, policy impact analysis, urban planning, emergency response |

#### 🚫 Zero External Dependencies

```python
# The entire project uses only Python standard library
import os        # File system operations
import json      # Data serialization
import re        # Regular expressions
import shutil    # File operations
import argparse  # Command-line parsing
# ... that's it, no pip install of any third-party packages needed
```

**What this means**:
- **Install and go**: `pip install industryforge` introduces zero transitive dependencies
- **Clean environment**: No conflicts with your existing project dependencies
- **Simple deployment**: Smaller container images, faster CI/CD pipelines
- **Low maintenance**: No need to track and adapt to third-party library breaking changes

#### 🎮 Interactive & Non-Interactive Dual Modes

**Interactive Wizard** (recommended for beginners):
```bash
$ industryforge generate
# or shorthand
$ iforge gen

🚀 IndustryForge Project Generation Wizard
═══════════════════════════════════

📋 Select an industry template:
  [1] 💰 FinTech (finance)
  [2] 🏥 Healthcare (healthcare)
  [3] 🎓 Education (education)
  ...
  [12] 🏛️ Government (government)

👉 Enter number (1-12): 1

📝 Enter project name: my-finance-ai
📁 Enter output directory (default: ./output): ./projects

✅ Project generated successfully!
   📂 Path: ./projects/my-finance-ai
   📄 Files: 27
   🎉 Industry: FinTech
```

**Non-Interactive Command** (ideal for CI/CD and script automation):
```bash
$ industryforge generate --industry finance --name my-finance-ai --output ./projects
```

#### ✅ Built-in Project Validation Engine

```bash
$ industryforge validate ./my-finance-ai

🔍 Validating project: ./my-finance-ai
═══════════════════════════════════

✅ Directory structure .............. Passed
✅ Core files ....................... Passed
✅ Model files ...................... Passed (4/4)
✅ Service files .................... Passed (3/3)
✅ Utility modules .................. Passed (3/3)
✅ Test files ....................... Passed
✅ Configuration files .............. Passed
✅ Documentation files .............. Passed

🎉 Project validation passed! 27 files checked, all compliant.
```

#### 🔄 Smart Variable Substitution

Placeholders in templates are automatically replaced with your project information:

```yaml
# config.yaml generated result example
project:
  name: my-finance-ai        # ← Auto-replaced
  version: "1.0.0"
  industry: finance           # ← Auto-replaced
  description: "FinTech AI Solution"
  author: ""                  # ← Customizable
  created_at: "2026-05-13"   # ← Auto-generated
```

#### 🎨 ANSI Colored Terminal Output

All terminal output features semantic color coding:
- 🟢 **Green**: Success messages
- 🔴 **Red**: Error alerts
- 🟡 **Yellow**: Warning messages
- 🔵 **Blue**: Informational messages
- 🟣 **Purple**: Headers and dividers

---

### 🚀 Quick Start

#### 📋 Prerequisites

- **Python 3.8+** (installed and configured in PATH)
- pip (Python package manager)
- Terminal / Command-line tool

> Check your Python version:
> ```bash
> python --version   # Requires >= 3.8
> ```

#### 📦 Installation

```bash
# Install from PyPI (recommended)
pip install industryforge

# Or install from source
git clone https://github.com/gitstq/IndustryForge.git
cd IndustryForge
pip install .
```

#### ⚡ Three Steps to Get Started

**Step 1: View available templates**
```bash
industryforge list
```

**Step 2: Generate a project (interactive)**
```bash
industryforge generate
```

**Step 3: Enter the project and start developing**
```bash
cd ./output/your-project-name
pip install -r requirements.txt
python main.py
```

#### 🎯 One-Line Project Generation

```bash
# FinTech project
industryforge generate --industry finance --name smart-fraud-detector --output ./projects

# Healthcare project
industryforge generate --industry healthcare --name med-image-analyzer --output ./projects

# Manufacturing project
iforge gen -i manufacturing -n quality-inspector -o ./projects
```

---

### 📖 Detailed Usage Guide

#### 🔧 CLI Commands Overview

| Command | Shorthand | Description |
|---------|-----------|-------------|
| `industryforge list` | `iforge list` | List all available industry templates |
| `industryforge generate` | `iforge gen` | Interactive project generation wizard |
| `industryforge generate --industry <name>` | `iforge gen -i <name>` | Non-interactive project generation |
| `industryforge validate <path>` | `iforge validate <path>` | Validate a generated project |
| `industryforge info <industry>` | `iforge info <industry>` | Show template details |
| `industryforge version` | `iforge version` | Display version information |

#### 📋 `list` -- List All Templates

```bash
$ industryforge list

🔧 IndustryForge Available Templates
═══════════════════════════════════

  #  | Industry        | Identifier      | Models | Services
 ────┼─────────────────┼─────────────────┼────────┼─────────
  1  | 💰 FinTech       | finance         |   4    |   3
  2  | 🏥 Healthcare    | healthcare      |   4    |   3
  3  | 🎓 Education     | education       |   3    |   3
  4  | ⚖️ Legal         | legal           |   4    |   2
  5  | 🛒 E-commerce    | ecommerce       |   4    |   3
  6  | 🏭 Manufacturing | manufacturing   |   4    |   3
  7  | 🏠 Real Estate   | realestate      |   3    |   3
  8  | 👥 HR            | hr              |   3    |   3
  9  | 📺 Media         | media           |   3    |   3
  10 | 🚚 Logistics     | logistics       |   4    |   3
  11 | 🌾 Agriculture   | agriculture     |   4    |   3
  12 | 🏛️ Government    | government      |   4    |   3

  12 industry templates available
```

#### 🏗️ `generate` -- Generate a Project

**Full parameter reference**:

```bash
industryforge generate [OPTIONS]

Options:
  -i, --industry TEXT    Industry template identifier (e.g., finance, healthcare)
  -n, --name TEXT        Project name (default: my-project)
  -o, --output PATH      Output directory (default: ./output)
  -a, --author TEXT      Author name
  -d, --desc TEXT        Project description
  --force                Force overwrite existing directory
  --dry-run              Preview only, do not actually generate files
```

**Usage examples**:

```bash
# Interactive wizard
industryforge generate

# Non-interactive -- basic usage
industryforge generate --industry finance --name myproject --output ./output

# Non-interactive -- full parameters
industryforge generate \
  --industry healthcare \
  --name med-ai-platform \
  --output ./projects \
  --author "John Doe" \
  --desc "Medical Image AI Analysis Platform" \
  --force

# Dry-run mode (preview without generating files)
industryforge generate --industry ecommerce --name shop-ai --dry-run

# Using shorthand commands
iforge gen -i manufacturing -n smart-factory -o ./projects
```

#### 🔍 `info` -- View Template Details

```bash
$ industryforge info finance

💰 FinTech (finance) Template Details
═══════════════════════════════════

📋 Industry Overview:
  AI solution template for the financial industry, covering fraud detection,
  credit scoring, risk assessment, and other core scenarios.

🤖 AI Models (4):
  ├── fraud_detector.py      — Fraud detection model
  ├── credit_scorer.py       — Credit scoring model
  ├── risk_assessor.py       — Risk assessment model
  └── sentiment_analyzer.py  — Sentiment analysis model

⚙️ Business Services (3):
  ├── compliance_service.py  — Compliance checking service
  ├── report_service.py      — Automated reporting service
  └── alert_service.py       — Alert notification service

📁 Generated files: 27
📦 External dependencies: 0
```

#### ✅ `validate` -- Validate a Project

```bash
# Validate a specific project
industryforge validate ./my-finance-ai

# Validate with verbose output
industryforge validate ./my-finance-ai --verbose
```

#### 📂 Generated Project Structure Explained

Each template generates the following project structure (using FinTech as an example):

```
my-finance-ai/
├── README.md                          # Project documentation
├── main.py                            # Application entry point
├── config.yaml                        # Configuration file
├── requirements.txt                   # Python dependency list
├── .env.example                       # Environment variable template
├── .gitignore                         # Git ignore rules
├── docker-compose.yml                 # Docker orchestration config
├── Dockerfile                         # Docker image build
│
├── src/
│   ├── __init__.py
│   ├── models/                        # 🤖 AI Model Layer
│   │   ├── __init__.py
│   │   ├── fraud_detector.py          #   Fraud detection model
│   │   ├── credit_scorer.py           #   Credit scoring model
│   │   ├── risk_assessor.py           #   Risk assessment model
│   │   └── sentiment_analyzer.py      #   Sentiment analysis model
│   │
│   ├── services/                      # ⚙️ Business Service Layer
│   │   ├── __init__.py
│   │   ├── compliance_service.py      #   Compliance checking service
│   │   ├── report_service.py          #   Automated reporting service
│   │   └── alert_service.py           #   Alert notification service
│   │
│   └── utils/                         # 🔧 Utility Modules
│       ├── __init__.py
│       ├── data_loader.py             #   Data loader
│       ├── preprocessing.py           #   Data preprocessing
│       └── validators.py              #   Data validators
│
├── tests/                             # 🧪 Test Suite
│   ├── __init__.py
│   ├── conftest.py                    #   Test configuration & fixtures
│   ├── test_models.py                 #   Model tests
│   ├── test_services.py               #   Service tests
│   └── test_utils.py                  #   Utility tests
│
└── docs/                              # 📚 Project Documentation
    ├── architecture.md                #   Architecture design doc
    └── api.md                         #   API reference doc
```

> **27 files in total**, covering a complete project skeleton with models, services, utilities, tests, documentation, and deployment configuration.

#### ⚙️ Configuration Options

The generated `config.yaml` supports the following configuration items:

```yaml
project:
  name: "my-finance-ai"           # Project name
  version: "1.0.0"                # Project version
  industry: "finance"             # Industry
  description: ""                 # Project description
  author: ""                      # Author information
  created_at: "2026-05-13"       # Creation date

models:
  fraud_detector:
    enabled: true                 # Whether to enable
    threshold: 0.85               # Detection threshold
    batch_size: 32                # Batch processing size
  credit_scorer:
    enabled: true
    model_path: ""                # Model file path

services:
  compliance:
    check_interval: 3600          # Check interval (seconds)
  report:
    format: "pdf"                 # Report format
    auto_generate: false          # Whether to auto-generate

logging:
  level: "INFO"                   # Log level
  file: "logs/app.log"            # Log file path
```

#### 🛠️ Customizing Templates

You can customize the generated project for your specific needs:

1. **Modify models**: Add or adjust AI models in `src/models/`
2. **Extend services**: Add new business services in `src/services/`
3. **Custom utilities**: Add industry-specific utility functions in `src/utils/`
4. **Update configuration**: Modify `config.yaml` to fit your business requirements
5. **Add tests**: Add test cases in `tests/` to ensure code quality

#### 🔮 Advanced Usage

```bash
# Batch-generate projects for multiple industries in CI/CD
for industry in finance healthcare education; do
  industryforge generate \
    --industry $industry \
    --name "${industry}-ai-platform" \
    --output ./projects \
    --force
done

# Auto-validate after generation
industryforge generate --industry logistics --name log-ai && \
industryforge validate ./log-ai

# Use with Docker
cd ./my-finance-ai
docker-compose up -d
```

---

### 💡 Design Philosophy & Roadmap

#### 🧠 Why Pure Python with Zero Dependencies?

| Consideration | Rationale |
|--------------|-----------|
| **Installation experience** | One `pip install` command, no dependency conflicts to resolve |
| **Runtime environment** | Not limited by third-party library versions; runs on any Python 3.8+ environment |
| **Security audit** | Zero external dependencies = zero supply chain attack surface; fully controllable code |
| **Maintenance cost** | No need to track and adapt to third-party library breaking changes |
| **Learning value** | The source code itself serves as a best practice example for the Python standard library |
| **Deployment efficiency** | Smaller container images, faster cold starts, lower resource consumption |

#### 🏗️ Template Engine Architecture

```
┌─────────────────────────────────────────────────┐
│                  CLI Entry Layer                  │
│          (argparse command-line parsing)          │
├─────────────────────────────────────────────────┤
│                Command Routing Layer              │
│    list | generate | validate | info | version   │
├─────────────────────────────────────────────────┤
│              Template Engine Core Layer           │
│  ┌───────────┐ ┌──────────┐ ┌───────────────┐  │
│  │ Template   │ │ Variable │ │ File          │  │
│  │ Loader     │ │ Substit. │ │ Generator     │  │
│  └───────────┘ └──────────┘ └───────────────┘  │
├─────────────────────────────────────────────────┤
│           Industry Template Data Layer           │
│  12 industry templates × (models + services +    │
│  utils + tests + docs)                           │
├─────────────────────────────────────────────────┤
│              Output & Validation Layer            │
│  ┌───────────┐ ┌──────────┐ ┌───────────────┐  │
│  │ File      │ │ ANSI     │ │ Project       │  │
│  │ Writer    │ │ Output   │ │ Validator     │  │
│  └───────────┘ └──────────┘ └───────────────┘  │
└─────────────────────────────────────────────────┘
```

#### 🗺️ Roadmap

| Phase | Version | Planned Features |
|-------|---------|-----------------|
| **Current** | v1.0.0 | 12 industry templates, CLI tool, project validation engine |
| **Near-term** | v1.1.0 | Template customization, more configuration options, output format selection |
| **Mid-term** | v1.2.0 | Plugin system, user-defined templates, template marketplace |
| **Long-term** | v2.0.0 | GUI interface, cloud template registry, team collaboration features |
| **Vision** | v3.0.0 | AI-driven template recommendation, natural language project generation |

---

### 📦 Packaging & Deployment Guide

#### 📥 Installation & Usage

```bash
# Install from PyPI
pip install industryforge

# Upgrade to the latest version
pip install --upgrade industryforge

# Uninstall
pip uninstall industryforge
```

#### 🐳 Docker Usage

```bash
# Use IndustryForge to generate a project
docker run --rm -v $(pwd)/output:/output industryforge \
  generate --industry finance --name myproject --output /output

# Enter the generated project and start it
cd output/myproject
docker-compose up -d
```

Generated projects come with `Dockerfile` and `docker-compose.yml` for containerized deployment:

```bash
# Build the image
docker build -t my-finance-ai .

# Run the container
docker run -d -p 8000:8000 --env-file .env my-finance-ai
```

#### 👨‍💻 Development Setup

```bash
# Clone the repository
git clone https://github.com/gitstq/IndustryForge.git
cd IndustryForge

# Install in development mode
pip install -e .

# Verify installation
industryforge version

# Run tests
python -m pytest tests/

# Code style check
python -m flake8 src/
```

#### 🚀 Deploying Generated Projects

```bash
# 1. Generate a project
industryforge generate --industry finance --name prod-ai --output ./projects

# 2. Navigate to the project directory
cd ./projects/prod-ai

# 3. Install dependencies
pip install -r requirements.txt

# 4. Configure environment variables
cp .env.example .env
# Edit .env file with your actual configuration

# 5. Run the application
python main.py

# 6. Or deploy with Docker
docker-compose up -d --build
```

---

### 🤝 Contributing Guide

We welcome and appreciate contributions of all forms! Whether it's submitting bug reports, improving documentation, or contributing code, every contribution is valuable to the project.

#### 📝 Submitting a Pull Request

1. **Fork** this repository
2. Create a feature branch: `git checkout -b feature/your-feature-name`
3. Commit your changes: `git commit -m "feat: add your feature description"`
4. Push the branch: `git push origin feature/your-feature-name`
5. Submit a **Pull Request**

#### 🐛 Reporting Issues

When submitting an issue, please include the following information:

- **Problem description**: Clearly describe the issue you encountered
- **Steps to reproduce**: List the detailed steps to reproduce the problem
- **Environment info**: Operating system, Python version, IndustryForge version
- **Expected behavior**: Describe what you expect the correct behavior to be
- **Screenshots/Logs**: If applicable, provide relevant screenshots or error logs

#### 📏 Code Style Guidelines

- Follow **PEP 8** coding standards
- Use **type hints** (Type Hints)
- Write **unit tests** to ensure test coverage
- Add clear **docstrings**
- Follow **Conventional Commits** for commit messages:
  - `feat:` New feature
  - `fix:` Bug fix
  - `docs:` Documentation update
  - `refactor:` Code refactoring
  - `test:` Test-related changes
  - `chore:` Build/tooling changes

#### 🏗️ Development Environment

```bash
git clone https://github.com/gitstq/IndustryForge.git
cd IndustryForge
pip install -e .
```

---

### 📄 License

This project is licensed under the **MIT License**.

```
MIT License

Copyright (c) 2026 IndustryForge Contributors

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
```

**In short**: You are free to use, copy, modify, and distribute this software. The only requirement is to retain the copyright and license notices. Commercial use is fully permitted.

---

<div align="center">

**If you find IndustryForge helpful, please give the project a ⭐ Star!**

Made with ❤️ by [IndustryForge Contributors](https://github.com/gitstq/IndustryForge)

</div>
