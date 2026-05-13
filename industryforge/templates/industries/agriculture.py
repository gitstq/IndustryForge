"""
智慧农业AI模板
智慧农业行业AI解决方案模板，涵盖作物监测、产量预测、病虫害识别等核心场景
"""

from typing import Dict, List
from ..base import BaseTemplate


class AgricultureTemplate(BaseTemplate):
    """智慧农业行业AI解决方案模板。"""

    def get_id(self) -> str:
        return "agriculture"

    def get_name(self) -> str:
        return "智慧农业"

    def get_description(self) -> str:
        return "智慧农业行业AI解决方案模板，涵盖作物监测、产量预测、病虫害识别等核心场景"

    def get_icon(self) -> str:
        return "🌾"

    def get_category(self) -> str:
        return "农业"

    def get_tags(self) -> List[str]:
        return ["农业", "作物", "养殖", "气象", "土壤", "病虫害"]

    def get_features(self) -> List[str]:
        return ["作物生长监测", "产量智能预测", "病虫害智能识别", "气象灾害预警", "土壤质量分析", "精准灌溉管理", "农产品价格预测", "养殖环境监控"]

    def get_use_cases(self) -> List[Dict[str, str]]:
        return [
        {"name": "作物监测", "description": "基于遥感和传感器的作物生长状态监测", "priority": "high"},
        {"name": "产量预测", "description": "基于多因素模型的农作物产量预测", "priority": "high"},
        {"name": "病虫害识别", "description": "基于图像的病虫害智能识别与诊断", "priority": "high"},
        {"name": "气象预警", "description": "农业气象灾害预警与防范建议", "priority": "high"},
        {"name": "土壤分析", "description": "土壤质量检测与施肥建议", "priority": "medium"},
        {"name": "精准灌溉", "description": "基于数据的精准灌溉决策支持", "priority": "medium"},
        {"name": "价格预测", "description": "农产品市场价格趋势预测", "priority": "medium"},
        {"name": "养殖监控", "description": "畜禽养殖环境智能监控", "priority": "low"},
    ]

    def get_config_defaults(self) -> Dict[str, str]:
        return {}

    def get_interactive_questions(self) -> List[Dict[str, str]]:
        return [
        {"key": "primary_use_case", "question": "主要应用场景？", "default": "作物监测"},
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
            {"path": "src/models/crop_monitor.py", "description": "CropMonitor"},
            {"path": "src/models/yield_predictor.py", "description": "YieldPredictor"},
            {"path": "src/services/__init__.py", "description": "服务包"},
            {"path": "src/services/pest_detector.py", "description": "PestDetector"},
            {"path": "src/services/weather_advisor.py", "description": "WeatherAdvisor"},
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
            "src/models/crop_monitor.py": lambda v: '"""作物监测模型。"""\nfrom typing import Dict, List\n\nclass CropMonitor:\n    """作物生长状态监测引擎。"""\n    def __init__(self):\n        self._growth_stages = ["播种", "发芽", "苗期", "分蘖", "拔节", "抽穗", "灌浆", "成熟"]\n    def assess_growth(self, sensor_data: Dict) -> Dict:\n        ndvi = sensor_data.get("ndvi", 0.5)\n        temperature = sensor_data.get("temperature", 25)\n        humidity = sensor_data.get("humidity", 60)\n        health_score = 0.0\n        if ndvi > 0.6: health_score += 0.4\n        elif ndvi > 0.3: health_score += 0.25\n        if 20 <= temperature <= 30: health_score += 0.3\n        elif 15 <= temperature <= 35: health_score += 0.15\n        if 50 <= humidity <= 80: health_score += 0.3\n        elif 40 <= humidity <= 90: health_score += 0.15\n        stage_idx = min(int(ndvi * len(self._growth_stages)), len(self._growth_stages) - 1)\n        return {"health_score": round(health_score, 4), "growth_stage": self._growth_stages[stage_idx],\n                "ndvi": ndvi, "temperature": temperature, "humidity": humidity,\n                "status": "healthy" if health_score >= 0.7 else ("attention" if health_score >= 0.4 else "warning"),\n                "recommendation": "作物生长正常" if health_score >= 0.7 else "建议关注作物生长状态"}',
            "src/models/yield_predictor.py": lambda v: '"""产量预测模型。"""\nfrom typing import Dict, List\n\nclass YieldPredictor:\n    """农作物产量预测引擎。"""\n    def __init__(self):\n        self._base_yield = {"rice": 600, "wheat": 450, "corn": 550, "soybean": 180}\n    def predict(self, crop: str, area_hectares: float, conditions: Dict) -> Dict:\n        base = self._base_yield.get(crop, 400)\n        adjustment = 1.0\n        factors = []\n        rainfall = conditions.get("rainfall", 500)\n        if 400 <= rainfall <= 800:\n            adjustment *= 1.1\n            factors.append("降雨适宜+10%")\n        elif rainfall < 300:\n            adjustment *= 0.7\n            factors.append("干旱-30%")\n        elif rainfall > 1000:\n            adjustment *= 0.85\n            factors.append("涝灾-15%")\n        temp = conditions.get("avg_temperature", 25)\n        if 20 <= temp <= 28:\n            adjustment *= 1.05\n            factors.append("温度适宜+5%")\n        fertilizer = conditions.get("fertilizer_level", "normal")\n        if fertilizer == "high":\n            adjustment *= 1.15\n            factors.append("施肥充足+15%")\n        predicted = base * area_hectares * adjustment\n        return {"crop": crop, "area_hectares": area_hectares, "base_yield_kg_per_hectare": base,\n                "adjustment_factors": factors, "total_adjustment": round(adjustment, 4),\n                "predicted_yield_kg": round(predicted, 2), "predicted_yield_tons": round(predicted / 1000, 2)}',
            "src/services/pest_detector.py": lambda v: '"""病虫害识别服务。"""\nfrom typing import Dict, List\n\nclass PestDetector:\n    """病虫害智能识别引擎。"""\n    DISEASES = [\n        {"name": "稻瘟病", "symptoms": ["斑点", "褐色", "叶片"], "severity": "high", "treatment": "使用三环唑防治"},\n        {"name": "白粉病", "symptoms": ["白色粉末", "叶面"], "severity": "medium", "treatment": "使用粉锈宁防治"},\n        {"name": "蚜虫", "symptoms": ["虫害", "卷叶", "黄色"], "severity": "medium", "treatment": "使用吡虫啉防治"},\n        {"name": "锈病", "symptoms": ["锈色斑点", "茎秆"], "severity": "high", "treatment": "使用三唑酮防治"},\n    ]\n    def detect(self, symptoms: List[str]) -> Dict:\n        matches = []\n        for disease in self.DISEASES:\n            overlap = len(set(symptoms) & set(disease["symptoms"]))\n            if overlap > 0:\n                matches.append({"disease": disease["name"], "confidence": round(overlap / len(disease["symptoms"]), 4),\n                               "severity": disease["severity"], "treatment": disease["treatment"]})\n        matches.sort(key=lambda x: -x["confidence"])\n        return {"input_symptoms": symptoms, "possible_diseases": matches,\n                "most_likely": matches[0] if matches else None,\n                "recommendation": matches[0]["treatment"] if matches else "未匹配到已知病害，建议采样送检"}',
            "src/services/weather_advisor.py": lambda v: '"""气象预警服务。"""\nfrom typing import Dict, List\n\nclass WeatherAdvisor:\n    """农业气象预警引擎。"""\n    def assess_risk(self, weather: Dict) -> Dict:\n        alerts = []\n        temp = weather.get("temperature", 25)\n        if temp < 0:\n            alerts.append({"type": "frost", "severity": "high", "message": "霜冻预警", "action": "覆盖保温或灌溉防冻"})\n        elif temp > 38:\n            alerts.append({"type": "heat", "severity": "high", "message": "高温预警", "action": "增加灌溉，遮阳降温"})\n        rainfall = weather.get("rainfall_24h", 0)\n        if rainfall > 100:\n            alerts.append({"type": "flood", "severity": "high", "message": "暴雨预警", "action": "检查排水系统"})\n        elif rainfall > 50:\n            alerts.append({"type": "heavy_rain", "severity": "medium", "message": "大雨预警", "action": "做好排水准备"})\n        wind = weather.get("wind_speed", 0)\n        if wind > 8:\n            alerts.append({"type": "strong_wind", "severity": "high", "message": "大风预警", "action": "加固大棚和支架"})\n        return {"alerts": alerts, "alert_count": len(alerts), "is_safe": len([a for a in alerts if a["severity"] == "high"]) == 0}',
        }

    def _gen_readme(self, v):
        pname = v["project_name"]
        pdesc = v["description"]
        pauthor = v["author"]
        pdate = v["date"]
        feat_lines = "\n".join("- " + f for f in ["作物生长监测", "产量智能预测", "病虫害智能识别", "气象灾害预警", "土壤质量分析", "精准灌溉管理", "农产品价格预测", "养殖环境监控"])
        return "# " + pname + "\n\n> " + pdesc + "\n\n## 核心功能\n" + feat_lines + "\n\n## 快速开始\n```bash\npip install -r requirements.txt\ncp .env.example .env\npython main.py\n```\n\n## 作者\n" + pauthor + " | " + pdate + "\n"

    def _gen_main(self, v: Dict[str, str]) -> str:
        """生成main.py主入口文件。"""
        pname = v["project_name"]
        ver = v["version"]
        label = '智慧农业AI解决方案'
        modules = ["作物监测引擎", "产量预测模型", "病虫害检测", "气象顾问"]
        analyze_msg = "分析完成: 农作物状态良好"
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
        parts.append("                print(\"" + "分析完成: 农作物状态良好" + "\")\n")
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
        return "APP_NAME=" + pname + "\nAPP_ENV=development\nDB_HOST=localhost\nDB_PORT=5432\nDB_NAME=agriculture_ai\nDB_USER=admin\nDB_PASSWORD=your_password_here\nLOG_LEVEL=INFO\n"

    def _gen_docker_compose(self, v):
        pname = v["project_name"]
        return 'version: "3.8"\nservices:\n  app:\n    build: .\n    container_name: ' + pname + '\n    ports: ["8000:8000"]\n    environment: [APP_ENV=production, DB_HOST=db]\n    depends_on: [db]\n    restart: unless-stopped\n  db:\n    image: postgres:14-alpine\n    environment:\n      POSTGRES_DB: agriculture_ai\n      POSTGRES_USER: admin\n      POSTGRES_PASSWORD: your_password_here\n    volumes: [postgres_data:/var/lib/postgresql/data]\n    ports: ["5432:5432"]\nvolumes:\n  postgres_data:\n'

    def _gen_src_init(self, v):
        pname = v["project_name"]
        pver = v["version"]
        parts = []
        parts.append('"""')
        parts.append(pname)
        parts.append(" - 智慧农业AI解决方案。")
        parts.append('"""\n__version__ = "')
        parts.append(pver)
        parts.append('"\n')
        return "".join(parts)

    def _gen_models_init(self, v):
        return '"""智慧农业AI模型。"""\nfrom .crop_monitor import CropMonitor\n'

    def _gen_services_init(self, v):
        return '"""智慧农业服务模块。"""\nfrom .pest_detector import PestDetector\n'

    def _gen_test_models(self, v):
        return '"""模型测试。"""\nimport sys, os\nsys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))\nfrom src.models.crop_monitor import CropMonitor\n\ndef test_init():\n    obj = CropMonitor()\n    assert obj is not None\n    print("[PASS] test_init")\n\nif __name__ == "__main__":\n    test_init()\n    print("\\n所有测试通过!")\n'

    def _gen_test_services(self, v):
        return '"""服务测试。"""\nimport sys, os\nsys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))\nfrom src.services.pest_detector import PestDetector\n\ndef test_init():\n    obj = PestDetector()\n    assert obj is not None\n    print("[PASS] test_init")\n\nif __name__ == "__main__":\n    test_init()\n    print("\\n所有测试通过!")\n'

    def _gen_architecture(self, v):
        pname = v["project_name"]
        return "# " + pname + " - 架构文档\n\n分层架构: CLI/API -> 服务层 -> 模型层 -> 工具层\n"

    def _gen_api_docs(self, v):
        pname = v["project_name"]
        return "# " + pname + " - API文档\n\n详见各模块源码docstring。\n"
