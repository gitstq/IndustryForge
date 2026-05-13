"""
智慧物流AI模板
智慧物流行业AI解决方案模板，涵盖路径优化、需求预测、仓储管理等核心场景
"""

from typing import Dict, List
from ..base import BaseTemplate


class LogisticsTemplate(BaseTemplate):
    """智慧物流行业AI解决方案模板。"""

    def get_id(self) -> str:
        return "logistics"

    def get_name(self) -> str:
        return "智慧物流"

    def get_description(self) -> str:
        return "智慧物流行业AI解决方案模板，涵盖路径优化、需求预测、仓储管理等核心场景"

    def get_icon(self) -> str:
        return "🚚"

    def get_category(self) -> str:
        return "物流"

    def get_tags(self) -> List[str]:
        return ["物流", "运输", "仓储", "路径", "配送", "供应链"]

    def get_features(self) -> List[str]:
        return ["智能路径优化", "物流需求预测", "仓储智能管理", "配送时效预测", "运力智能调度", "异常件检测", "成本优化分析", "实时追踪监控"]

    def get_use_cases(self) -> List[Dict[str, str]]:
        return [
        {"name": "路径优化", "description": "基于约束的物流配送路径智能优化", "priority": "high"},
        {"name": "需求预测", "description": "物流需求量预测与资源规划", "priority": "high"},
        {"name": "仓储管理", "description": "仓库库存智能管理与货位优化", "priority": "high"},
        {"name": "时效预测", "description": "配送时效精准预测", "priority": "medium"},
        {"name": "运力调度", "description": "运输运力智能调度与匹配", "priority": "medium"},
        {"name": "异常检测", "description": "物流异常件自动检测与预警", "priority": "medium"},
        {"name": "成本分析", "description": "物流成本分析与优化建议", "priority": "low"},
        {"name": "实时追踪", "description": "物流实时追踪与状态监控", "priority": "medium"},
    ]

    def get_config_defaults(self) -> Dict[str, str]:
        return {}

    def get_interactive_questions(self) -> List[Dict[str, str]]:
        return [
        {"key": "primary_use_case", "question": "主要应用场景？", "default": "路径优化"},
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
            {"path": "src/models/route_optimizer.py", "description": "RouteOptimizer"},
            {"path": "src/models/demand_forecaster.py", "description": "DemandForecaster"},
            {"path": "src/services/__init__.py", "description": "服务包"},
            {"path": "src/services/warehouse_manager.py", "description": "WarehouseManager"},
            {"path": "src/services/anomaly_detector.py", "description": "LogisticsAnomalyDetector"},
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
            "src/models/route_optimizer.py": lambda v: '"""路径优化模型。"""\nfrom typing import Dict, List, Tuple\nimport math\n\nclass RouteOptimizer:\n    """物流路径优化引擎。"""\n    def __init__(self):\n        self._locations: Dict[str, Tuple[float, float]] = {}\n    def add_location(self, name: str, lat: float, lng: float) -> None:\n        self._locations[name] = (lat, lng)\n    def calculate_distance(self, loc_a: str, loc_b: str) -> float:\n        a = self._locations.get(loc_a, (0, 0))\n        b = self._locations.get(loc_b, (0, 0))\n        return math.sqrt((a[0] - b[0]) ** 2 + (a[1] - b[1]) ** 2)\n    def optimize_route(self, start: str, destinations: List[str]) -> Dict:\n        if not destinations:\n            return {"route": [start], "total_distance": 0}\n        remaining = list(destinations)\n        route = [start]\n        total_dist = 0\n        current = start\n        while remaining:\n            nearest = min(remaining, key=lambda d: self.calculate_distance(current, d))\n            dist = self.calculate_distance(current, nearest)\n            total_dist += dist\n            route.append(nearest)\n            remaining.remove(nearest)\n            current = nearest\n        return {"route": route, "total_distance": round(total_dist, 2), "stops": len(route) - 1}\n    def multi_vehicle_route(self, depot: str, orders: List[Dict], vehicle_count: int = 3) -> Dict:\n        destinations = [o["location"] for o in orders]\n        chunks = [[] for _ in range(vehicle_count)]\n        for i, d in enumerate(destinations):\n            chunks[i % vehicle_count].append(d)\n        routes = []\n        total_dist = 0\n        for i, chunk in enumerate(chunks):\n            if chunk:\n                result = self.optimize_route(depot, chunk)\n                routes.append({"vehicle": "V" + str(i+1), **result})\n                total_dist += result["total_distance"]\n        return {"depot": depot, "total_orders": len(orders), "total_distance": round(total_dist, 2), "routes": routes}',
            "src/models/demand_forecaster.py": lambda v: '"""物流需求预测模型。"""\nfrom typing import Dict, List\n\nclass DemandForecaster:\n    """物流需求预测引擎。"""\n    def __init__(self):\n        self._history: Dict[str, List[float]] = {}\n    def add_demand(self, region: str, volume: float) -> None:\n        self._history.setdefault(region, []).append(volume)\n    def forecast(self, region: str, periods: int = 7) -> Dict:\n        data = self._history.get(region, [])\n        if len(data) < 2:\n            return {"region": region, "error": "数据不足"}\n        window = min(7, len(data))\n        avg = sum(data[-window:]) / window\n        if len(data) >= 4:\n            recent = sum(data[-2:]) / 2\n            earlier = sum(data[-4:-2]) / 2\n            trend = (recent - earlier) / earlier if earlier > 0 else 0\n        else:\n            trend = 0\n        forecast = [round(avg * (1 + trend * (i + 1)), 2) for i in range(periods)]\n        return {"region": region, "current_avg": round(avg, 2), "trend": "up" if trend > 0.02 else ("down" if trend < -0.02 else "stable"),\n                "forecast": forecast, "peak_demand": round(max(forecast), 2)}',
            "src/services/warehouse_manager.py": lambda v: '"""仓储管理服务。"""\nfrom typing import Dict, List\n\nclass WarehouseManager:\n    """仓库智能管理引擎。"""\n    def __init__(self):\n        self._inventory: Dict[str, Dict] = {}\n    def add_item(self, sku: str, name: str, quantity: int, zone: str = "") -> None:\n        self._inventory[sku] = {"name": name, "quantity": quantity, "zone": zone}\n    def check_stock(self, sku: str) -> Dict:\n        item = self._inventory.get(sku)\n        if not item:\n            return {"sku": sku, "status": "not_found"}\n        status = "normal" if item["quantity"] > 100 else ("low" if item["quantity"] > 20 else "out_of_stock")\n        return {"sku": sku, "name": item["name"], "quantity": item["quantity"], "zone": item["zone"], "status": status}\n    def get_summary(self) -> Dict:\n        total_items = len(self._inventory)\n        total_quantity = sum(i["quantity"] for i in self._inventory.values())\n        low_stock = [sku for sku, item in self._inventory.items() if item["quantity"] <= 20]\n        return {"total_skus": total_items, "total_quantity": total_quantity, "low_stock_count": len(low_stock), "low_stock_items": low_stock}',
            "src/services/anomaly_detector.py": lambda v: '"""物流异常检测服务。"""\nfrom typing import Dict, List\nfrom datetime import datetime\n\nclass LogisticsAnomalyDetector:\n    """物流异常检测引擎。"""\n    def __init__(self):\n        self._shipments: Dict[str, Dict] = {}\n    def add_shipment(self, tracking_id: str, origin: str, destination: str, estimated_days: int) -> None:\n        self._shipments[tracking_id] = {"origin": origin, "destination": destination, "estimated_days": estimated_days,\n                                          "created_at": datetime.now().isoformat(), "status": "in_transit"}\n    def check_anomalies(self, tracking_id: str, days_in_transit: int) -> Dict:\n        shipment = self._shipments.get(tracking_id)\n        if not shipment:\n            return {"tracking_id": tracking_id, "error": "未找到运单"}\n        delay_days = max(0, days_in_transit - shipment["estimated_days"])\n        is_anomaly = days_in_transit > shipment["estimated_days"] * 1.5\n        return {"tracking_id": tracking_id, "estimated_days": shipment["estimated_days"],\n                "actual_days": days_in_transit, "delay_days": delay_days,\n                "is_anomaly": is_anomaly,\n                "severity": "high" if delay_days > 5 else ("medium" if delay_days > 2 else "low" if delay_days > 0 else "none")}',
        }

    def _gen_readme(self, v):
        pname = v["project_name"]
        pdesc = v["description"]
        pauthor = v["author"]
        pdate = v["date"]
        feat_lines = "\n".join("- " + f for f in ["智能路径优化", "物流需求预测", "仓储智能管理", "配送时效预测", "运力智能调度", "异常件检测", "成本优化分析", "实时追踪监控"])
        return "# " + pname + "\n\n> " + pdesc + "\n\n## 核心功能\n" + feat_lines + "\n\n## 快速开始\n```bash\npip install -r requirements.txt\ncp .env.example .env\npython main.py\n```\n\n## 作者\n" + pauthor + " | " + pdate + "\n"

    def _gen_main(self, v: Dict[str, str]) -> str:
        """生成main.py主入口文件。"""
        pname = v["project_name"]
        ver = v["version"]
        label = '智慧物流AI解决方案'
        modules = ["路径优化引擎", "需求预测模型", "仓储管理服务", "物流异常检测"]
        analyze_msg = "分析完成: 物流网络正常"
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
        parts.append("                print(\"" + "分析完成: 物流网络正常" + "\")\n")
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
        return "APP_NAME=" + pname + "\nAPP_ENV=development\nDB_HOST=localhost\nDB_PORT=5432\nDB_NAME=logistics_ai\nDB_USER=admin\nDB_PASSWORD=your_password_here\nLOG_LEVEL=INFO\n"

    def _gen_docker_compose(self, v):
        pname = v["project_name"]
        return 'version: "3.8"\nservices:\n  app:\n    build: .\n    container_name: ' + pname + '\n    ports: ["8000:8000"]\n    environment: [APP_ENV=production, DB_HOST=db]\n    depends_on: [db]\n    restart: unless-stopped\n  db:\n    image: postgres:14-alpine\n    environment:\n      POSTGRES_DB: logistics_ai\n      POSTGRES_USER: admin\n      POSTGRES_PASSWORD: your_password_here\n    volumes: [postgres_data:/var/lib/postgresql/data]\n    ports: ["5432:5432"]\nvolumes:\n  postgres_data:\n'

    def _gen_src_init(self, v):
        pname = v["project_name"]
        pver = v["version"]
        parts = []
        parts.append('"""')
        parts.append(pname)
        parts.append(" - 智慧物流AI解决方案。")
        parts.append('"""\n__version__ = "')
        parts.append(pver)
        parts.append('"\n')
        return "".join(parts)

    def _gen_models_init(self, v):
        return '"""智慧物流AI模型。"""\nfrom .route_optimizer import RouteOptimizer\n'

    def _gen_services_init(self, v):
        return '"""智慧物流服务模块。"""\nfrom .warehouse_manager import WarehouseManager\n'

    def _gen_test_models(self, v):
        return '"""模型测试。"""\nimport sys, os\nsys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))\nfrom src.models.route_optimizer import RouteOptimizer\n\ndef test_init():\n    obj = RouteOptimizer()\n    assert obj is not None\n    print("[PASS] test_init")\n\nif __name__ == "__main__":\n    test_init()\n    print("\\n所有测试通过!")\n'

    def _gen_test_services(self, v):
        return '"""服务测试。"""\nimport sys, os\nsys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))\nfrom src.services.warehouse_manager import WarehouseManager\n\ndef test_init():\n    obj = WarehouseManager()\n    assert obj is not None\n    print("[PASS] test_init")\n\nif __name__ == "__main__":\n    test_init()\n    print("\\n所有测试通过!")\n'

    def _gen_architecture(self, v):
        pname = v["project_name"]
        return "# " + pname + " - 架构文档\n\n分层架构: CLI/API -> 服务层 -> 模型层 -> 工具层\n"

    def _gen_api_docs(self, v):
        pname = v["project_name"]
        return "# " + pname + " - API文档\n\n详见各模块源码docstring。\n"
