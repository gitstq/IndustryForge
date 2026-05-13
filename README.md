# IndustryForge

轻量级跨行业AI解决方案模板引擎。零依赖纯Python 3.8+项目。

## 安装

```bash
pip install -e .
```

## 使用

```bash
# 查看所有模板
industryforge list

# 生成项目（非交互）
industryforge generate --industry finance --name myproject --output ./output

# 生成项目（交互式）
industryforge generate --interactive

# 查看模板详情
industryforge info finance

# 验证项目
industryforge validate ./myproject

# 查看版本
industryforge version
```

## 支持的行业模板

| ID | 行业 | 图标 |
|---|---|---|
| finance | 金融服务 | 💰 |
| healthcare | 医疗健康 | 🏥 |
| education | 教育培训 | 🎓 |
| legal | 法律服务 | ⚖️ |
| ecommerce | 电子商务 | 🛒 |
| manufacturing | 智能制造 | 🏭 |
| realestate | 房地产 | 🏠 |
| hr | 人力资源 | 👥 |
| media | 媒体内容 | 📺 |
| logistics | 智慧物流 | 🚚 |
| agriculture | 智慧农业 | 🌾 |
| government | 智慧政务 | 🏛️ |

## 许可证

MIT License
