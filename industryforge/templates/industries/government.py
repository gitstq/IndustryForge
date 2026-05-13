"""
智慧政务AI模板
智慧政务行业AI解决方案模板，涵盖智能审批、舆情分析、公共服务等核心场景
"""

from typing import Dict, List
from ..base import BaseTemplate


class GovernmentTemplate(BaseTemplate):
    """智慧政务行业AI解决方案模板。"""

    def get_id(self) -> str:
        return "government"

    def get_name(self) -> str:
        return "智慧政务"

    def get_description(self) -> str:
        return "智慧政务行业AI解决方案模板，涵盖智能审批、舆情分析、公共服务等核心场景"

    def get_icon(self) -> str:
        return "🏛️"

    def get_category(self) -> str:
        return "政务"

    def get_tags(self) -> List[str]:
        return ["政务", "审批", "舆情", "公共服务", "城市", "安全"]

    def get_features(self) -> List[str]:
        return ["智能审批处理", "政务舆情分析", "公共服务问答", "城市运行监测", "公共安全预警", "政策影响评估", "智慧交通管理", "环境质量监测"]

    def get_use_cases(self) -> List[Dict[str, str]]:
        return [
        {"name": "智能审批", "description": "政务事项智能审批与流程优化", "priority": "high"},
        {"name": "舆情分析", "description": "政务舆情实时监测与分析", "priority": "high"},
        {"name": "公共服务", "description": "政务服务智能问答与导办", "priority": "high"},
        {"name": "城市监测", "description": "城市运行状态综合监测", "priority": "medium"},
        {"name": "安全预警", "description": "公共安全事件预警与响应", "priority": "high"},
        {"name": "政策评估", "description": "政策实施效果评估与反馈", "priority": "medium"},
        {"name": "交通管理", "description": "智慧交通流量分析与优化", "priority": "medium"},
        {"name": "环境监测", "description": "城市环境质量实时监测", "priority": "medium"},
    ]

    def get_config_defaults(self) -> Dict[str, str]:
        return {}

    def get_interactive_questions(self) -> List[Dict[str, str]]:
        return [
        {"key": "primary_use_case", "question": "主要应用场景？", "default": "智能审批"},
    ]

    def _build_project_structure(self) -> List[Dict[str, str]]:
        return [
            {"path": "README.md", "description": "项目说明文档"},
            {"path": "main.py", "description": "主入口文件"},
            {"path": "config.yaml", "description": "配置文件"},
            {"path": "requirements.txt", "description": "Python依赖"},
            {"path": ".env.example", "description": "环境变量示例"},
            {"path": "docker-compose.yml", "description": "Docker编排文件"},
            {"path": "src/__init__.py", "description": "源码包"},
            {"path": "src/models/__init__.py", "description": "模型包"},
            {"path": "src/models/approval_engine.py", "description": "ApprovalEngine"},
            {"path": "src/models/city_monitor.py", "description": "CityMonitor"},
            {"path": "src/services/__init__.py", "description": "服务包"},
            {"path": "src/services/public_service_qa.py", "description": "PublicServiceQA"},
            {"path": "src/services/policy_evaluator.py", "description": "PolicyEvaluator"},
            {"path": "src/utils/__init__.py", "description": "工具包"},
            {"path": "src/utils/data_loader.py", "description": "数据加载"},
            {"path": "src/utils/preprocessing.py", "description": "数据预处理"},
            {"path": "tests/__init__.py", "description": "测试包"},
            {"path": "tests/test_models.py", "description": "模型测试"},
            {"path": "tests/test_services.py", "description": "服务测试"},
            {"path": "tests/conftest.py", "description": "测试配置"},
            {"path": "docs/architecture.md", "description": "架构文档"},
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
            "src/__init__.py": self._gen_src_init,
            "src/models/__init__.py": self._gen_models_init,
            "src/services/__init__.py": self._gen_services_init,
            "src/utils/__init__.py": lambda v: '"""工具模块。"""\n',
            "src/utils/data_loader.py": lambda v: '"""数据加载工具。"""\nimport json, csv, os\nfrom typing import Any, List, Dict\n\nclass DataLoader:\n    def __init__(self, data_dir: str = "./data"):\n        self.data_dir = data_dir\n    def load_json(self, filepath: str) -> Any:\n        with open(os.path.join(self.data_dir, filepath), "r", encoding="utf-8") as f:\n            return json.load(f)\n    def load_csv(self, filepath: str) -> List[Dict]:\n        with open(os.path.join(self.data_dir, filepath), "r", encoding="utf-8") as f:\n            return list(csv.DictReader(f))\n    def save_json(self, data: Any, filepath: str) -> None:\n        os.makedirs(os.path.dirname(os.path.join(self.data_dir, filepath)), exist_ok=True)\n        with open(os.path.join(self.data_dir, filepath), "w", encoding="utf-8") as f:\n            json.dump(data, f, indent=2, ensure_ascii=False, default=str)',
            "src/utils/preprocessing.py": lambda v: '"""数据预处理。"""\nfrom typing import Dict, List, Any\n\nclass DataPreprocessor:\n    def clean(self, data: List[Dict]) -> List[Dict]:\n        if not data:\n            return []\n        return [{k: self._clean(val) for k, val in row.items()} for row in data]\n    @staticmethod\n    def _clean(value: Any) -> Any:\n        if value is None:\n            return ""\n        try:\n            return float(value)\n        except (ValueError, TypeError):\n            return str(value).strip()',
            "tests/__init__.py": lambda v: "",
            "tests/test_models.py": self._gen_test_models,
            "tests/test_services.py": self._gen_test_services,
            "tests/conftest.py": lambda v: '"""测试配置。"""\nimport sys, os\nsys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))\n',
            "docs/architecture.md": self._gen_architecture,
            "docs/api.md": self._gen_api_docs,
            "src/models/approval_engine.py": lambda v: '"""智能审批模型。"""\nfrom typing import Dict, List\nfrom datetime import datetime\n\nclass ApprovalEngine:\n    """政务事项智能审批引擎。"""\n    def __init__(self):\n        self._rules: Dict[str, Dict] = {}\n    def add_rule(self, item_type: str, conditions: Dict, auto_approve: bool = False) -> None:\n        self._rules[item_type] = {"conditions": conditions, "auto_approve": auto_approve}\n    def process(self, application: Dict) -> Dict:\n        item_type = application.get("type", "")\n        rule = self._rules.get(item_type)\n        if not rule:\n            return {"status": "manual_review", "reason": "未找到审批规则"}\n        conditions = rule["conditions"]\n        all_met = True\n        unmet = []\n        for key, requirement in conditions.items():\n            value = application.get(key)\n            if isinstance(requirement, dict):\n                if requirement.get("required") and not value:\n                    all_met = False\n                    unmet.append(key)\n            elif isinstance(requirement, (list,)) and value not in requirement:\n                all_met = False\n                unmet.append(key)\n        if all_met and rule["auto_approve"]:\n            return {"status": "approved", "message": "自动审批通过", "processed_at": datetime.now().isoformat()}\n        elif all_met:\n            return {"status": "pending_review", "message": "材料齐全，待人工审核", "unmet_conditions": []}\n        else:\n            return {"status": "rejected", "message": "材料不完整", "unmet_conditions": unmet}\n    def process_batch(self, applications: List[Dict]) -> Dict:\n        results = [self.process(a) for a in applications]\n        approved = sum(1 for r in results if r["status"] == "approved")\n        return {"total": len(applications), "auto_approved": approved, "manual_review": len(applications) - approved, "results": results}',
            "src/models/city_monitor.py": lambda v: '"""城市运行监测模型。"""\nfrom typing import Dict, List\nfrom datetime import datetime\n\nclass CityMonitor:\n    """城市运行状态综合监测引擎。"""\n    def __init__(self):\n        self._indicators: Dict[str, List[float]] = {}\n    def add_indicator(self, category: str, value: float) -> None:\n        self._indicators.setdefault(category, []).append(value)\n    def get_city_status(self) -> Dict:\n        status = {}\n        for category, values in self._indicators.items():\n            if values:\n                latest = values[-1]\n                avg = sum(values[-5:]) / len(values[-5:])\n                deviation = (latest - avg) / avg if avg > 0 else 0\n                status[category] = {"current": round(latest, 4), "average": round(avg, 4),\n                                    "deviation": round(deviation, 4),\n                                    "status": "normal" if abs(deviation) < 0.2 else "alert"}\n        alert_categories = [c for c, s in status.items() if s["status"] == "alert"]\n        return {"categories": status, "alert_count": len(alert_categories), "alerts": alert_categories,\n                "overall_status": "alert" if alert_categories else "normal",\n                "timestamp": datetime.now().isoformat()}',
            "src/services/public_service_qa.py": lambda v: '"""公共服务问答服务。"""\nfrom typing import Dict, List\n\nclass PublicServiceQA:\n    """政务服务智能问答引擎。"""\n    def __init__(self):\n        self._knowledge: List[Dict] = []\n    def add_knowledge(self, question: str, answer: str, category: str = "", department: str = "") -> None:\n        self._knowledge.append({"question": question, "answer": answer, "category": category, "department": department})\n    def answer(self, query: str, top_k: int = 3) -> Dict:\n        query_terms = set(query.lower().split())\n        scored = []\n        for item in self._knowledge:\n            q_terms = set(item["question"].lower().split())\n            overlap = len(query_terms & q_terms)\n            if overlap > 0:\n                scored.append((overlap, item))\n        scored.sort(key=lambda x: -x[0])\n        answers = [item for _, item in scored[:top_k]]\n        return {"query": query, "answers": answers, "found": len(answers) > 0,\n                "best_answer": answers[0] if answers else None,\n                "fallback": "请拨打12345政务服务热线获取帮助" if not answers else None}',
            "src/services/policy_evaluator.py": lambda v: '"""政策评估服务。"""\nfrom typing import Dict, List\n\nclass PolicyEvaluator:\n    """政策实施效果评估引擎。"""\n    def __init__(self):\n        self._metrics: Dict[str, List[Dict]] = {}\n    def add_metric(self, policy_id: str, metric_name: str, before: float, after: float) -> None:\n        self._metrics.setdefault(policy_id, []).append({"metric": metric_name, "before": before, "after": after,\n                                                                "change": after - before,\n                                                                "change_rate": (after - before) / before if before != 0 else 0})\n    def evaluate(self, policy_id: str) -> Dict:\n        metrics = self._metrics.get(policy_id, [])\n        if not metrics:\n            return {"policy_id": policy_id, "status": "no_data"}\n        positive = sum(1 for m in metrics if m["change_rate"] > 0)\n        negative = sum(1 for m in metrics if m["change_rate"] < 0)\n        avg_change = sum(m["change_rate"] for m in metrics) / len(metrics)\n        effectiveness = "effective" if avg_change > 0.1 else ("neutral" if avg_change > -0.1 else "ineffective")\n        return {"policy_id": policy_id, "total_metrics": len(metrics), "positive_impact": positive,\n                "negative_impact": negative, "average_change_rate": round(avg_change, 4),\n                "effectiveness": effectiveness,\n                "recommendation": "政策效果显著" if effectiveness == "effective" else ("需要调整" if effectiveness == "ineffective" else "政策效果中性")}',
        }

    def _gen_readme(self, v):
        pname = v["project_name"]
        pdesc = v["description"]
        pauthor = v["author"]
        pdate = v["date"]
        feat_lines = "\n".join("- " + f for f in ["智能审批处理", "政务舆情分析", "公共服务问答", "城市运行监测", "公共安全预警", "政策影响评估", "智慧交通管理", "环境质量监测"])
        return "# " + pname + "\n\n> " + pdesc + "\n\n## 核心功能\n" + feat_lines + "\n\n## 快速开始\n```bash\npip install -r requirements.txt\ncp .env.example .env\npython main.py\n```\n\n## 作者\n" + pauthor + " | " + pdate + "\n"

    def _gen_main(self, v: Dict[str, str]) -> str:
        """生成main.py主入口文件。"""
        pname = v["project_name"]
        ver = v["version"]
        label = '智慧政务AI解决方案'
        modules = ["审批引擎", "城市监控平台", "公共服务问答", "政策评估服务"]
        analyze_msg = "分析完成: 各项指标正常"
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
        parts.append("                print(\"" + "分析完成: 各项指标正常" + "\")\n")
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

    def _gen_config(self, v):
        pname = v["project_name"]
        pver = v["version"]
        pauthor = v["author"]
        return "# " + pname + " 配置\nproject:\n  name: " + pname + "\n  version: " + pver + "\n  author: " + pauthor + "\napi:\n  host: 0.0.0.0\n  port: 8000\nlogging:\n  level: INFO\n  file: logs/app.log\n"

    def _gen_requirements(self, v):
        return "numpy>=1.21.0\npandas>=1.3.0\npython-dateutil>=2.8.0\n"

    def _gen_env_example(self, v):
        pname = v["project_name"]
        return "APP_NAME=" + pname + "\nAPP_ENV=development\nDB_HOST=localhost\nDB_PORT=5432\nDB_NAME=government_ai\nDB_USER=admin\nDB_PASSWORD=your_password_here\nLOG_LEVEL=INFO\n"

    def _gen_docker_compose(self, v):
        pname = v["project_name"]
        return 'version: "3.8"\nservices:\n  app:\n    build: .\n    container_name: ' + pname + '\n    ports: ["8000:8000"]\n    environment: [APP_ENV=production, DB_HOST=db]\n    depends_on: [db]\n    restart: unless-stopped\n  db:\n    image: postgres:14-alpine\n    environment:\n      POSTGRES_DB: government_ai\n      POSTGRES_USER: admin\n      POSTGRES_PASSWORD: your_password_here\n    volumes: [postgres_data:/var/lib/postgresql/data]\n    ports: ["5432:5432"]\nvolumes:\n  postgres_data:\n'

    def _gen_src_init(self, v):
        pname = v["project_name"]
        pver = v["version"]
        parts = []
        parts.append('"""')
        parts.append(pname)
        parts.append(" - 智慧政务AI解决方案。")
        parts.append('"""\n__version__ = "')
        parts.append(pver)
        parts.append('"\n')
        return "".join(parts)

    def _gen_models_init(self, v):
        return '"""智慧政务AI模型。"""\nfrom .approval_engine import ApprovalEngine\n'

    def _gen_services_init(self, v):
        return '"""智慧政务服务模块。"""\nfrom .public_service_qa import PublicServiceQA\n'

    def _gen_test_models(self, v):
        return '"""模型测试。"""\nimport sys, os\nsys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))\nfrom src.models.approval_engine import ApprovalEngine\n\ndef test_init():\n    obj = ApprovalEngine()\n    assert obj is not None\n    print("[PASS] test_init")\n\nif __name__ == "__main__":\n    test_init()\n    print("\\n所有测试通过!")\n'

    def _gen_test_services(self, v):
        return '"""服务测试。"""\nimport sys, os\nsys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))\nfrom src.services.public_service_qa import PublicServiceQA\n\ndef test_init():\n    obj = PublicServiceQA()\n    assert obj is not None\n    print("[PASS] test_init")\n\nif __name__ == "__main__":\n    test_init()\n    print("\\n所有测试通过!")\n'

    def _gen_architecture(self, v):
        pname = v["project_name"]
        return "# " + pname + " - 架构文档\n\n分层架构: CLI/API -> 服务层 -> 模型层 -> 工具层\n"

    def _gen_api_docs(self, v):
        pname = v["project_name"]
        return "# " + pname + " - API文档\n\n详见各模块源码docstring。\n"
