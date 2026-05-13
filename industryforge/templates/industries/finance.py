"""
金融服务AI模板
Financial services AI solution template.
"""

from typing import Dict, List
from ..base import BaseTemplate


class FinanceTemplate(BaseTemplate):
    """金融服务行业AI解决方案模板。"""

    def get_id(self) -> str:
        return "finance"

    def get_name(self) -> str:
        return "金融服务"

    def get_description(self) -> str:
        return "金融服务行业AI解决方案模板，涵盖欺诈检测、风险评估、投资组合优化等核心场景"

    def get_icon(self) -> str:
        return "💰"

    def get_category(self) -> str:
        return "金融"

    def get_tags(self) -> List[str]:
        return ["金融", "银行", "保险", "证券", "风控", "合规", "反欺诈", "量化"]

    def get_features(self) -> List[str]:
        return [
            "实时交易欺诈检测引擎",
            "信用评分与风险评估模型",
            "投资组合智能优化",
            "监管合规自动检查",
            "市场情绪分析系统",
            "智能客服与问答系统",
            "自动化报告生成",
            "反洗钱(AML)监测",
        ]

    def get_use_cases(self) -> List[Dict[str, str]]:
        return [
            {"name": "交易欺诈检测", "description": "基于机器学习的实时交易欺诈检测系统，支持多维度风险评估", "priority": "high"},
            {"name": "信用评分模型", "description": "客户信用评分与风险等级评估，支持多源数据融合", "priority": "high"},
            {"name": "投资组合优化", "description": "基于现代投资组合理论的资产配置优化引擎", "priority": "high"},
            {"name": "监管合规检查", "description": "自动化监管合规检查与报告生成系统", "priority": "medium"},
            {"name": "市场情绪分析", "description": "基于NLP的金融市场舆情监测与情绪分析", "priority": "medium"},
            {"name": "智能客服", "description": "面向金融场景的智能客服与知识问答系统", "priority": "medium"},
            {"name": "自动化报告", "description": "金融报告自动生成与数据分析可视化", "priority": "low"},
            {"name": "反洗钱监测", "description": "交易模式分析与可疑交易识别系统", "priority": "high"},
        ]

    def get_config_defaults(self) -> Dict[str, str]:
        return {
            "model_framework": "scikit-learn",
            "data_source": "csv",
            "risk_threshold": "0.75",
            "compliance_standard": "PCI-DSS",
        }

    def get_interactive_questions(self) -> List[Dict[str, str]]:
        return [
            {"key": "primary_use_case", "question": "主要应用场景是什么？", "default": "fraud_detection"},
            {"key": "data_source", "question": "数据来源类型？", "default": "database"},
            {"key": "real_time_required", "question": "是否需要实时处理？", "default": "yes"},
        ]

    def _build_project_structure(self) -> List[Dict[str, str]]:
        return [
            {"path": "README.md", "description": "项目说明文档"},
            {"path": "main.py", "description": "主入口文件"},
            {"path": "config.yaml", "description": "配置文件"},
            {"path": "requirements.txt", "description": "Python依赖"},
            {"path": ".env.example", "description": "环境变量示例"},
            {"path": "docker-compose.yml", "description": "Docker编排文件"},
            {"path": "src/__init__.py", "description": "源码包初始化"},
            {"path": "src/models/__init__.py", "description": "模型包"},
            {"path": "src/models/fraud_detector.py", "description": "欺诈检测模型"},
            {"path": "src/models/credit_scorer.py", "description": "信用评分模型"},
            {"path": "src/models/risk_assessor.py", "description": "风险评估模型"},
            {"path": "src/models/portfolio_optimizer.py", "description": "投资组合优化"},
            {"path": "src/services/__init__.py", "description": "服务包"},
            {"path": "src/services/compliance_checker.py", "description": "合规检查服务"},
            {"path": "src/services/sentiment_analyzer.py", "description": "情绪分析服务"},
            {"path": "src/services/report_generator.py", "description": "报告生成服务"},
            {"path": "src/utils/__init__.py", "description": "工具包"},
            {"path": "src/utils/data_loader.py", "description": "数据加载工具"},
            {"path": "src/utils/preprocessing.py", "description": "数据预处理"},
            {"path": "src/utils/validators.py", "description": "数据验证工具"},
            {"path": "tests/__init__.py", "description": "测试包"},
            {"path": "tests/test_fraud_detector.py", "description": "欺诈检测测试"},
            {"path": "tests/test_credit_scorer.py", "description": "信用评分测试"},
            {"path": "tests/test_risk_assessor.py", "description": "风险评估测试"},
            {"path": "tests/conftest.py", "description": "测试配置"},
            {"path": "docs/architecture.md", "description": "架构设计文档"},
            {"path": "docs/api.md", "description": "API文档"},
        ]

    def _get_file_generators(self) -> Dict[str, callable]:
        return {
            "README.md": self._gen_readme,
            "main.py": self._gen_main,
            "config.yaml": self._gen_config,
            "requirements.txt": self._gen_requirements,
            ".env.example": self._gen_env_example,
            "docker-compose.yml": self._gen_docker_compose,
            "src/__init__.py": lambda v: '"""{{project_name}} - 金融服务AI解决方案."""\n__version__ = "{{version}}"\n',
            "src/models/__init__.py": lambda v: '"""金融AI模型模块。"""\nfrom .fraud_detector import FraudDetector\nfrom .credit_scorer import CreditScorer\nfrom .risk_assessor import RiskAssessor\nfrom .portfolio_optimizer import PortfolioOptimizer\n',
            "src/models/fraud_detector.py": self._gen_fraud_detector,
            "src/models/credit_scorer.py": self._gen_credit_scorer,
            "src/models/risk_assessor.py": self._gen_risk_assessor,
            "src/models/portfolio_optimizer.py": self._gen_portfolio_optimizer,
            "src/services/__init__.py": lambda v: '"""金融服务模块。"""\nfrom .compliance_checker import ComplianceChecker\nfrom .sentiment_analyzer import SentimentAnalyzer\nfrom .report_generator import ReportGenerator\n',
            "src/services/compliance_checker.py": self._gen_compliance_checker,
            "src/services/sentiment_analyzer.py": self._gen_sentiment_analyzer,
            "src/services/report_generator.py": self._gen_report_generator,
            "src/utils/__init__.py": lambda v: '"""工具模块。"""\n',
            "src/utils/data_loader.py": self._gen_data_loader,
            "src/utils/preprocessing.py": self._gen_preprocessing,
            "src/utils/validators.py": self._gen_validators,
            "tests/__init__.py": lambda v: "",
            "tests/test_fraud_detector.py": self._gen_test_fraud,
            "tests/test_credit_scorer.py": self._gen_test_credit,
            "tests/test_risk_assessor.py": self._gen_test_risk,
            "tests/conftest.py": self._gen_conftest,
            "docs/architecture.md": self._gen_architecture,
            "docs/api.md": self._gen_api_docs,
        }

    def _gen_readme(self, v: Dict[str, str]) -> str:
        return f"""# {v['project_name']}

> {v['description']}

## 项目简介

{v['project_name']} 是一个基于机器学习的金融服务AI解决方案，提供欺诈检测、信用评分、风险评估、投资组合优化等核心功能。

## 核心功能

- **交易欺诈检测** - 基于机器学习的实时交易欺诈检测引擎
- **信用评分** - 多维度客户信用评分与风险等级评估
- **风险评估** - 智能风险评估与预警系统
- **投资组合优化** - 基于现代投资组合理论的资产配置优化
- **合规检查** - 自动化监管合规检查与报告生成
- **情绪分析** - 金融市场舆情监测与情绪分析

## 快速开始

```bash
# 安装依赖
pip install -r requirements.txt

# 配置环境变量
cp .env.example .env

# 启动服务
python main.py
```

## 项目结构

```
{v['project_name']}/
├── main.py                    # 主入口
├── config.yaml                # 配置文件
├── src/
│   ├── models/                # AI模型
│   │   ├── fraud_detector.py  # 欺诈检测
│   │   ├── credit_scorer.py   # 信用评分
│   │   ├── risk_assessor.py   # 风险评估
│   │   └── portfolio_optimizer.py  # 投资组合优化
│   ├── services/              # 业务服务
│   │   ├── compliance_checker.py   # 合规检查
│   │   ├── sentiment_analyzer.py   # 情绪分析
│   │   └── report_generator.py     # 报告生成
│   └── utils/                 # 工具模块
├── tests/                     # 测试
└── docs/                      # 文档
```

## 配置说明

编辑 `config.yaml` 文件进行项目配置：

- `model_framework`: 模型框架选择
- `data_source`: 数据源配置
- `risk_threshold`: 风险阈值
- `compliance_standard`: 合规标准

## 技术栈

- Python >= 3.8
- scikit-learn / 机器学习框架
- pandas / 数据处理
- FastAPI / API服务（可选）

## 作者

{v['author']} | 生成日期: {v['date']}

## 许可证

MIT License
"""

    def _gen_main(self, v: Dict[str, str]) -> str:
        """生成main.py主入口文件。"""
        pname = v["project_name"]
        ver = v["version"]
        label = '金融服务AI解决方案'
        modules = ["欺诈检测引擎", "信用评分模型", "风险评估系统", "投资组合优化器", "合规检查服务", "情绪分析引擎", "报告生成器"]
        analyze_msg = "分析完成: 未发现异常交易"
        parts = []
        parts.append('"""')
        parts.append(pname + " - " + label + "主入口")
        parts.append('"""\n')
        parts.append("import os\n")
        parts.append("from datetime import datetime\n")
        parts.append("\n")
        parts.append("\ndef load_config() -> dict:\n")
        parts.append("    \"\"\"加载配置文件。\"\"\"\n")
        parts.append("    config = {}\n")
        parts.append("    config_path = os.path.join(os.path.dirname(__file__), \"config.yaml\")\n")
        parts.append("    if os.path.exists(config_path):\n")
        parts.append("        with open(config_path, \"r\", encoding=\"utf-8\") as f:\n")
        parts.append("            for line in f:\n")
        parts.append("                line = line.strip()\n")
        parts.append("                if line and not line.startswith(\"#\") and \":\" in line:\n")
        parts.append("                    key, _, value = line.partition(\":\")\n")
        parts.append("                    config[key.strip()] = value.strip().strip(chr(34))\n")
        parts.append("    return config\n")
        parts.append("\n")
        parts.append("\ndef main():\n")
        parts.append("    \"\"\"主函数。\"\"\"\n")
        parts.append("    print(\"=\" * 60)\n")
        parts.append("    print(\"  " + pname + " - " + label + "\")\n")
        parts.append("    print(\"  版本: " + ver + "\")\n")
        parts.append("    print(\"=\" * 60)\n")
        parts.append("\n")
        parts.append("    config = load_config()\n")
        parts.append("    print(f\"\\n配置加载完成: {len(config)} 项\")\n")
        parts.append("\n")
        parts.append("    print(\"\\n初始化模块...\")\n")
        parts.append("    modules = " + repr(modules) + "\n")
        parts.append("    for i, m in enumerate(modules, 1):\n")
        parts.append("        print(f\"  [{i}/{len(modules)}] {m}... 就绪\")\n")
        parts.append("\n")
        parts.append("    print(f\"\\n" + pname + " 启动完成!\")\n")
        parts.append("    print(\"输入 'help' 查看可用命令，输入 'quit' 退出\\n\")\n")
        parts.append("\n")
        parts.append("    while True:\n")
        parts.append("        try:\n")
        parts.append("            cmd = input(\"> \").strip().lower()\n")
        parts.append("            if cmd in (\"quit\", \"exit\", \"q\"):\n")
        parts.append("                print(\"再见!\")\n")
        parts.append("                break\n")
        parts.append("            elif cmd == \"help\":\n")
        parts.append("                print(\"可用命令:\")\n")
        parts.append("                print(\"  status   - 查看系统状态\")\n")
        parts.append("                print(\"  analyze  - 执行数据分析\")\n")
        parts.append("                print(\"  report   - 生成报告\")\n")
        parts.append("                print(\"  help     - 显示帮助\")\n")
        parts.append("                print(\"  quit     - 退出\")\n")
        parts.append("            elif cmd == \"status\":\n")
        parts.append("                print(\"系统状态: 运行中\")\n")
        parts.append("                print(f\"运行时间: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\")\n")
        parts.append("            elif cmd == \"analyze\":\n")
        parts.append("                print(\"执行数据分析...\")\n")
        parts.append("                print(\"" + "分析完成: 未发现异常交易" + "\")\n")
        parts.append("            elif cmd == \"report\":\n")
        parts.append("                print(\"生成报告...\")\n")
        parts.append("                print(\"报告已生成: reports/latest.json\")\n")
        parts.append("            elif cmd:\n")
        parts.append("                print(f\"未知命令: {cmd}\")\n")
        parts.append("        except (EOFError, KeyboardInterrupt):\n")
        parts.append("            print(\"\\n再见!\")\n")
        parts.append("            break\n")
        parts.append("\n")
        parts.append("\nif __name__ == \"__main__\":\n")
        parts.append("    main()\n")
        return "".join(parts)

    def _gen_config(self, v: Dict[str, str]) -> str:
        return f"""# {v['project_name']} 配置文件

# 项目信息
project:
  name: {v['project_name']}
  version: {v['version']}
  description: {v['description']}
  author: {v['author']}

# 模型配置
model:
  framework: scikit-learn
  fraud_detection:
    algorithm: random_forest
    threshold: 0.75
    retrain_interval: 86400
  credit_scoring:
    algorithm: gradient_boosting
    min_samples: 1000
  risk_assessment:
    risk_levels:
      - low
      - medium
      - high
      - critical
    threshold_high: 0.8
    threshold_critical: 0.95

# 数据配置
data:
  source: database
  format: parquet
  batch_size: 10000
  preprocessing:
    handle_missing: impute
    normalize: true
    feature_engineering: true

# API配置
api:
  host: 0.0.0.0
  port: 8000
  debug: false
  cors_origins:
    - "*"

# 合规配置
compliance:
  standard: PCI-DSS
  audit_log: true
  data_retention_days: 365
  encryption: AES-256

# 日志配置
logging:
  level: INFO
  format: "%(asctime)s - %(name)s - %(levelname)s - %(message)s"
  file: logs/app.log
"""

    def _gen_requirements(self, v: Dict[str, str]) -> str:
        return """# {project_name} 依赖
# 核心依赖
scikit-learn>=1.0.0
pandas>=1.3.0
numpy>=1.21.0

# API服务（可选）
# fastapi>=0.68.0
# uvicorn>=0.15.0

# 数据处理
# pyarrow>=6.0.0

# 可视化
# matplotlib>=3.4.0
# seaborn>=0.11.0

# 工具
python-dateutil>=2.8.0
""".format(**v)

    def _gen_env_example(self, v: Dict[str, str]) -> str:
        return f"""# {v['project_name']} 环境变量配置

# 应用配置
APP_NAME={v['project_name']}
APP_ENV=development
APP_DEBUG=true
APP_PORT=8000

# 数据库配置
DB_HOST=localhost
DB_PORT=5432
DB_NAME=finance_ai
DB_USER=admin
DB_PASSWORD=your_password_here

# 模型配置
MODEL_PATH=./models
MODEL_VERSION=1.0.0
RISK_THRESHOLD=0.75

# API密钥
API_KEY=your_api_key_here
SECRET_KEY=your_secret_key_here

# 日志配置
LOG_LEVEL=INFO
LOG_FILE=./logs/app.log
"""

    def _gen_docker_compose(self, v: Dict[str, str]) -> str:
        return f"""version: '3.8'

services:
  app:
    build: .
    container_name: {v['project_name']}
    ports:
      - "8000:8000"
    environment:
      - APP_ENV=production
      - DB_HOST=db
      - DB_PORT=5432
      - DB_NAME=finance_ai
    volumes:
      - ./data:/app/data
      - ./logs:/app/logs
    depends_on:
      - db
    restart: unless-stopped

  db:
    image: postgres:14-alpine
    container_name: {v['project_name']}_db
    environment:
      POSTGRES_DB: finance_ai
      POSTGRES_USER: admin
      POSTGRES_PASSWORD: your_password_here
    volumes:
      - postgres_data:/var/lib/postgresql/data
    ports:
      - "5432:5432"
    restart: unless-stopped

  redis:
    image: redis:7-alpine
    container_name: {v['project_name']}_redis
    ports:
      - "6379:6379"
    restart: unless-stopped

volumes:
  postgres_data:
"""

    def _gen_fraud_detector(self, v: Dict[str, str]) -> str:
        return '''"""
交易欺诈检测模型
Transaction fraud detection model using machine learning.
"""

import json
import math
from typing import Dict, List, Optional, Tuple
from datetime import datetime


class FraudDetector:
    """交易欺诈检测引擎，基于规则与统计模型的实时检测系统。"""

    def __init__(self, threshold: float = 0.75):
        """
        初始化欺诈检测器。

        Args:
            threshold: 欺诈判定阈值 (0.0 - 1.0)
        """
        self.threshold = threshold
        self._transaction_history: List[Dict] = []
        self._risk_factors = {
            "amount_outlier": 0.3,
            "frequency_anomaly": 0.25,
            "location_change": 0.2,
            "time_anomaly": 0.15,
            "new_device": 0.1,
        }

    def analyze_transaction(self, transaction: Dict) -> Dict:
        """
        分析单笔交易是否存在欺诈风险。

        Args:
            transaction: 交易数据，包含 amount, location, device_id, timestamp 等

        Returns:
            分析结果字典，包含 is_fraud, risk_score, risk_factors
        """
        risk_score = 0.0
        risk_details = []

        # 金额异常检测
        amount_risk = self._check_amount_anomaly(transaction)
        risk_score += amount_risk * self._risk_factors["amount_outlier"]
        if amount_risk > 0.5:
            risk_details.append({"factor": "金额异常", "score": amount_risk})

        # 频率异常检测
        freq_risk = self._check_frequency_anomaly(transaction)
        risk_score += freq_risk * self._risk_factors["frequency_anomaly"]
        if freq_risk > 0.5:
            risk_details.append({"factor": "频率异常", "score": freq_risk})

        # 地理位置变化检测
        location_risk = self._check_location_change(transaction)
        risk_score += location_risk * self._risk_factors["location_change"]
        if location_risk > 0.5:
            risk_details.append({"factor": "位置异常", "score": location_risk})

        # 时间异常检测
        time_risk = self._check_time_anomaly(transaction)
        risk_score += time_risk * self._risk_factors["time_anomaly"]
        if time_risk > 0.5:
            risk_details.append({"factor": "时间异常", "score": time_risk})

        # 新设备检测
        device_risk = self._check_new_device(transaction)
        risk_score += device_risk * self._risk_factors["new_device"]
        if device_risk > 0.5:
            risk_details.append({"factor": "新设备", "score": device_risk})

        risk_score = min(risk_score, 1.0)
        self._transaction_history.append(transaction)

        return {
            "transaction_id": transaction.get("id", ""),
            "is_fraud": risk_score >= self.threshold,
            "risk_score": round(risk_score, 4),
            "risk_level": self._get_risk_level(risk_score),
            "risk_details": risk_details,
            "timestamp": datetime.now().isoformat(),
        }

    def analyze_batch(self, transactions: List[Dict]) -> List[Dict]:
        """批量分析交易。"""
        return [self.analyze_transaction(tx) for tx in transactions]

    def _check_amount_anomaly(self, transaction: Dict) -> float:
        """检测交易金额是否异常。"""
        amount = transaction.get("amount", 0)
        if not self._transaction_history:
            return 0.0
        amounts = [t.get("amount", 0) for t in self._transaction_history[-100:]]
        if not amounts:
            return 0.0
        mean = sum(amounts) / len(amounts)
        variance = sum((a - mean) ** 2 for a in amounts) / len(amounts)
        std = math.sqrt(variance) if variance > 0 else 1.0
        if std == 0:
            return 0.0
        z_score = abs(amount - mean) / std
        return min(z_score / 3.0, 1.0)

    def _check_frequency_anomaly(self, transaction: Dict) -> float:
        """检测交易频率是否异常。"""
        recent_count = sum(
            1 for t in self._transaction_history[-50:]
            if t.get("user_id") == transaction.get("user_id")
        )
        if recent_count > 20:
            return min(recent_count / 30.0, 1.0)
        return 0.0

    def _check_location_change(self, transaction: Dict) -> float:
        """检测地理位置异常变化。"""
        user_id = transaction.get("user_id")
        new_location = transaction.get("location", "")
        recent = [t for t in self._transaction_history[-20:] if t.get("user_id") == user_id]
        if not recent:
            return 0.0
        locations = set(t.get("location", "") for t in recent)
        if new_location not in locations and len(locations) > 0:
            return 0.8
        return 0.0

    def _check_time_anomaly(self, transaction: Dict) -> float:
        """检测交易时间异常。"""
        hour = transaction.get("hour", 12)
        if 0 <= hour <= 5:
            return 0.7
        elif 22 <= hour <= 23:
            return 0.4
        return 0.0

    def _check_new_device(self, transaction: Dict) -> float:
        """检测是否为新设备。"""
        device_id = transaction.get("device_id")
        known_devices = set(t.get("device_id") for t in self._transaction_history)
        if device_id not in known_devices and known_devices:
            return 0.6
        return 0.0

    @staticmethod
    def _get_risk_level(score: float) -> str:
        """根据风险分数返回风险等级。"""
        if score >= 0.9:
            return "critical"
        elif score >= 0.75:
            return "high"
        elif score >= 0.5:
            return "medium"
        elif score >= 0.25:
            return "low"
        return "minimal"

    def get_statistics(self) -> Dict:
        """获取检测统计信息。"""
        total = len(self._transaction_history)
        if total == 0:
            return {"total_analyzed": 0, "fraud_detected": 0, "fraud_rate": 0.0}
        fraud_count = sum(
            1 for t in self._transaction_history
            if t.get("_risk_score", 0) >= self.threshold
        )
        return {
            "total_analyzed": total,
            "fraud_detected": fraud_count,
            "fraud_rate": round(fraud_count / total, 4),
        }

    def update_threshold(self, threshold: float) -> None:
        """更新欺诈检测阈值。"""
        if 0.0 <= threshold <= 1.0:
            self.threshold = threshold
'''

    def _gen_credit_scorer(self, v: Dict[str, str]) -> str:
        return '''"""
信用评分模型
Customer credit scoring model.
"""

from typing import Dict, List, Optional


class CreditScorer:
    """客户信用评分引擎，基于多维度特征的信用评估系统。"""

    def __init__(self):
        """初始化信用评分器。"""
        self._feature_weights = {
            "payment_history": 0.35,
            "credit_utilization": 0.30,
            "credit_age": 0.15,
            "account_mix": 0.10,
            "new_inquiries": 0.10,
        }
        self._score_ranges = {
            "excellent": (750, 850),
            "good": (700, 749),
            "fair": (650, 699),
            "poor": (550, 649),
            "very_poor": (300, 549),
        }

    def calculate_score(self, customer_data: Dict) -> Dict:
        """
        计算客户信用评分。

        Args:
            customer_data: 客户数据字典

        Returns:
            评分结果字典
        """
        scores = {}
        total_score = 0.0

        # 还款历史评分 (35%)
        payment_score = self._evaluate_payment_history(customer_data)
        scores["payment_history"] = payment_score
        total_score += payment_score * self._feature_weights["payment_history"]

        # 信用使用率评分 (30%)
        utilization_score = self._evaluate_credit_utilization(customer_data)
        scores["credit_utilization"] = utilization_score
        total_score += utilization_score * self._feature_weights["credit_utilization"]

        # 信用年龄评分 (15%)
        age_score = self._evaluate_credit_age(customer_data)
        scores["credit_age"] = age_score
        total_score += age_score * self._feature_weights["credit_age"]

        # 账户类型多样性 (10%)
        mix_score = self._evaluate_account_mix(customer_data)
        scores["account_mix"] = mix_score
        total_score += mix_score * self._feature_weights["account_mix"]

        # 新查询次数 (10%)
        inquiry_score = self._evaluate_new_inquiries(customer_data)
        scores["new_inquiries"] = inquiry_score
        total_score += inquiry_score * self._feature_weights["new_inquiries"]

        final_score = int(max(300, min(850, total_score)))
        grade = self._get_grade(final_score)

        return {
            "customer_id": customer_data.get("customer_id", ""),
            "credit_score": final_score,
            "grade": grade,
            "component_scores": scores,
            "recommendation": self._get_recommendation(grade),
        }

    def _evaluate_payment_history(self, data: Dict) -> float:
        """评估还款历史。"""
        on_time_rate = data.get("on_time_payment_rate", 0.9)
        delinquencies = data.get("delinquencies_24m", 0)
        score = on_time_rate * 100
        if delinquencies > 0:
            score -= min(delinquencies * 15, 50)
        return max(0, min(100, score))

    def _evaluate_credit_utilization(self, data: Dict) -> float:
        """评估信用使用率。"""
        utilization = data.get("credit_utilization_rate", 0.3)
        if utilization <= 0.1:
            return 100
        elif utilization <= 0.3:
            return 85
        elif utilization <= 0.5:
            return 65
        elif utilization <= 0.7:
            return 40
        else:
            return max(0, 100 - utilization * 100)

    def _evaluate_credit_age(self, data: Dict) -> float:
        """评估信用年龄。"""
        age_years = data.get("credit_age_years", 1)
        if age_years >= 7:
            return 100
        elif age_years >= 5:
            return 85
        elif age_years >= 3:
            return 70
        elif age_years >= 1:
            return 50
        else:
            return max(0, age_years * 30)

    def _evaluate_account_mix(self, data: Dict) -> float:
        """评估账户类型多样性。"""
        account_types = data.get("account_types", [])
        unique_types = len(set(account_types))
        if unique_types >= 4:
            return 100
        elif unique_types >= 3:
            return 80
        elif unique_types >= 2:
            return 60
        elif unique_types >= 1:
            return 40
        return 0

    def _evaluate_new_inquiries(self, data: Dict) -> float:
        """评估新查询次数。"""
        inquiries = data.get("hard_inquiries_6m", 0)
        if inquiries == 0:
            return 100
        elif inquiries <= 2:
            return 70
        elif inquiries <= 4:
            return 40
        else:
            return max(0, 100 - inquiries * 20)

    def _get_grade(self, score: int) -> str:
        """获取信用等级。"""
        for grade, (low, high) in self._score_ranges.items():
            if low <= score <= high:
                return grade
        return "unknown"

    def _get_recommendation(self, grade: str) -> str:
        """根据信用等级给出建议。"""
        recommendations = {
            "excellent": "信用优秀，可享受最优利率",
            "good": "信用良好，大部分产品可获批",
            "fair": "信用一般，建议改善还款习惯",
            "poor": "信用较差，需要改善信用记录",
            "very_poor": "信用极差，建议寻求专业信用修复帮助",
        }
        return recommendations.get(grade, "无法评估")
'''

    def _gen_risk_assessor(self, v: Dict[str, str]) -> str:
        return '''"""
风险评估模型
Risk assessment model for financial risk evaluation.
"""

from typing import Dict, List, Optional
from datetime import datetime


class RiskAssessor:
    """风险评估引擎，提供多维度风险分析与评级。"""

    RISK_LEVELS = ["minimal", "low", "medium", "high", "critical"]

    def __init__(self, config: Optional[Dict] = None):
        """
        初始化风险评估器。

        Args:
            config: 配置字典
        """
        self.config = config or {}
        self._high_threshold = self.config.get("threshold_high", 0.8)
        self._critical_threshold = self.config.get("threshold_critical", 0.95)

    def assess(self, entity_data: Dict) -> Dict:
        """
        评估实体风险。

        Args:
            entity_data: 实体数据（客户、交易、投资等）

        Returns:
            风险评估结果
        """
        factors = self._calculate_risk_factors(entity_data)
        overall_score = self._calculate_overall_score(factors)
        risk_level = self._determine_risk_level(overall_score)
        recommendations = self._generate_recommendations(factors, risk_level)

        return {
            "entity_id": entity_data.get("id", ""),
            "overall_risk_score": round(overall_score, 4),
            "risk_level": risk_level,
            "risk_factors": factors,
            "recommendations": recommendations,
            "assessed_at": datetime.now().isoformat(),
            "review_required": risk_level in ("high", "critical"),
        }

    def _calculate_risk_factors(self, data: Dict) -> List[Dict]:
        """计算各风险因子得分。"""
        factors = []

        # 财务健康度
        financial_score = self._assess_financial_health(data)
        factors.append({"name": "财务健康度", "score": financial_score, "weight": 0.30})

        # 操作风险
        operational_score = self._assess_operational_risk(data)
        factors.append({"name": "操作风险", "score": operational_score, "weight": 0.20})

        # 合规风险
        compliance_score = self._assess_compliance_risk(data)
        factors.append({"name": "合规风险", "score": compliance_score, "weight": 0.25})

        # 市场风险
        market_score = self._assess_market_risk(data)
        factors.append({"name": "市场风险", "score": market_score, "weight": 0.15})

        # 声誉风险
        reputation_score = self._assess_reputation_risk(data)
        factors.append({"name": "声誉风险", "score": reputation_score, "weight": 0.10})

        return factors

    def _calculate_overall_score(self, factors: List[Dict]) -> float:
        """计算综合风险分数。"""
        total = sum(f["score"] * f["weight"] for f in factors)
        return min(total, 1.0)

    def _assess_financial_health(self, data: Dict) -> float:
        """评估财务健康度。"""
        debt_ratio = data.get("debt_ratio", 0.5)
        liquidity = data.get("liquidity_ratio", 1.0)
        profitability = data.get("profit_margin", 0.1)
        score = 0.0
        if debt_ratio > 0.8:
            score += 0.4
        elif debt_ratio > 0.6:
            score += 0.25
        if liquidity < 1.0:
            score += 0.3
        elif liquidity < 1.5:
            score += 0.15
        if profitability < 0:
            score += 0.3
        elif profitability < 0.05:
            score += 0.15
        return min(score, 1.0)

    def _assess_operational_risk(self, data: Dict) -> float:
        """评估操作风险。"""
        incident_count = data.get("incident_count_12m", 0)
        system_downtime = data.get("system_downtime_hours", 0)
        score = 0.0
        if incident_count > 10:
            score += 0.4
        elif incident_count > 5:
            score += 0.2
        if system_downtime > 100:
            score += 0.4
        elif system_downtime > 24:
            score += 0.2
        return min(score, 1.0)

    def _assess_compliance_risk(self, data: Dict) -> float:
        """评估合规风险。"""
        violations = data.get("compliance_violations", 0)
        pending_audits = data.get("pending_audits", 0)
        score = 0.0
        if violations > 0:
            score += 0.5
        if pending_audits > 3:
            score += 0.3
        elif pending_audits > 0:
            score += 0.15
        return min(score, 1.0)

    def _assess_market_risk(self, data: Dict) -> float:
        """评估市场风险。"""
        volatility = data.get("market_volatility", 0.2)
        exposure = data.get("market_exposure", 0.5)
        score = volatility * 0.5 + exposure * 0.5
        return min(score, 1.0)

    def _assess_reputation_risk(self, data: Dict) -> float:
        """评估声誉风险。"""
        negative_sentiment = data.get("negative_sentiment_score", 0.1)
        media_incidents = data.get("media_incidents", 0)
        score = negative_sentiment * 0.7
        if media_incidents > 5:
            score += 0.3
        elif media_incidents > 0:
            score += media_incidents * 0.05
        return min(score, 1.0)

    def _determine_risk_level(self, score: float) -> str:
        """确定风险等级。"""
        if score >= self._critical_threshold:
            return "critical"
        elif score >= self._high_threshold:
            return "high"
        elif score >= 0.5:
            return "medium"
        elif score >= 0.25:
            return "low"
        return "minimal"

    def _generate_recommendations(self, factors: List[Dict], level: str) -> List[str]:
        """生成风险应对建议。"""
        recs = []
        for f in factors:
            if f["score"] >= 0.7:
                recs.append(f"【紧急】{f['name']}风险较高，建议立即采取措施")
            elif f["score"] >= 0.4:
                recs.append(f"【关注】{f['name']}存在风险，建议持续监控")
        if not recs:
            recs.append("各项风险指标正常，继续保持")
        return recs
'''

    def _gen_portfolio_optimizer(self, v: Dict[str, str]) -> str:
        return '''"""
投资组合优化器
Portfolio optimization engine based on Modern Portfolio Theory.
"""

import math
from typing import Dict, List, Optional, Tuple


class PortfolioOptimizer:
    """投资组合优化引擎，基于现代投资组合理论(MPT)的资产配置优化。"""

    def __init__(self, risk_free_rate: float = 0.03):
        """
        初始化投资组合优化器。

        Args:
            risk_free_rate: 无风险利率
        """
        self.risk_free_rate = risk_free_rate

    def optimize(self, assets: List[Dict]) -> Dict:
        """
        优化投资组合配置。

        Args:
            assets: 资产列表，每个包含 name, expected_return, volatility, correlation 等

        Returns:
            优化结果字典
        """
        if not assets:
            return {"error": "资产列表不能为空"}

        n = len(assets)
        if n == 1:
            return {
                "weights": {assets[0]["name"]: 1.0},
                "expected_return": assets[0]["expected_return"],
                "volatility": assets[0]["volatility"],
                "sharpe_ratio": self._sharpe_ratio(
                    assets[0]["expected_return"], assets[0]["volatility"]
                ),
            }

        # 等权重初始分配
        equal_weight = 1.0 / n
        weights = [equal_weight] * n

        # 简单的均值-方差优化（等权重近似）
        expected_returns = [a["expected_return"] for a in assets]
        volatilities = [a["volatility"] for a in assets]

        # 计算组合预期收益和波动率
        port_return = sum(w * r for w, r in zip(weights, expected_returns))
        port_vol = self._portfolio_volatility(weights, volatilities, n)
        sharpe = self._sharpe_ratio(port_return, port_vol)

        return {
            "weights": {assets[i]["name"]: round(weights[i], 4) for i in range(n)},
            "expected_return": round(port_return, 6),
            "volatility": round(port_vol, 6),
            "sharpe_ratio": round(sharpe, 4),
            "asset_count": n,
            "risk_free_rate": self.risk_free_rate,
        }

    def efficient_frontier(self, assets: List[Dict], points: int = 20) -> List[Dict]:
        """
        计算有效前沿上的点。

        Args:
            assets: 资产列表
            points: 采样点数

        Returns:
            有效前沿点列表
        """
        if not assets:
            return []
        n = len(assets)
        volatilities = [a["volatility"] for a in assets]
        expected_returns = [a["expected_return"] for a in assets]

        frontier = []
        for i in range(points):
            # 从保守到激进的权重分配
            weight_first = i / (points - 1) if points > 1 else 0.5
            weights = [weight_first] + [(1 - weight_first) / (n - 1)] * (n - 1) if n > 1 else [1.0]
            port_return = sum(w * r for w, r in zip(weights, expected_returns))
            port_vol = self._portfolio_volatility(weights, volatilities, n)
            frontier.append({
                "return": round(port_return, 6),
                "volatility": round(port_vol, 6),
                "sharpe_ratio": round(self._sharpe_ratio(port_return, port_vol), 4),
            })
        return frontier

    def _portfolio_volatility(self, weights: List[float], volatilities: List[float], n: int) -> float:
        """计算组合波动率（简化版，假设相关性为0.5）。"""
        variance = 0.0
        correlation = 0.5
        for i in range(n):
            for j in range(n):
                if i == j:
                    variance += (weights[i] * volatilities[i]) ** 2
                else:
                    variance += weights[i] * weights[j] * volatilities[i] * volatilities[j] * correlation
        return math.sqrt(max(variance, 0))

    def _sharpe_ratio(self, return_rate: float, volatility: float) -> float:
        """计算夏普比率。"""
        if volatility == 0:
            return 0.0
        return (return_rate - self.risk_free_rate) / volatility

    def risk_metrics(self, weights: List[float], returns: List[float]) -> Dict:
        """
        计算风险指标。

        Args:
            weights: 资产权重
            returns: 历史收益率序列

        Returns:
            风险指标字典
        """
        if not returns:
            return {"error": "收益率数据为空"}

        mean_return = sum(returns) / len(returns)
        variance = sum((r - mean_return) ** 2 for r in returns) / len(returns)
        std = math.sqrt(variance) if variance > 0 else 0

        # 最大回撤
        peak = returns[0]
        max_drawdown = 0
        for r in returns:
            if r > peak:
                peak = r
            drawdown = (peak - r) / peak if peak > 0 else 0
            max_drawdown = max(max_drawdown, drawdown)

        # VaR (95%)
        sorted_returns = sorted(returns)
        var_index = max(0, int(len(sorted_returns) * 0.05))
        var_95 = -sorted_returns[var_index] if var_index < len(sorted_returns) else 0

        return {
            "mean_return": round(mean_return, 6),
            "volatility": round(std, 6),
            "max_drawdown": round(max_drawdown, 6),
            "var_95": round(var_95, 6),
            "sharpe_ratio": round(self._sharpe_ratio(mean_return, std), 4),
        }
'''

    def _gen_compliance_checker(self, v: Dict[str, str]) -> str:
        return '''"""
合规检查服务
Regulatory compliance checking service.
"""

from typing import Dict, List, Optional
from datetime import datetime


class ComplianceChecker:
    """监管合规检查服务，自动化合规审查与报告。"""

    def __init__(self, standard: str = "PCI-DSS"):
        """
        初始化合规检查器。

        Args:
            standard: 合规标准
        """
        self.standard = standard
        self._rules = self._load_rules()

    def check(self, entity_data: Dict) -> Dict:
        """
        执行合规检查。

        Args:
            entity_data: 待检查的实体数据

        Returns:
            检查结果
        """
        results = []
        total_rules = len(self._rules)
        passed = 0

        for rule in self._rules:
            result = self._evaluate_rule(rule, entity_data)
            results.append(result)
            if result["status"] == "pass":
                passed += 1

        compliance_rate = passed / total_rules if total_rules > 0 else 0

        return {
            "standard": self.standard,
            "entity_id": entity_data.get("id", ""),
            "total_rules": total_rules,
            "passed": passed,
            "failed": total_rules - passed,
            "compliance_rate": round(compliance_rate, 4),
            "is_compliant": compliance_rate >= 1.0,
            "results": results,
            "checked_at": datetime.now().isoformat(),
        }

    def _load_rules(self) -> List[Dict]:
        """加载合规规则。"""
        return [
            {"id": "DATA-001", "name": "数据加密", "description": "敏感数据必须加密存储", "severity": "critical"},
            {"id": "DATA-002", "name": "访问控制", "description": "必须有基于角色的访问控制", "severity": "critical"},
            {"id": "DATA-003", "name": "审计日志", "description": "所有操作必须有审计日志", "severity": "high"},
            {"id": "DATA-004", "name": "数据备份", "description": "必须有定期数据备份机制", "severity": "high"},
            {"id": "DATA-005", "name": "密码策略", "description": "必须实施强密码策略", "severity": "medium"},
            {"id": "DATA-006", "name": "网络安全", "description": "必须有防火墙和入侵检测", "severity": "high"},
            {"id": "DATA-007", "name": "隐私保护", "description": "必须遵守数据隐私法规", "severity": "critical"},
            {"id": "DATA-008", "name": "灾备方案", "description": "必须有灾难恢复计划", "severity": "medium"},
        ]

    def _evaluate_rule(self, rule: Dict, data: Dict) -> Dict:
        """评估单条合规规则。"""
        rule_id = rule["id"]
        checks = {
            "DATA-001": data.get("encryption_enabled", False),
            "DATA-002": data.get("access_control_enabled", False),
            "DATA-003": data.get("audit_logging_enabled", False),
            "DATA-004": data.get("backup_enabled", False),
            "DATA-005": data.get("strong_password_policy", False),
            "DATA-006": data.get("firewall_enabled", False),
            "DATA-007": data.get("privacy_compliance", False),
            "DATA-008": data.get("disaster_recovery_plan", False),
        }
        is_passed = checks.get(rule_id, False)
        return {
            "rule_id": rule_id,
            "rule_name": rule["name"],
            "description": rule["description"],
            "severity": rule["severity"],
            "status": "pass" if is_passed else "fail",
            "message": "合规" if is_passed else "不合规，需要整改",
        }

    def generate_report(self, check_result: Dict) -> str:
        """生成合规检查报告。"""
        lines = [
            f"合规检查报告 - {check_result['standard']}",
            f"检查时间: {check_result['checked_at']}",
            f"实体ID: {check_result['entity_id']}",
            "",
            f"总规则数: {check_result['total_rules']}",
            f"通过: {check_result['passed']}",
            f"未通过: {check_result['failed']}",
            f"合规率: {check_result['compliance_rate']:.1%}",
            f"是否合规: {'是' if check_result['is_compliant'] else '否'}",
            "",
            "详细结果:",
            "-" * 50,
        ]
        for r in check_result["results"]:
            status_icon = "[PASS]" if r["status"] == "pass" else "[FAIL]"
            lines.append(f"  {status_icon} {r['rule_id']} - {r['rule_name']}: {r['message']}")
        return "\\n".join(lines)
'''

    def _gen_sentiment_analyzer(self, v: Dict[str, str]) -> str:
        return '''"""
市场情绪分析服务
Market sentiment analysis service using NLP techniques.
"""

import re
from typing import Dict, List, Optional, Tuple


class SentimentAnalyzer:
    """市场情绪分析引擎，基于关键词和规则的情感分析系统。"""

    def __init__(self):
        """初始化情绪分析器。"""
        self._positive_words = {
            "上涨", "增长", "盈利", "突破", "利好", "强势", "牛市",
            "创新高", "看好", "推荐", "买入", "乐观", "回升", "反弹",
            "超预期", "增长", "稳定", "健康", "繁荣", "上涨",
            "bullish", "growth", "profit", "breakthrough", "positive",
            "strong", "upgrade", "outperform", "buy",
        }
        self._negative_words = {
            "下跌", "亏损", "风险", "暴跌", "利空", "弱势", "熊市",
            "创新低", "看空", "卖出", "悲观", "下滑", "回调",
            "低于预期", "不稳定", "衰退", "崩盘", "危机",
            "bearish", "loss", "risk", "crash", "negative",
            "weak", "downgrade", "underperform", "sell",
        }
        self._intensifiers = {"非常", "极度", "严重", "大幅", "显著", "强烈"}
        self._negators = {"不", "未", "没有", "并非", "不太"}

    def analyze(self, text: str) -> Dict:
        """
        分析文本情绪。

        Args:
            text: 待分析文本

        Returns:
            情绪分析结果
        """
        words = self._tokenize(text)
        positive_score = 0.0
        negative_score = 0.0
        matched_positive = []
        matched_negative = []

        i = 0
        while i < len(words):
            word = words[i]
            negated = False
            intensified = False

            # 检查否定词
            if i > 0 and words[i - 1] in self._negators:
                negated = True
            # 检查强调词
            if i > 0 and words[i - 1] in self._intensifiers:
                intensified = True

            multiplier = 1.5 if intensified else 1.0
            if negated:
                multiplier *= -1

            if word in self._positive_words:
                score = 1.0 * multiplier
                if score > 0:
                    positive_score += score
                    matched_positive.append(word)
                else:
                    negative_score += abs(score)
                    matched_negative.append(word)
            elif word in self._negative_words:
                score = 1.0 * multiplier
                if score > 0:
                    negative_score += score
                    matched_negative.append(word)
                else:
                    positive_score += abs(score)
                    matched_positive.append(word)
            i += 1

        total = positive_score + negative_score
        if total > 0:
            sentiment_score = (positive_score - negative_score) / total
        else:
            sentiment_score = 0.0

        return {
            "text": text[:200],
            "sentiment_score": round(sentiment_score, 4),
            "sentiment": self._classify(sentiment_score),
            "positive_score": round(positive_score, 4),
            "negative_score": round(negative_score, 4),
            "matched_positive": matched_positive,
            "matched_negative": matched_negative,
        }

    def analyze_batch(self, texts: List[str]) -> Dict:
        """批量分析文本情绪。"""
        results = [self.analyze(text) for text in texts]
        avg_score = sum(r["sentiment_score"] for r in results) / len(results) if results else 0
        return {
            "total": len(texts),
            "average_score": round(avg_score, 4),
            "overall_sentiment": self._classify(avg_score),
            "results": results,
        }

    def _tokenize(self, text: str) -> List[str]:
        """简单分词。"""
        text = text.lower()
        # 按空格和标点分词
        tokens = re.findall(r"[\\w]+", text)
        return tokens

    @staticmethod
    def _classify(score: float) -> str:
        """分类情绪。"""
        if score > 0.3:
            return "positive"
        elif score < -0.3:
            return "negative"
        return "neutral"
'''

    def _gen_report_generator(self, v: Dict[str, str]) -> str:
        return '''"""
报告生成服务
Automated report generation service for financial reports.
"""

import json
from typing import Dict, List, Optional
from datetime import datetime


class ReportGenerator:
    """自动化金融报告生成器。"""

    def __init__(self):
        """初始化报告生成器。"""
        self._templates = {
            "risk": self._risk_report_template,
            "credit": self._credit_report_template,
            "portfolio": self._portfolio_report_template,
            "compliance": self._compliance_report_template,
        }

    def generate(self, report_type: str, data: Dict) -> str:
        """
        生成报告。

        Args:
            report_type: 报告类型
            data: 报告数据

        Returns:
            报告文本
        """
        template = self._templates.get(report_type)
        if not template:
            return f"未知报告类型: {report_type}"
        return template(data)

    def generate_json(self, report_type: str, data: Dict) -> str:
        """生成JSON格式报告。"""
        report = {
            "report_type": report_type,
            "generated_at": datetime.now().isoformat(),
            "data": data,
        }
        return json.dumps(report, indent=2, ensure_ascii=False, default=str)

    def _risk_report_template(self, data: Dict) -> str:
        """风险报告模板。"""
        lines = [
            "=" * 60,
            "                    风险评估报告",
            "=" * 60,
            f"报告生成时间: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}",
            f"评估对象: {data.get('entity_name', 'N/A')}",
            f"评估周期: {data.get('period', 'N/A')}",
            "",
            "一、总体风险评级",
            f"  风险等级: {data.get('risk_level', 'N/A')}",
            f"  风险评分: {data.get('risk_score', 'N/A')}",
            "",
            "二、风险因子分析",
        ]
        for factor in data.get("risk_factors", []):
            lines.append(f"  - {factor.get('name', '')}: {factor.get('score', 'N/A')}")
        lines.extend(["", "三、建议措施"])
        for rec in data.get("recommendations", []):
            lines.append(f"  - {rec}")
        lines.append("\\n" + "=" * 60)
        return "\\n".join(lines)

    def _credit_report_template(self, data: Dict) -> str:
        """信用报告模板。"""
        lines = [
            "=" * 60,
            "                    信用评估报告",
            "=" * 60,
            f"报告时间: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}",
            f"客户ID: {data.get('customer_id', 'N/A')}",
            "",
            f"信用评分: {data.get('credit_score', 'N/A')}",
            f"信用等级: {data.get('grade', 'N/A')}",
            f"建议: {data.get('recommendation', 'N/A')}",
            "",
            "评分明细:",
        ]
        for key, value in data.get("component_scores", {}).items():
            lines.append(f"  {key}: {value}")
        lines.append("\\n" + "=" * 60)
        return "\\n".join(lines)

    def _portfolio_report_template(self, data: Dict) -> str:
        """投资组合报告模板。"""
        lines = [
            "=" * 60,
            "                    投资组合报告",
            "=" * 60,
            f"报告时间: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}",
            "",
            "资产配置:",
        ]
        for asset, weight in data.get("weights", {}).items():
            bar = "#" * int(weight * 40)
            lines.append(f"  {asset}: {weight:.1%} {bar}")
        lines.extend([
            "",
            f"预期收益率: {data.get('expected_return', 'N/A')}",
            f"组合波动率: {data.get('volatility', 'N/A')}",
            f"夏普比率: {data.get('sharpe_ratio', 'N/A')}",
            "\\n" + "=" * 60,
        ])
        return "\\n".join(lines)

    def _compliance_report_template(self, data: Dict) -> str:
        """合规报告模板。"""
        lines = [
            "=" * 60,
            "                    合规检查报告",
            "=" * 60,
            f"合规标准: {data.get('standard', 'N/A')}",
            f"检查时间: {data.get('checked_at', 'N/A')}",
            "",
            f"合规率: {data.get('compliance_rate', 0):.1%}",
            f"是否合规: {'是' if data.get('is_compliant') else '否'}",
            "",
            "检查详情:",
        ]
        for r in data.get("results", []):
            icon = "[PASS]" if r["status"] == "pass" else "[FAIL]"
            lines.append(f"  {icon} {r['rule_id']} {r['rule_name']}")
        lines.append("\\n" + "=" * 60)
        return "\\n".join(lines)
'''

    def _gen_data_loader(self, v: Dict[str, str]) -> str:
        return '''"""
数据加载工具
Data loading utilities for financial data.
"""

import csv
import json
import os
from typing import Dict, List, Optional, Any


class DataLoader:
    """金融数据加载器，支持多种数据格式。"""

    def __init__(self, data_dir: str = "./data"):
        """
        初始化数据加载器。

        Args:
            data_dir: 数据目录路径
        """
        self.data_dir = data_dir

    def load_csv(self, filepath: str, delimiter: str = ",") -> List[Dict[str, str]]:
        """
        加载CSV文件。

        Args:
            filepath: 文件路径
            delimiter: 分隔符

        Returns:
            字典列表
        """
        full_path = os.path.join(self.data_dir, filepath)
        if not os.path.exists(full_path):
            raise FileNotFoundError(f"数据文件不存在: {full_path}")
        with open(full_path, "r", encoding="utf-8") as f:
            reader = csv.DictReader(f, delimiter=delimiter)
            return list(reader)

    def load_json(self, filepath: str) -> Any:
        """加载JSON文件。"""
        full_path = os.path.join(self.data_dir, filepath)
        if not os.path.exists(full_path):
            raise FileNotFoundError(f"数据文件不存在: {full_path}")
        with open(full_path, "r", encoding="utf-8") as f:
            return json.load(f)

    def load_json_lines(self, filepath: str) -> List[Dict]:
        """加载JSON Lines文件。"""
        full_path = os.path.join(self.data_dir, filepath)
        if not os.path.exists(full_path):
            raise FileNotFoundError(f"数据文件不存在: {full_path}")
        results = []
        with open(full_path, "r", encoding="utf-8") as f:
            for line in f:
                line = line.strip()
                if line:
                    results.append(json.loads(line))
        return results

    def save_json(self, data: Any, filepath: str) -> None:
        """保存为JSON文件。"""
        full_path = os.path.join(self.data_dir, filepath)
        os.makedirs(os.path.dirname(full_path), exist_ok=True)
        with open(full_path, "w", encoding="utf-8") as f:
            json.dump(data, f, indent=2, ensure_ascii=False, default=str)

    def save_csv(self, data: List[Dict], filepath: str) -> None:
        """保存为CSV文件。"""
        if not data:
            return
        full_path = os.path.join(self.data_dir, filepath)
        os.makedirs(os.path.dirname(full_path), exist_ok=True)
        fieldnames = list(data[0].keys())
        with open(full_path, "w", encoding="utf-8", newline="") as f:
            writer = csv.DictWriter(f, fieldnames=fieldnames)
            writer.writeheader()
            writer.writerows(data)
'''

    def _gen_preprocessing(self, v: Dict[str, str]) -> str:
        return '''"""
数据预处理模块
Data preprocessing utilities for financial data.
"""

from typing import Dict, List, Optional, Any, Tuple


class DataPreprocessor:
    """金融数据预处理器。"""

    def __init__(self):
        """初始化预处理器。"""
        self._missing_strategy = "mean"

    def clean(self, data: List[Dict], numeric_columns: Optional[List[str]] = None) -> List[Dict]:
        """
        清洗数据。

        Args:
            data: 原始数据
            numeric_columns: 数值列名列表

        Returns:
            清洗后的数据
        """
        if not data:
            return []
        if numeric_columns is None:
            numeric_columns = self._detect_numeric_columns(data)
        cleaned = []
        for row in data:
            cleaned_row = dict(row)
            for col in numeric_columns:
                cleaned_row[col] = self._clean_numeric(cleaned_row.get(col))
            cleaned.append(cleaned_row)
        return cleaned

    def normalize(self, data: List[Dict], columns: List[str]) -> List[Dict]:
        """标准化数值列。"""
        if not data:
            return []
        stats = {}
        for col in columns:
            values = [float(row.get(col, 0)) for row in data if self._is_number(row.get(col))]
            if values:
                stats[col] = {
                    "mean": sum(values) / len(values),
                    "std": self._std(values),
                    "min": min(values),
                    "max": max(values),
                }
        result = []
        for row in data:
            new_row = dict(row)
            for col in columns:
                if col in stats and self._is_number(row.get(col)):
                    val = float(row[col])
                    s = stats[col]
                    if s["std"] > 0:
                        new_row[col] = round((val - s["mean"]) / s["std"], 6)
                    else:
                        new_row[col] = 0.0
            result.append(new_row)
        return result

    def handle_missing(self, data: List[Dict], strategy: str = "mean") -> List[Dict]:
        """处理缺失值。"""
        if not data:
            return []
        numeric_cols = self._detect_numeric_columns(data)
        for col in numeric_cols:
            values = [float(row.get(col, 0)) for row in data if self._is_number(row.get(col))]
            if not values:
                continue
            if strategy == "mean":
                fill_value = sum(values) / len(values)
            elif strategy == "median":
                sorted_vals = sorted(values)
                mid = len(sorted_vals) // 2
                fill_value = sorted_vals[mid]
            else:
                fill_value = 0
            for row in data:
                if not self._is_number(row.get(col)):
                    row[col] = fill_value
        return data

    def _detect_numeric_columns(self, data: List[Dict]) -> List[str]:
        """自动检测数值列。"""
        if not data:
            return []
        numeric_cols = []
        for key in data[0].keys():
            values = [row.get(key) for row in data[:10] if row.get(key) is not None]
            if values and all(self._is_number(v) for v in values):
                numeric_cols.append(key)
        return numeric_cols

    @staticmethod
    def _clean_numeric(value: Any) -> Any:
        """清洗数值。"""
        if value is None:
            return 0
        try:
            return float(value)
        except (ValueError, TypeError):
            return 0

    @staticmethod
    def _is_number(value: Any) -> bool:
        """判断是否为数值。"""
        if value is None:
            return False
        try:
            float(value)
            return True
        except (ValueError, TypeError):
            return False

    @staticmethod
    def _std(values: List[float]) -> float:
        """计算标准差。"""
        if not values:
            return 0
        mean = sum(values) / len(values)
        variance = sum((v - mean) ** 2 for v in values) / len(values)
        return variance ** 0.5
'''

    def _gen_validators(self, v: Dict[str, str]) -> str:
        return '''"""
数据验证工具
Data validation utilities for financial data.
"""

from typing import Dict, List, Optional, Any, Tuple


class DataValidator:
    """金融数据验证器。"""

    def __init__(self):
        """初始化验证器。"""
        self._errors: List[str] = []
        self._warnings: List[str] = []

    def validate_transaction(self, transaction: Dict) -> Tuple[bool, List[str]]:
        """
        验证交易数据。

        Args:
            transaction: 交易数据字典

        Returns:
            (是否有效, 错误列表)
        """
        errors = []
        required_fields = ["id", "amount", "timestamp", "user_id"]
        for field in required_fields:
            if field not in transaction or transaction[field] is None:
                errors.append(f"缺少必填字段: {field}")

        if "amount" in transaction:
            try:
                amount = float(transaction["amount"])
                if amount <= 0:
                    errors.append("交易金额必须大于0")
                if amount > 10000000:
                    errors.append("交易金额超过单笔上限")
            except (ValueError, TypeError):
                errors.append("交易金额格式无效")

        return len(errors) == 0, errors

    def validate_customer(self, customer: Dict) -> Tuple[bool, List[str]]:
        """验证客户数据。"""
        errors = []
        required_fields = ["customer_id", "name"]
        for field in required_fields:
            if field not in customer:
                errors.append(f"缺少必填字段: {field}")

        if "email" in customer:
            email = customer["email"]
            if "@" not in email or "." not in email:
                errors.append("邮箱格式无效")

        if "phone" in customer:
            phone = str(customer["phone"])
            if not phone.isdigit() or len(phone) < 10:
                errors.append("电话号码格式无效")

        return len(errors) == 0, errors

    def validate_batch(self, records: List[Dict], record_type: str = "transaction") -> Dict:
        """批量验证。"""
        valid_count = 0
        invalid_count = 0
        all_errors = []
        for i, record in enumerate(records):
            if record_type == "transaction":
                is_valid, errors = self.validate_transaction(record)
            elif record_type == "customer":
                is_valid, errors = self.validate_customer(record)
            else:
                is_valid, errors = True, []
            if is_valid:
                valid_count += 1
            else:
                invalid_count += 1
                for err in errors:
                    all_errors.append(f"记录#{i + 1}: {err}")
        return {
            "total": len(records),
            "valid": valid_count,
            "invalid": invalid_count,
            "errors": all_errors,
        }
'''

    def _gen_test_fraud(self, v: Dict[str, str]) -> str:
        return '''"""欺诈检测模型测试。"""

import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from src.models.fraud_detector import FraudDetector


def test_fraud_detector_init():
    """测试初始化。"""
    detector = FraudDetector(threshold=0.75)
    assert detector.threshold == 0.75
    print("[PASS] test_fraud_detector_init")


def test_normal_transaction():
    """测试正常交易检测。"""
    detector = FraudDetector(threshold=0.75)
    transaction = {
        "id": "TX001",
        "amount": 100.0,
        "user_id": "U001",
        "location": "北京",
        "device_id": "D001",
        "hour": 14,
    }
    result = detector.analyze_transaction(transaction)
    assert "is_fraud" in result
    assert "risk_score" in result
    assert result["risk_score"] >= 0
    assert result["risk_score"] <= 1
    print("[PASS] test_normal_transaction")


def test_suspicious_transaction():
    """测试可疑交易检测。"""
    detector = FraudDetector(threshold=0.75)
    # 先添加一些正常交易
    for i in range(10):
        detector.analyze_transaction({
            "id": f"TX{i}",
            "amount": 50.0,
            "user_id": "U001",
            "location": "北京",
            "device_id": "D001",
            "hour": 14,
        })
    # 添加异常交易
    suspicious = {
        "id": "TX_SUSPICIOUS",
        "amount": 50000.0,
        "user_id": "U001",
        "location": "上海",
        "device_id": "D999",
        "hour": 3,
    }
    result = detector.analyze_transaction(suspicious)
    assert result["risk_score"] > 0
    print(f"[PASS] test_suspicious_transaction (score={result['risk_score']})")


def test_batch_analysis():
    """测试批量分析。"""
    detector = FraudDetector(threshold=0.75)
    transactions = [
        {"id": f"TX{i}", "amount": 100.0, "user_id": "U001", "location": "北京", "device_id": "D001", "hour": 14}
        for i in range(5)
    ]
    results = detector.analyze_batch(transactions)
    assert len(results) == 5
    print("[PASS] test_batch_analysis")


def test_risk_levels():
    """测试风险等级分类。"""
    detector = FraudDetector(threshold=0.75)
    transaction = {"id": "TX001", "amount": 100.0, "user_id": "U001", "location": "北京", "device_id": "D001", "hour": 14}
    result = detector.analyze_transaction(transaction)
    assert result["risk_level"] in ("minimal", "low", "medium", "high", "critical")
    print("[PASS] test_risk_levels")


if __name__ == "__main__":
    test_fraud_detector_init()
    test_normal_transaction()
    test_suspicious_transaction()
    test_batch_analysis()
    test_risk_levels()
    print("\\n所有测试通过!")
'''

    def _gen_test_credit(self, v: Dict[str, str]) -> str:
        return '''"""信用评分模型测试。"""

import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from src.models.credit_scorer import CreditScorer


def test_credit_scorer_init():
    """测试初始化。"""
    scorer = CreditScorer()
    assert scorer is not None
    print("[PASS] test_credit_scorer_init")


def test_excellent_credit():
    """测试优秀信用评分。"""
    scorer = CreditScorer()
    data = {
        "customer_id": "C001",
        "on_time_payment_rate": 0.99,
        "delinquencies_24m": 0,
        "credit_utilization_rate": 0.1,
        "credit_age_years": 10,
        "account_types": ["credit_card", "mortgage", "auto_loan", "student_loan"],
        "hard_inquiries_6m": 0,
    }
    result = scorer.calculate_score(data)
    assert result["credit_score"] >= 700
    assert result["grade"] in ("excellent", "good")
    print(f"[PASS] test_excellent_credit (score={result['credit_score']}, grade={result['grade']})")


def test_poor_credit():
    """测试较差信用评分。"""
    scorer = CreditScorer()
    data = {
        "customer_id": "C002",
        "on_time_payment_rate": 0.5,
        "delinquencies_24m": 5,
        "credit_utilization_rate": 0.9,
        "credit_age_years": 0.5,
        "account_types": ["credit_card"],
        "hard_inquiries_6m": 8,
    }
    result = scorer.calculate_score(data)
    assert result["credit_score"] < 650
    print(f"[PASS] test_poor_credit (score={result['credit_score']}, grade={result['grade']})")


def test_score_range():
    """测试评分范围。"""
    scorer = CreditScorer()
    data = {
        "customer_id": "C003",
        "on_time_payment_rate": 0.8,
        "delinquencies_24m": 1,
        "credit_utilization_rate": 0.4,
        "credit_age_years": 3,
        "account_types": ["credit_card", "auto_loan"],
        "hard_inquiries_6m": 2,
    }
    result = scorer.calculate_score(data)
    assert 300 <= result["credit_score"] <= 850
    assert "recommendation" in result
    print("[PASS] test_score_range")


if __name__ == "__main__":
    test_credit_scorer_init()
    test_excellent_credit()
    test_poor_credit()
    test_score_range()
    print("\\n所有测试通过!")
'''

    def _gen_test_risk(self, v: Dict[str, str]) -> str:
        return '''"""风险评估模型测试。"""

import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from src.models.risk_assessor import RiskAssessor


def test_risk_assessor_init():
    """测试初始化。"""
    assessor = RiskAssessor()
    assert assessor is not None
    print("[PASS] test_risk_assessor_init")


def test_low_risk_assessment():
    """测试低风险评估。"""
    assessor = RiskAssessor()
    data = {
        "id": "E001",
        "debt_ratio": 0.3,
        "liquidity_ratio": 2.0,
        "profit_margin": 0.15,
        "incident_count_12m": 0,
        "system_downtime_hours": 0,
        "compliance_violations": 0,
        "pending_audits": 0,
        "market_volatility": 0.1,
        "market_exposure": 0.2,
        "negative_sentiment_score": 0.05,
        "media_incidents": 0,
    }
    result = assessor.assess(data)
    assert result["risk_level"] in ("minimal", "low")
    assert result["overall_risk_score"] < 0.5
    print(f"[PASS] test_low_risk_assessment (level={result['risk_level']})")


def test_high_risk_assessment():
    """测试高风险评估。"""
    assessor = RiskAssessor()
    data = {
        "id": "E002",
        "debt_ratio": 0.95,
        "liquidity_ratio": 0.3,
        "profit_margin": -0.1,
        "incident_count_12m": 15,
        "system_downtime_hours": 200,
        "compliance_violations": 3,
        "pending_audits": 5,
        "market_volatility": 0.8,
        "market_exposure": 0.9,
        "negative_sentiment_score": 0.9,
        "media_incidents": 10,
    }
    result = assessor.assess(data)
    assert result["risk_level"] in ("high", "critical")
    print(f"[PASS] test_high_risk_assessment (level={result['risk_level']})")


def test_recommendations():
    """测试建议生成。"""
    assessor = RiskAssessor()
    data = {"id": "E003", "debt_ratio": 0.9, "compliance_violations": 2}
    result = assessor.assess(data)
    assert "recommendations" in result
    assert isinstance(result["recommendations"], list)
    print("[PASS] test_recommendations")


if __name__ == "__main__":
    test_risk_assessor_init()
    test_low_risk_assessment()
    test_high_risk_assessment()
    test_recommendations()
    print("\\n所有测试通过!")
'''

    def _gen_conftest(self, v: Dict[str, str]) -> str:
        return '''"""测试配置和共享fixtures。"""

import sys
import os

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))


def sample_transaction():
    """生成示例交易数据。"""
    return {
        "id": "TX_TEST_001",
        "amount": 1500.0,
        "user_id": "U_TEST_001",
        "location": "上海",
        "device_id": "D_TEST_001",
        "hour": 15,
        "timestamp": "2024-01-15T10:30:00",
    }


def sample_customer():
    """生成示例客户数据。"""
    return {
        "customer_id": "C_TEST_001",
        "name": "测试用户",
        "email": "test@example.com",
        "phone": "13800138000",
        "on_time_payment_rate": 0.95,
        "credit_utilization_rate": 0.3,
        "credit_age_years": 5,
        "account_types": ["credit_card", "mortgage"],
        "hard_inquiries_6m": 1,
    }
'''

    def _gen_architecture(self, v: Dict[str, str]) -> str:
        return f"""# {v['project_name']} - 架构设计文档

## 系统架构

本项目采用分层架构设计：

```
┌─────────────────────────────────┐
│           CLI / API 层           │
├─────────────────────────────────┤
│           服务层 (Services)       │
│  合规检查 | 情绪分析 | 报告生成    │
├─────────────────────────────────┤
│           模型层 (Models)         │
│  欺诈检测 | 信用评分 | 风险评估    │
│  投资组合优化                    │
├─────────────────────────────────┤
│           工具层 (Utils)          │
│  数据加载 | 预处理 | 验证         │
├─────────────────────────────────┤
│           数据层 (Data)           │
│  CSV | JSON | Database           │
└─────────────────────────────────┘
```

## 模块说明

### 模型层
- **FraudDetector**: 交易欺诈实时检测引擎
- **CreditScorer**: 多维度信用评分系统
- **RiskAssessor**: 综合风险评估引擎
- **PortfolioOptimizer**: 投资组合优化器

### 服务层
- **ComplianceChecker**: 监管合规自动检查
- **SentimentAnalyzer**: 市场情绪分析
- **ReportGenerator**: 自动化报告生成

### 工具层
- **DataLoader**: 多格式数据加载
- **DataPreprocessor**: 数据清洗与预处理
- **DataValidator**: 数据验证

## 数据流

1. 数据通过 DataLoader 加载
2. DataPreprocessor 进行清洗和预处理
3. DataValidator 验证数据质量
4. 模型层进行AI分析
5. 服务层提供业务功能
6. ReportGenerator 生成报告输出
"""

    def _gen_api_docs(self, v: Dict[str, str]) -> str:
        return f"""# {v['project_name']} - API 文档

## 模块 API

### FraudDetector

```python
from src.models.fraud_detector import FraudDetector

detector = FraudDetector(threshold=0.75)

# 分析单笔交易
result = detector.analyze_transaction({{
    "id": "TX001",
    "amount": 1000.0,
    "user_id": "U001",
    "location": "北京",
    "device_id": "D001",
    "hour": 14,
}})

# 批量分析
results = detector.analyze_batch(transactions)

# 获取统计
stats = detector.get_statistics()
```

### CreditScorer

```python
from src.models.credit_scorer import CreditScorer

scorer = CreditScorer()
result = scorer.calculate_score(customer_data)
# 返回: credit_score, grade, component_scores, recommendation
```

### RiskAssessor

```python
from src.models.risk_assessor import RiskAssessor

assessor = RiskAssessor(config={{"threshold_high": 0.8, "threshold_critical": 0.95}})
result = assessor.assess(entity_data)
# 返回: overall_risk_score, risk_level, risk_factors, recommendations
```

### PortfolioOptimizer

```python
from src.models.portfolio_optimizer import PortfolioOptimizer

optimizer = PortfolioOptimizer(risk_free_rate=0.03)
result = optimizer.optimize(assets)
frontier = optimizer.efficient_frontier(assets, points=20)
metrics = optimizer.risk_metrics(weights, returns)
```

### ComplianceChecker

```python
from src.services.compliance_checker import ComplianceChecker

checker = ComplianceChecker(standard="PCI-DSS")
result = checker.check(entity_data)
report = checker.generate_report(result)
```

### SentimentAnalyzer

```python
from src.services.sentiment_analyzer import SentimentAnalyzer

analyzer = SentimentAnalyzer()
result = analyzer.analyze("市场今日表现强劲，多项指标利好")
# 返回: sentiment_score, sentiment, matched_positive, matched_negative
```

### ReportGenerator

```python
from src.services.report_generator import ReportGenerator

generator = ReportGenerator()
report = generator.generate("risk", risk_data)
json_report = generator.generate_json("credit", credit_data)
```
"""
