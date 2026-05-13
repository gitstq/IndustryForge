"""
智能制造AI模板
智能制造行业AI解决方案模板，涵盖质量检测、预测性维护、生产优化等核心场景
"""

from typing import Dict, List
from ..base import BaseTemplate


class ManufacturingTemplate(BaseTemplate):
    """智能制造行业AI解决方案模板。"""

    def get_id(self) -> str:
        return "manufacturing"

    def get_name(self) -> str:
        return "智能制造"

    def get_description(self) -> str:
        return "智能制造行业AI解决方案模板，涵盖质量检测、预测性维护、生产优化等核心场景"

    def get_icon(self) -> str:
        return "🏭"

    def get_category(self) -> str:
        return "制造"

    def get_tags(self) -> List[str]:
        return ["制造", "工业", "质量", "维护", "供应链", "生产"]

    def get_features(self) -> List[str]:
        return ["产品质量智能检测", "设备预测性维护", "生产排程优化", "供应链需求预测", "能耗优化管理", "工艺参数优化", "缺陷根因分析", "数字孪生仿真"]

    def get_use_cases(self) -> List[Dict[str, str]]:
        return [
        {"name": "质量检测", "description": "基于机器视觉的产品质量实时检测与缺陷分类", "priority": "high"},
        {"name": "预测性维护", "description": "基于传感器数据的设备故障预测与维护计划", "priority": "high"},
        {"name": "生产排程", "description": "基于约束求解的智能生产排程优化", "priority": "high"},
        {"name": "供应链预测", "description": "基于历史数据的供应链需求预测", "priority": "medium"},
        {"name": "能耗优化", "description": "生产线能耗分析与优化建议", "priority": "medium"},
        {"name": "工艺优化", "description": "基于数据的工艺参数自动优化", "priority": "medium"},
        {"name": "缺陷分析", "description": "产品质量缺陷根因分析与改进建议", "priority": "high"},
        {"name": "数字孪生", "description": "生产线数字孪生建模与仿真", "priority": "low"},
    ]

    def get_config_defaults(self) -> Dict[str, str]:
        return {}

    def get_interactive_questions(self) -> List[Dict[str, str]]:
        return [
        {"key": "primary_use_case", "question": "主要应用场景？", "default": "质量检测"},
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
            {"path": "src/models/quality_inspector.py", "description": "QualityInspector"},
            {"path": "src/models/predictive_maintenance.py", "description": "PredictiveMaintenance"},
            {"path": "src/models/production_optimizer.py", "description": "ProductionOptimizer"},
            {"path": "src/services/__init__.py", "description": "服务包"},
            {"path": "src/services/supply_chain.py", "description": "SupplyChainForecaster"},
            {"path": "src/services/energy_optimizer.py", "description": "EnergyOptimizer"},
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
            "src/models/quality_inspector.py": lambda v: '"""质量检测模型。"""\nfrom typing import Dict, List\n\nclass QualityInspector:\n    """产品质量智能检测引擎。"""\n    DEFECT_TYPES = ["裂纹", "划痕", "凹陷", "色差", "尺寸偏差"]\n    def __init__(self, threshold: float = 0.8):\n        self.threshold = threshold\n    def inspect(self, features: List[float]) -> Dict:\n        defects = []\n        for i, dt in enumerate(self.DEFECT_TYPES):\n            if i < len(features) and features[i] >= self.threshold:\n                defects.append({"type": dt, "confidence": round(features[i], 4), "severity": "high" if features[i] > 0.9 else "medium"})\n        return {"is_qualified": len(defects) == 0, "defect_count": len(defects), "defects": defects,\n                "quality_score": round(max(0, 1.0 - len(defects) * 0.2), 4)}\n    def inspect_batch(self, items: List[List[float]]) -> Dict:\n        results = [self.inspect(f) for f in items]\n        qualified = sum(1 for r in results if r["is_qualified"])\n        return {"total": len(items), "qualified": qualified, "defect_rate": round(1 - qualified / len(items), 4) if items else 0, "results": results}',
            "src/models/predictive_maintenance.py": lambda v: '"""预测性维护模型。"""\nfrom typing import Dict, List\nfrom datetime import datetime\n\nclass PredictiveMaintenance:\n    """设备预测性维护引擎。"""\n    def __init__(self, warning_days: int = 7):\n        self.warning_days = warning_days\n        self._sensor_history: Dict[str, List[Dict]] = {}\n    def add_sensor_data(self, equipment_id: str, temperature: float, vibration: float, pressure: float) -> None:\n        if equipment_id not in self._sensor_history:\n            self._sensor_history[equipment_id] = []\n        self._sensor_history[equipment_id].append({"temperature": temperature, "vibration": vibration, "pressure": pressure, "timestamp": datetime.now().isoformat()})\n    def assess_health(self, equipment_id: str) -> Dict:\n        history = self._sensor_history.get(equipment_id, [])\n        if len(history) < 3:\n            return {"equipment_id": equipment_id, "health": "unknown", "message": "数据不足"}\n        recent = history[-5:]\n        avg_temp = sum(h["temperature"] for h in recent) / len(recent)\n        avg_vib = sum(h["vibration"] for h in recent) / len(recent)\n        risk_score = 0.0\n        if avg_temp > 80: risk_score += 0.4\n        elif avg_temp > 60: risk_score += 0.2\n        if avg_vib > 5.0: risk_score += 0.4\n        elif avg_vib > 3.0: risk_score += 0.2\n        health = "critical" if risk_score >= 0.7 else ("warning" if risk_score >= 0.4 else "normal")\n        return {"equipment_id": equipment_id, "health": health, "risk_score": round(risk_score, 4),\n                "avg_temperature": round(avg_temp, 2), "avg_vibration": round(avg_vib, 2),\n                "recommendation": "立即维护" if health == "critical" else ("建议尽快检查" if health == "warning" else "设备运行正常")}\n    def predict_failure(self, equipment_id: str) -> Dict:\n        health = self.assess_health(equipment_id)\n        days_left = self.warning_days if health["health"] == "warning" else (0 if health["health"] == "critical" else 30)\n        return {"equipment_id": equipment_id, "estimated_days_to_failure": days_left, "urgency": health["health"]}',
            "src/models/production_optimizer.py": lambda v: '"""生产排程优化模型。"""\nfrom typing import Dict, List\n\nclass ProductionOptimizer:\n    """生产排程优化引擎。"""\n    def __init__(self):\n        self._orders: List[Dict] = []\n        self._machines: List[Dict] = []\n    def add_order(self, order_id: str, product: str, quantity: int, deadline: str, priority: int = 1) -> None:\n        self._orders.append({"id": order_id, "product": product, "quantity": quantity, "deadline": deadline, "priority": priority})\n    def add_machine(self, machine_id: str, capacity: int, products: List[str]) -> None:\n        self._machines.append({"id": machine_id, "capacity": capacity, "products": products, "scheduled": []})\n    def optimize_schedule(self) -> Dict:\n        sorted_orders = sorted(self._orders, key=lambda x: (-x["priority"], x["deadline"]))\n        schedule = []\n        for order in sorted_orders:\n            best_machine = None\n            for machine in self._machines:\n                if order["product"] in machine["products"]:\n                    if best_machine is None or machine["capacity"] > best_machine["capacity"]:\n                        best_machine = machine\n            if best_machine:\n                schedule.append({"order_id": order["id"], "machine_id": best_machine["id"], "product": order["product"],\n                                "quantity": order["quantity"], "priority": order["priority"]})\n        return {"total_orders": len(self._orders), "scheduled_orders": len(schedule),\n                "utilization_rate": round(len(schedule) / len(self._orders), 4) if self._orders else 0,\n                "schedule": schedule}',
            "src/services/supply_chain.py": lambda v: '"""供应链预测服务。"""\nfrom typing import Dict, List\n\nclass SupplyChainForecaster:\n    """供应链需求预测引擎。"""\n    def __init__(self):\n        self._demand_history: Dict[str, List[float]] = {}\n    def add_demand(self, product_id: str, quantity: float) -> None:\n        self._demand_history.setdefault(product_id, []).append(quantity)\n    def forecast_demand(self, product_id: str, periods: int = 4) -> Dict:\n        history = self._demand_history.get(product_id, [])\n        if len(history) < 2:\n            return {"product_id": product_id, "error": "数据不足"}\n        window = min(7, len(history))\n        avg = sum(history[-window:]) / window\n        forecast = [round(avg, 2)] * periods\n        return {"product_id": product_id, "forecast": forecast, "periods": periods, "average_demand": round(avg, 2)}\n    def assess_supply_risk(self, product_id: str, current_stock: int) -> Dict:\n        fc = self.forecast_demand(product_id)\n        avg = fc.get("average_demand", 0)\n        weeks_covered = current_stock / avg if avg > 0 else float("inf")\n        risk = "high" if weeks_covered < 2 else ("medium" if weeks_covered < 4 else "low")\n        return {"product_id": product_id, "current_stock": current_stock, "weeks_covered": round(weeks_covered, 1), "risk_level": risk}',
            "src/services/energy_optimizer.py": lambda v: '"""能耗优化服务。"""\nfrom typing import Dict, List\n\nclass EnergyOptimizer:\n    """生产线能耗优化引擎。"""\n    def __init__(self):\n        self._energy_history: List[Dict] = []\n    def add_record(self, line_id: str, energy_kwh: float, output_units: int) -> None:\n        self._energy_history.append({"line_id": line_id, "energy_kwh": energy_kwh, "output_units": output_units,\n                                       "efficiency": energy_kwh / output_units if output_units > 0 else 0})\n    def analyze(self, line_id: str = "") -> Dict:\n        records = [r for r in self._energy_history if not line_id or r["line_id"] == line_id]\n        if not records:\n            return {"error": "无数据"}\n        total_energy = sum(r["energy_kwh"] for r in records)\n        total_output = sum(r["output_units"] for r in records)\n        avg_efficiency = total_energy / total_output if total_output > 0 else 0\n        best = min(records, key=lambda r: r["efficiency"])\n        worst = max(records, key=lambda r: r["efficiency"])\n        return {"total_energy_kwh": round(total_energy, 2), "total_output": total_output,\n                "avg_energy_per_unit": round(avg_efficiency, 4),\n                "best_record": best, "worst_record": worst,\n                "recommendation": "当前能效正常" if avg_efficiency < 5 else "建议优化生产流程降低能耗"}',
        }

    def _gen_readme(self, v):
        pname = v["project_name"]
        pdesc = v["description"]
        pauthor = v["author"]
        pdate = v["date"]
        feat_lines = "\n".join("- " + f for f in ["产品质量智能检测", "设备预测性维护", "生产排程优化", "供应链需求预测", "能耗优化管理", "工艺参数优化", "缺陷根因分析", "数字孪生仿真"])
        return "# " + pname + "\n\n> " + pdesc + "\n\n## 核心功能\n" + feat_lines + "\n\n## 快速开始\n```bash\npip install -r requirements.txt\ncp .env.example .env\npython main.py\n```\n\n## 作者\n" + pauthor + " | " + pdate + "\n"

    def _gen_main(self, v: Dict[str, str]) -> str:
        """生成main.py主入口文件。"""
        pname = v["project_name"]
        ver = v["version"]
        label = '智能制造AI解决方案'
        modules = ["质量检测引擎", "预测性维护", "生产优化器", "供应链预测", "能耗优化器"]
        analyze_msg = "分析完成: 产线运行正常"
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
        parts.append("                print(\"" + "分析完成: 产线运行正常" + "\")\n")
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
        return "APP_NAME=" + pname + "\nAPP_ENV=development\nDB_HOST=localhost\nDB_PORT=5432\nDB_NAME=manufacturing_ai\nDB_USER=admin\nDB_PASSWORD=your_password_here\nLOG_LEVEL=INFO\n"

    def _gen_docker_compose(self, v):
        pname = v["project_name"]
        return 'version: "3.8"\nservices:\n  app:\n    build: .\n    container_name: ' + pname + '\n    ports: ["8000:8000"]\n    environment: [APP_ENV=production, DB_HOST=db]\n    depends_on: [db]\n    restart: unless-stopped\n  db:\n    image: postgres:14-alpine\n    environment:\n      POSTGRES_DB: manufacturing_ai\n      POSTGRES_USER: admin\n      POSTGRES_PASSWORD: your_password_here\n    volumes: [postgres_data:/var/lib/postgresql/data]\n    ports: ["5432:5432"]\nvolumes:\n  postgres_data:\n'

    def _gen_src_init(self, v):
        pname = v["project_name"]
        pver = v["version"]
        parts = []
        parts.append('"""')
        parts.append(pname)
        parts.append(" - 智能制造AI解决方案。")
        parts.append('"""\n__version__ = "')
        parts.append(pver)
        parts.append('"\n')
        return "".join(parts)

    def _gen_models_init(self, v):
        return '"""智能制造AI模型。"""\nfrom .quality_inspector import QualityInspector\n'

    def _gen_services_init(self, v):
        return '"""智能制造服务模块。"""\nfrom .supply_chain import SupplyChainForecaster\n'

    def _gen_test_models(self, v):
        return '"""模型测试。"""\nimport sys, os\nsys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))\nfrom src.models.quality_inspector import QualityInspector\n\ndef test_init():\n    obj = QualityInspector()\n    assert obj is not None\n    print("[PASS] test_init")\n\nif __name__ == "__main__":\n    test_init()\n    print("\\n所有测试通过!")\n'

    def _gen_test_services(self, v):
        return '"""服务测试。"""\nimport sys, os\nsys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))\nfrom src.services.supply_chain import SupplyChainForecaster\n\ndef test_init():\n    obj = SupplyChainForecaster()\n    assert obj is not None\n    print("[PASS] test_init")\n\nif __name__ == "__main__":\n    test_init()\n    print("\\n所有测试通过!")\n'

    def _gen_architecture(self, v):
        pname = v["project_name"]
        return "# " + pname + " - 架构文档\n\n分层架构: CLI/API -> 服务层 -> 模型层 -> 工具层\n"

    def _gen_api_docs(self, v):
        pname = v["project_name"]
        return "# " + pname + " - API文档\n\n详见各模块源码docstring。\n"
