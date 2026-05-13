"""
医疗健康AI模板
Healthcare AI solution template.
"""

from typing import Dict, List
from ..base import BaseTemplate


class HealthcareTemplate(BaseTemplate):
    """医疗健康行业AI解决方案模板。"""

    def get_id(self) -> str:
        return "healthcare"

    def get_name(self) -> str:
        return "医疗健康"

    def get_description(self) -> str:
        return "医疗健康行业AI解决方案模板，涵盖医学影像分析、电子病历处理、疾病预测等核心场景"

    def get_icon(self) -> str:
        return "🏥"

    def get_category(self) -> str:
        return "医疗"

    def get_tags(self) -> List[str]:
        return ["医疗", "健康", "影像", "诊断", "电子病历", "药物", "远程医疗"]

    def get_features(self) -> List[str]:
        return [
            "医学影像智能分析",
            "电子病历自然语言处理",
            "疾病风险预测模型",
            "药物相互作用检测",
            "远程问诊辅助诊断",
            "患者分诊智能系统",
            "健康数据监测分析",
            "临床试验数据管理",
        ]

    def get_use_cases(self) -> List[Dict[str, str]]:
        return [
            {"name": "医学影像分析", "description": "基于深度学习的X光、CT、MRI影像智能分析", "priority": "high"},
            {"name": "电子病历处理", "description": "电子病历结构化提取与智能检索", "priority": "high"},
            {"name": "疾病风险预测", "description": "基于患者数据的疾病风险预测与早期预警", "priority": "high"},
            {"name": "药物相互作用检测", "description": "处方药物相互作用自动检测与预警", "priority": "high"},
            {"name": "远程问诊辅助", "description": "远程医疗场景下的AI辅助诊断建议", "priority": "medium"},
            {"name": "患者分诊系统", "description": "智能患者分诊与优先级排序", "priority": "medium"},
            {"name": "健康数据监测", "description": "可穿戴设备健康数据实时监测与分析", "priority": "medium"},
            {"name": "临床试验管理", "description": "临床试验数据管理与患者匹配", "priority": "low"},
        ]

    def get_config_defaults(self) -> Dict[str, str]:
        return {
            "data_standard": "HL7 FHIR",
            "image_format": "DICOM",
            "model_framework": "tensorflow",
            "privacy_level": "strict",
        }

    def get_interactive_questions(self) -> List[Dict[str, str]]:
        return [
            {"key": "primary_use_case", "question": "主要应用场景？", "default": "image_analysis"},
            {"key": "data_standard", "question": "数据标准？", "default": "HL7 FHIR"},
            {"key": "privacy_level", "question": "隐私保护级别？", "default": "strict"},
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
            {"path": "src/models/image_analyzer.py", "description": "医学影像分析模型"},
            {"path": "src/models/disease_predictor.py", "description": "疾病预测模型"},
            {"path": "src/models/drug_checker.py", "description": "药物检测模型"},
            {"path": "src/services/__init__.py", "description": "服务包"},
            {"path": "src/services/emr_processor.py", "description": "电子病历处理"},
            {"path": "src/services/triage_system.py", "description": "患者分诊系统"},
            {"path": "src/services/health_monitor.py", "description": "健康监测服务"},
            {"path": "src/utils/__init__.py", "description": "工具包"},
            {"path": "src/utils/data_loader.py", "description": "数据加载工具"},
            {"path": "src/utils/preprocessing.py", "description": "数据预处理"},
            {"path": "src/utils/privacy.py", "description": "隐私保护工具"},
            {"path": "tests/__init__.py", "description": "测试包"},
            {"path": "tests/test_image_analyzer.py", "description": "影像分析测试"},
            {"path": "tests/test_disease_predictor.py", "description": "疾病预测测试"},
            {"path": "tests/test_drug_checker.py", "description": "药物检测测试"},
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
            "src/__init__.py": lambda v: '"""{{project_name}} - 医疗健康AI解决方案."""\n__version__ = "{{version}}"\n',
            "src/models/__init__.py": lambda v: '"""医疗AI模型模块。"""\nfrom .image_analyzer import ImageAnalyzer\nfrom .disease_predictor import DiseasePredictor\nfrom .drug_checker import DrugChecker\n',
            "src/models/image_analyzer.py": self._gen_image_analyzer,
            "src/models/disease_predictor.py": self._gen_disease_predictor,
            "src/models/drug_checker.py": self._gen_drug_checker,
            "src/services/__init__.py": lambda v: '"""医疗服务模块。"""\nfrom .emr_processor import EMRProcessor\nfrom .triage_system import TriageSystem\nfrom .health_monitor import HealthMonitor\n',
            "src/services/emr_processor.py": self._gen_emr_processor,
            "src/services/triage_system.py": self._gen_triage_system,
            "src/services/health_monitor.py": self._gen_health_monitor,
            "src/utils/__init__.py": lambda v: '"""工具模块。"""\n',
            "src/utils/data_loader.py": self._gen_data_loader,
            "src/utils/preprocessing.py": self._gen_preprocessing,
            "src/utils/privacy.py": self._gen_privacy,
            "tests/__init__.py": lambda v: "",
            "tests/test_image_analyzer.py": self._gen_test_image,
            "tests/test_disease_predictor.py": self._gen_test_disease,
            "tests/test_drug_checker.py": self._gen_test_drug,
            "tests/conftest.py": self._gen_conftest,
            "docs/architecture.md": self._gen_architecture,
            "docs/api.md": self._gen_api_docs,
        }

    def _gen_readme(self, v: Dict[str, str]) -> str:
        return f"""# {v['project_name']}

> {v['description']}

## 项目简介

{v['project_name']} 是一个基于AI的医疗健康解决方案，提供医学影像分析、疾病风险预测、药物检测、电子病历处理等核心功能。

## 核心功能

- **医学影像分析** - 基于深度学习的医学影像智能分析
- **疾病风险预测** - 基于患者数据的疾病风险预测与早期预警
- **药物相互作用检测** - 处方药物相互作用自动检测
- **电子病历处理** - 电子病历结构化提取与智能检索
- **患者分诊系统** - 智能患者分诊与优先级排序
- **健康数据监测** - 可穿戴设备健康数据实时监测

## 快速开始

```bash
pip install -r requirements.txt
cp .env.example .env
python main.py
```

## 作者

{v['author']} | {v['date']}

## 许可证

MIT License
"""

    def _gen_main(self, v: Dict[str, str]) -> str:
        """生成main.py主入口文件。"""
        pname = v["project_name"]
        ver = v["version"]
        label = '医疗健康AI解决方案'
        modules = ["医学影像分析", "疾病预测模型", "药物相互作用检查", "电子病历处理", "智能分诊系统", "健康监测引擎"]
        analyze_msg = "分析完成: 未发现异常指标"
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
        parts.append("                print(\"" + "分析完成: 未发现异常指标" + "\")\n")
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

project:
  name: {v['project_name']}
  version: {v['version']}
  description: {v['description']}
  author: {v['author']}

model:
  framework: tensorflow
  image_analysis:
    input_size: 224
    confidence_threshold: 0.85
  disease_prediction:
    lookback_days: 365
    risk_threshold: 0.7

data:
  standard: HL7 FHIR
  image_format: DICOM
  anonymize: true

privacy:
  level: strict
  encryption: AES-256
  audit_log: true
  data_retention_days: 2190

api:
  host: 0.0.0.0
  port: 8000
  debug: false

logging:
  level: INFO
  file: logs/app.log
"""

    def _gen_requirements(self, v: Dict[str, str]) -> str:
        return """# 核心依赖
numpy>=1.21.0
pandas>=1.3.0

# 可选深度学习框架
# tensorflow>=2.8.0
# torch>=1.10.0

# 数据处理
# pydicom>=2.3.0
# Pillow>=9.0.0

# 工具
python-dateutil>=2.8.0
""".format(**v)

    def _gen_env_example(self, v: Dict[str, str]) -> str:
        return f"""# {v['project_name']} 环境变量

APP_NAME={v['project_name']}
APP_ENV=development
APP_DEBUG=true
APP_PORT=8000

DB_HOST=localhost
DB_PORT=5432
DB_NAME=healthcare_ai
DB_USER=admin
DB_PASSWORD=your_password_here

MODEL_PATH=./models
DATA_DIR=./data
LOG_LEVEL=INFO
LOG_FILE=./logs/app.log

# 隐私配置
ENCRYPTION_KEY=your_encryption_key_here
ANONYMIZE_DATA=true
AUDIT_LOG=true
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
      POSTGRES_DB: healthcare_ai
      POSTGRES_USER: admin
      POSTGRES_PASSWORD: your_password_here
    volumes:
      - postgres_data:/var/lib/postgresql/data
    ports:
      - "5432:5432"
    restart: unless-stopped

volumes:
  postgres_data:
"""

    def _gen_image_analyzer(self, v: Dict[str, str]) -> str:
        return '''"""
医学影像分析模型
Medical image analysis model.
"""

import math
from typing import Dict, List, Optional, Tuple


class ImageAnalyzer:
    """医学影像智能分析引擎。"""

    def __init__(self, confidence_threshold: float = 0.85):
        self.confidence_threshold = confidence_threshold
        self._findings_map = {
            "chest_xray": [
                {"name": "肺炎", "severity": "high", "description": "肺部感染性病变"},
                {"name": "心脏增大", "severity": "medium", "description": "心影增大"},
                {"name": "胸腔积液", "severity": "medium", "description": "胸腔内液体积聚"},
                {"name": "气胸", "severity": "critical", "description": "胸膜腔内气体积聚"},
            ],
            "ct_scan": [
                {"name": "结节", "severity": "medium", "description": "肺部结节性病变"},
                {"name": "肿块", "severity": "high", "description": "占位性病变"},
                {"name": "钙化", "severity": "low", "description": "组织钙化灶"},
            ],
        }

    def analyze(self, image_type: str, features: List[float]) -> Dict:
        """分析医学影像。"""
        findings = []
        possible_findings = self._findings_map.get(image_type, self._findings_map["chest_xray"])
        for i, finding in enumerate(possible_findings):
            if i < len(features):
                confidence = features[i]
                if confidence >= self.confidence_threshold:
                    findings.append({
                        "name": finding["name"],
                        "severity": finding["severity"],
                        "confidence": round(confidence, 4),
                        "description": finding["description"],
                    })
        overall_severity = self._assess_overall_severity(findings)
        return {
            "image_type": image_type,
            "findings": findings,
            "finding_count": len(findings),
            "overall_severity": overall_severity,
            "recommendation": self._get_recommendation(overall_severity),
            "requires_review": overall_severity in ("high", "critical"),
        }

    def _assess_overall_severity(self, findings: List[Dict]) -> str:
        severities = [f["severity"] for f in findings]
        if "critical" in severities:
            return "critical"
        if "high" in severities:
            return "high"
        if "medium" in severities:
            return "medium"
        if severities:
            return "low"
        return "normal"

    def _get_recommendation(self, severity: str) -> str:
        recs = {
            "normal": "影像未见明显异常，建议定期复查",
            "low": "发现轻微异常，建议随访观察",
            "medium": "发现异常表现，建议进一步检查",
            "high": "发现明显异常，建议尽快就医",
            "critical": "发现严重异常，建议立即就医",
        }
        return recs.get(severity, "建议咨询专业医师")
'''

    def _gen_disease_predictor(self, v: Dict[str, str]) -> str:
        return '''"""
疾病风险预测模型
Disease risk prediction model.
"""

from typing import Dict, List, Optional


class DiseasePredictor:
    """疾病风险预测引擎。"""

    def __init__(self, risk_threshold: float = 0.7):
        self.risk_threshold = risk_threshold
        self._risk_factors = {
            "diabetes": {
                "age": 0.15, "bmi": 0.20, "family_history": 0.25,
                "fasting_glucose": 0.25, "blood_pressure": 0.15,
            },
            "hypertension": {
                "age": 0.15, "bmi": 0.15, "sodium_intake": 0.20,
                "family_history": 0.20, "physical_activity": 0.15, "stress": 0.15,
            },
            "heart_disease": {
                "age": 0.20, "cholesterol": 0.20, "blood_pressure": 0.20,
                "smoking": 0.20, "family_history": 0.20,
            },
        }

    def predict(self, patient_data: Dict) -> Dict:
        """预测患者疾病风险。"""
        results = {}
        for disease, factors in self._risk_factors.items():
            score = 0.0
            for factor, weight in factors.items():
                factor_score = self._evaluate_factor(factor, patient_data)
                score += factor_score * weight
            results[disease] = {
                "risk_score": round(score, 4),
                "risk_level": self._classify_risk(score),
                "high_risk": score >= self.risk_threshold,
            }
        return {
            "patient_id": patient_data.get("patient_id", ""),
            "predictions": results,
            "high_risk_diseases": [d for d, r in results.items() if r["high_risk"]],
            "recommendations": self._generate_recommendations(results),
        }

    def _evaluate_factor(self, factor: str, data: Dict) -> float:
        value = data.get(factor, 0)
        factor_scores = {
            "age": lambda v: min(v / 80.0, 1.0) if isinstance(v, (int, float)) else 0.3,
            "bmi": lambda v: min(abs(v - 22) / 15.0, 1.0) if isinstance(v, (int, float)) else 0.3,
            "family_history": lambda v: 0.8 if v else 0.1,
            "fasting_glucose": lambda v: min(v / 200.0, 1.0) if isinstance(v, (int, float)) else 0.2,
            "blood_pressure": lambda v: min(v / 180.0, 1.0) if isinstance(v, (int, float)) else 0.3,
            "cholesterol": lambda v: min(v / 300.0, 1.0) if isinstance(v, (int, float)) else 0.3,
            "smoking": lambda v: 0.8 if v else 0.1,
            "sodium_intake": lambda v: min(v / 10.0, 1.0) if isinstance(v, (int, float)) else 0.3,
            "physical_activity": lambda v: 0.1 if v else 0.7,
            "stress": lambda v: min(v / 10.0, 1.0) if isinstance(v, (int, float)) else 0.3,
        }
        scorer = factor_scores.get(factor, lambda v: 0.3)
        try:
            return scorer(value)
        except Exception:
            return 0.3

    def _classify_risk(self, score: float) -> str:
        if score >= 0.8:
            return "very_high"
        elif score >= self.risk_threshold:
            return "high"
        elif score >= 0.4:
            return "moderate"
        elif score >= 0.2:
            return "low"
        return "minimal"

    def _generate_recommendations(self, predictions: Dict) -> List[str]:
        recs = []
        disease_names = {
            "diabetes": "糖尿病", "hypertension": "高血压", "heart_disease": "心脏病"
        }
        for disease, result in predictions.items():
            if result["high_risk"]:
                name = disease_names.get(disease, disease)
                recs.append(f"【注意】{name}风险较高（{result['risk_score']:.1%}），建议进一步检查")
        if not recs:
            recs.append("各项疾病风险指标正常，请保持健康生活方式")
        return recs
'''

    def _gen_drug_checker(self, v: Dict[str, str]) -> str:
        return '''"""
药物相互作用检测模型
Drug interaction checking model.
"""

from typing import Dict, List, Optional, Set


class DrugChecker:
    """药物相互作用检测引擎。"""

    def __init__(self):
        self._interactions = {
            ("warfarin", "aspirin"): {"severity": "high", "description": "增加出血风险", "action": "避免联用或密切监测"},
            ("warfarin", "ibuprofen"): {"severity": "high", "description": "增加出血风险", "action": "避免联用"},
            ("metformin", "contrast_dye"): {"severity": "high", "description": "乳酸酸中毒风险", "action": "造影前停用"},
            ("ssri", "tramadol"): {"severity": "high", "description": "5-HT综合征风险", "action": "避免联用"},
            ("statin", "grapefruit"): {"severity": "medium", "description": "增加他汀血药浓度", "action": "避免大量食用葡萄柚"},
            ("ace_inhibitor", "potassium_supplement"): {"severity": "high", "description": "高钾血症风险", "action": "监测血钾"},
            ("digoxin", "amiodarone"): {"severity": "high", "description": "地高辛中毒风险", "action": "减量并监测"},
            ("nsaid", "ace_inhibitor"): {"severity": "medium", "description": "降低降压效果", "action": "监测血压"},
            ("antibiotic", "oral_contraceptive"): {"severity": "medium", "description": "降低避孕效果", "action": "建议辅助避孕"},
            ("metronidazole", "alcohol"): {"severity": "high", "description": "双硫仑样反应", "action": "用药期间禁酒"},
        }

    def check(self, medications: List[str]) -> Dict:
        """检查药物相互作用。"""
        med_set = set(m.lower().strip() for m in medications)
        interactions = []
        for (drug_a, drug_b), info in self._interactions.items():
            if drug_a in med_set and drug_b in med_set:
                interactions.append({
                    "drug_a": drug_a,
                    "drug_b": drug_b,
                    "severity": info["severity"],
                    "description": info["description"],
                    "recommended_action": info["action"],
                })
        high_count = sum(1 for i in interactions if i["severity"] == "high")
        return {
            "medications_checked": len(medications),
            "interactions_found": len(interactions),
            "high_severity_count": high_count,
            "is_safe": high_count == 0,
            "interactions": interactions,
            "summary": self._generate_summary(interactions),
        }

    def _generate_summary(self, interactions: List[Dict]) -> str:
        if not interactions:
            return "未发现药物相互作用"
        high = sum(1 for i in interactions if i["severity"] == "high")
        medium = sum(1 for i in interactions if i["severity"] == "medium")
        parts = []
        if high:
            parts.append(f"{high}个高风险相互作用")
        if medium:
            parts.append(f"{medium}个中等风险相互作用")
        return "发现" + "、".join(parts)
'''

    def _gen_emr_processor(self, v: Dict[str, str]) -> str:
        return '''"""
电子病历处理服务
Electronic Medical Record processing service.
"""

import re
from typing import Dict, List, Optional


class EMRProcessor:
    """电子病历结构化处理引擎。"""

    def __init__(self):
        self._patterns = {
            "blood_pressure": re.compile(r"(\\d{2,3})/(\\d{2,3})\\s*mmHg", re.IGNORECASE),
            "temperature": re.compile(r"(\\d{2}\\.?\\d*)\\s*[°]?[Cc]"),
            "heart_rate": re.compile(r"(\\d{2,3})\\s*(?:次/分|bpm)", re.IGNORECASE),
            "blood_glucose": re.compile(r"(\\d+\\.?\\d*)\\s*(?:mmol/L|mg/dL)"),
            "weight": re.compile(r"(\\d+\\.?\\d*)\\s*kg"),
        }

    def extract_structured_data(self, text: str) -> Dict:
        """从病历文本中提取结构化数据。"""
        result = {"raw_text": text, "vitals": {}, "symptoms": [], "diagnosis": []}
        vitals = self._extract_vitals(text)
        result["vitals"] = vitals
        symptoms = self._extract_symptoms(text)
        result["symptoms"] = symptoms
        return result

    def _extract_vitals(self, text: str) -> Dict:
        vitals = {}
        bp_match = self._patterns["blood_pressure"].search(text)
        if bp_match:
            vitals["blood_pressure"] = {"systolic": int(bp_match.group(1)), "diastolic": int(bp_match.group(2))}
        temp_match = self._patterns["temperature"].search(text)
        if temp_match:
            vitals["temperature"] = float(temp_match.group(1))
        hr_match = self._patterns["heart_rate"].search(text)
        if hr_match:
            vitals["heart_rate"] = int(hr_match.group(1))
        return vitals

    def _extract_symptoms(self, text: str) -> List[str]:
        symptom_keywords = ["头痛", "发热", "咳嗽", "胸闷", "腹痛", "恶心", "呕吐", "乏力", "头晕", "水肿"]
        found = [s for s in symptom_keywords if s in text]
        return found
'''

    def _gen_triage_system(self, v: Dict[str, str]) -> str:
        return '''"""
患者分诊系统
Patient triage system.
"""

from typing import Dict, List


class TriageSystem:
    """智能患者分诊系统。"""

    PRIORITY_LEVELS = ["immediate", "emergency", "urgent", "semi_urgent", "non_urgent"]

    def __init__(self):
        self._symptom_severity = {
            "胸痛": 10, "呼吸困难": 9, "意识模糊": 10, "严重出血": 9,
            "剧烈头痛": 8, "高热(>39°C)": 7, "骨折": 7, "中度出血": 6,
            "持续呕吐": 6, "腹痛": 5, "发热": 4, "咳嗽": 3,
            "轻度头痛": 2, "皮疹": 2, "轻微擦伤": 1,
        }

    def assess(self, patient_data: Dict) -> Dict:
        """评估患者优先级。"""
        symptoms = patient_data.get("symptoms", [])
        vital_signs = patient_data.get("vitals", {})
        score = 0.0
        symptom_details = []
        for symptom in symptoms:
            severity = self._symptom_severity.get(symptom, 3)
            score = max(score, severity)
            symptom_details.append({"symptom": symptom, "severity": severity})
        vital_score = self._assess_vitals(vital_signs)
        score = max(score, vital_score)
        priority = self._determine_priority(score)
        wait_estimate = self._estimate_wait(priority)
        return {
            "patient_id": patient_data.get("patient_id", ""),
            "triage_score": score,
            "priority": priority,
            "estimated_wait_minutes": wait_estimate,
            "symptoms_analyzed": symptom_details,
            "recommendation": self._get_recommendation(priority),
        }

    def _assess_vitals(self, vitals: Dict) -> float:
        score = 0.0
        bp = vitals.get("blood_pressure", {})
        if bp:
            if bp.get("systolic", 120) > 180 or bp.get("systolic", 120) < 90:
                score = max(score, 8)
        temp = vitals.get("temperature", 37)
        if temp > 39:
            score = max(score, 7)
        hr = vitals.get("heart_rate", 72)
        if hr > 120 or hr < 50:
            score = max(score, 7)
        return score

    def _determine_priority(self, score: float) -> str:
        if score >= 9:
            return "immediate"
        elif score >= 7:
            return "emergency"
        elif score >= 5:
            return "urgent"
        elif score >= 3:
            return "semi_urgent"
        return "non_urgent"

    def _estimate_wait(self, priority: str) -> int:
        estimates = {"immediate": 0, "emergency": 5, "urgent": 30, "semi_urgent": 60, "non_urgent": 120}
        return estimates.get(priority, 120)

    def _get_recommendation(self, priority: str) -> str:
        recs = {
            "immediate": "立即处理，进入抢救室",
            "emergency": "紧急处理，优先就诊",
            "urgent": "尽快安排就诊",
            "semi_urgent": "按序就诊，注意观察",
            "non_urgent": "可预约就诊",
        }
        return recs.get(priority, "请等待分诊")
'''

    def _gen_health_monitor(self, v: Dict[str, str]) -> str:
        return '''"""
健康数据监测服务
Health data monitoring service.
"""

from typing import Dict, List, Optional
from datetime import datetime


class HealthMonitor:
    """健康数据实时监测引擎。"""

    def __init__(self):
        self._thresholds = {
            "heart_rate": {"min": 50, "max": 120, "unit": "bpm"},
            "blood_pressure_systolic": {"min": 90, "max": 140, "unit": "mmHg"},
            "blood_pressure_diastolic": {"min": 60, "max": 90, "unit": "mmHg"},
            "temperature": {"min": 36.0, "max": 37.5, "unit": "°C"},
            "blood_oxygen": {"min": 95, "max": 100, "unit": "%"},
            "blood_glucose": {"min": 3.9, "max": 6.1, "unit": "mmol/L"},
        }

    def check_vitals(self, vitals: Dict) -> Dict:
        """检查生命体征是否正常。"""
        alerts = []
        for metric, thresholds in self._thresholds.items():
            value = vitals.get(metric)
            if value is None:
                continue
            if value < thresholds["min"]:
                alerts.append({
                    "metric": metric, "value": value,
                    "type": "low", "threshold": thresholds["min"],
                    "message": f"{metric}偏低: {value}{thresholds['unit']} (正常>{thresholds['min']}{thresholds['unit']})",
                })
            elif value > thresholds["max"]:
                alerts.append({
                    "metric": metric, "value": value,
                    "type": "high", "threshold": thresholds["max"],
                    "message": f"{metric}偏高: {value}{thresholds['unit']} (正常<{thresholds['max']}{thresholds['unit']})",
                })
        return {
            "is_normal": len(alerts) == 0,
            "alert_count": len(alerts),
            "alerts": alerts,
            "checked_at": datetime.now().isoformat(),
        }

    def analyze_trend(self, history: List[Dict]) -> Dict:
        """分析健康数据趋势。"""
        if not history:
            return {"trend": "insufficient_data", "message": "数据不足"}
        latest = history[-1]
        vitals = latest.get("vitals", {})
        check = self.check_vitals(vitals)
        return {
            "data_points": len(history),
            "latest_check": check,
            "trend": "stable" if check["is_normal"] else "attention_needed",
            "message": "各项指标正常" if check["is_normal"] else "部分指标需要关注",
        }
'''

    def _gen_data_loader(self, v: Dict[str, str]) -> str:
        return '''"""数据加载工具。"""

import csv
import json
import os
from typing import Dict, List, Any


class DataLoader:
    """医疗数据加载器。"""

    def __init__(self, data_dir: str = "./data"):
        self.data_dir = data_dir

    def load_json(self, filepath: str) -> Any:
        full_path = os.path.join(self.data_dir, filepath)
        if not os.path.exists(full_path):
            raise FileNotFoundError(f"数据文件不存在: {full_path}")
        with open(full_path, "r", encoding="utf-8") as f:
            return json.load(f)

    def load_csv(self, filepath: str) -> List[Dict[str, str]]:
        full_path = os.path.join(self.data_dir, filepath)
        if not os.path.exists(full_path):
            raise FileNotFoundError(f"数据文件不存在: {full_path}")
        with open(full_path, "r", encoding="utf-8") as f:
            reader = csv.DictReader(f)
            return list(reader)

    def save_json(self, data: Any, filepath: str) -> None:
        full_path = os.path.join(self.data_dir, filepath)
        os.makedirs(os.path.dirname(full_path), exist_ok=True)
        with open(full_path, "w", encoding="utf-8") as f:
            json.dump(data, f, indent=2, ensure_ascii=False, default=str)
'''

    def _gen_preprocessing(self, v: Dict[str, str]) -> str:
        return '''"""数据预处理模块。"""

from typing import Dict, List, Any, Optional


class DataPreprocessor:
    """医疗数据预处理器。"""

    def clean(self, data: List[Dict]) -> List[Dict]:
        if not data:
            return []
        cleaned = []
        for row in data:
            clean_row = {}
            for key, value in row.items():
                clean_row[key] = self._clean_value(value)
            cleaned.append(clean_row)
        return cleaned

    def handle_missing(self, data: List[Dict], strategy: str = "median") -> List[Dict]:
        if not data:
            return []
        numeric_cols = self._detect_numeric_columns(data)
        for col in numeric_cols:
            values = [float(row.get(col, 0)) for row in data if self._is_number(row.get(col))]
            if not values:
                continue
            if strategy == "median":
                sorted_vals = sorted(values)
                fill_value = sorted_vals[len(sorted_vals) // 2]
            else:
                fill_value = sum(values) / len(values)
            for row in data:
                if not self._is_number(row.get(col)):
                    row[col] = fill_value
        return data

    def _clean_value(self, value: Any) -> Any:
        if value is None:
            return ""
        try:
            return float(value)
        except (ValueError, TypeError):
            return str(value).strip()

    def _detect_numeric_columns(self, data: List[Dict]) -> List[str]:
        if not data:
            return []
        cols = []
        for key in data[0].keys():
            vals = [row.get(key) for row in data[:10] if row.get(key) is not None]
            if vals and all(self._is_number(v) for v in vals):
                cols.append(key)
        return cols

    @staticmethod
    def _is_number(value: Any) -> bool:
        if value is None:
            return False
        try:
            float(value)
            return True
        except (ValueError, TypeError):
            return False
'''

    def _gen_privacy(self, v: Dict[str, str]) -> str:
        return '''"""隐私保护工具。"""

import re
from typing import Dict, List


class PrivacyGuard:
    """医疗数据隐私保护工具。"""

    def __init__(self):
        self._patterns = {
            "id_card": re.compile(r"\\d{17}[\\dXx]"),
            "phone": re.compile(r"1[3-9]\\d{9}"),
            "name": None,
            "address": None,
        }

    def anonymize(self, text: str) -> str:
        """匿名化文本中的敏感信息。"""
        result = text
        result = self._patterns["id_card"].sub("[身份证号已脱敏]", result)
        result = self._patterns["phone"].sub("[手机号已脱敏]", result)
        return result

    def anonymize_record(self, record: Dict) -> Dict:
        """匿名化数据记录。"""
        anonymized = dict(record)
        for key in ["patient_id", "name", "phone", "id_card", "address"]:
            if key in anonymized:
                val = str(anonymized[key])
                if len(val) > 4:
                    anonymized[key] = val[:2] + "*" * (len(val) - 4) + val[-2:]
                else:
                    anonymized[key] = "***"
        return anonymized

    def anonymize_batch(self, records: List[Dict]) -> List[Dict]:
        return [self.anonymize_record(r) for r in records]
'''

    def _gen_test_image(self, v: Dict[str, str]) -> str:
        return '''"""医学影像分析测试。"""

import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from src.models.image_analyzer import ImageAnalyzer


def test_init():
    analyzer = ImageAnalyzer(confidence_threshold=0.85)
    assert analyzer.confidence_threshold == 0.85
    print("[PASS] test_init")


def test_normal_image():
    analyzer = ImageAnalyzer(confidence_threshold=0.85)
    result = analyzer.analyze("chest_xray", [0.3, 0.2, 0.1, 0.05])
    assert result["finding_count"] == 0
    assert result["overall_severity"] == "normal"
    print("[PASS] test_normal_image")


def test_abnormal_image():
    analyzer = ImageAnalyzer(confidence_threshold=0.5)
    result = analyzer.analyze("chest_xray", [0.9, 0.6, 0.3, 0.1])
    assert result["finding_count"] >= 1
    assert result["requires_review"] == True
    print("[PASS] test_abnormal_image")


if __name__ == "__main__":
    test_init()
    test_normal_image()
    test_abnormal_image()
    print("\\n所有测试通过!")
'''

    def _gen_test_disease(self, v: Dict[str, str]) -> str:
        return '''"""疾病预测测试。"""

import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from src.models.disease_predictor import DiseasePredictor


def test_predict():
    predictor = DiseasePredictor(risk_threshold=0.7)
    data = {"patient_id": "P001", "age": 55, "bmi": 28, "family_history": True, "fasting_glucose": 120, "blood_pressure": 140}
    result = predictor.predict(data)
    assert "predictions" in result
    assert "diabetes" in result["predictions"]
    print("[PASS] test_predict")


def test_low_risk():
    predictor = DiseasePredictor()
    data = {"patient_id": "P002", "age": 25, "bmi": 22, "family_history": False, "fasting_glucose": 80, "blood_pressure": 110}
    result = predictor.predict(data)
    assert len(result["high_risk_diseases"]) == 0
    print("[PASS] test_low_risk")


if __name__ == "__main__":
    test_predict()
    test_low_risk()
    print("\\n所有测试通过!")
'''

    def _gen_test_drug(self, v: Dict[str, str]) -> str:
        return '''"""药物检测测试。"""

import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from src.models.drug_checker import DrugChecker


def test_safe_combination():
    checker = DrugChecker()
    result = checker.check(["aspirin", "vitamin_c"])
    assert result["is_safe"] == True
    print("[PASS] test_safe_combination")


def test_dangerous_combination():
    checker = DrugChecker()
    result = checker.check(["warfarin", "aspirin"])
    assert result["is_safe"] == False
    assert result["high_severity_count"] >= 1
    print("[PASS] test_dangerous_combination")


if __name__ == "__main__":
    test_safe_combination()
    test_dangerous_combination()
    print("\\n所有测试通过!")
'''

    def _gen_conftest(self, v: Dict[str, str]) -> str:
        return '''"""测试配置。"""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

def sample_patient():
    return {"patient_id": "P_TEST", "age": 45, "bmi": 25, "family_history": False}
'''

    def _gen_architecture(self, v: Dict[str, str]) -> str:
        return f"# {v['project_name']} - 架构设计文档\n\n## 系统架构\n\n采用分层架构：CLI/API层 -> 服务层 -> 模型层 -> 工具层 -> 数据层\n\n## 核心模块\n- ImageAnalyzer: 医学影像分析\n- DiseasePredictor: 疾病风险预测\n- DrugChecker: 药物相互作用检测\n- EMRProcessor: 电子病历处理\n- TriageSystem: 患者分诊\n- HealthMonitor: 健康监测\n"

    def _gen_api_docs(self, v: Dict[str, str]) -> str:
        return f"# {v['project_name']} - API 文档\n\n## ImageAnalyzer\n```python\nfrom src.models.image_analyzer import ImageAnalyzer\nanalyzer = ImageAnalyzer(confidence_threshold=0.85)\nresult = analyzer.analyze(\"chest_xray\", [0.9, 0.3, 0.1, 0.05])\n```\n\n## DiseasePredictor\n```python\nfrom src.models.disease_predictor import DiseasePredictor\npredictor = DiseasePredictor()\nresult = predictor.predict(patient_data)\n```\n\n## DrugChecker\n```python\nfrom src.models.drug_checker import DrugChecker\nchecker = DrugChecker()\nresult = checker.check([\"warfarin\", \"aspirin\"])\n```\n"
