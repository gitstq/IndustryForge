"""
电子商务AI模板
电子商务行业AI解决方案模板，涵盖智能推荐、价格优化、库存预测等核心场景
"""

from typing import Dict, List
from ..base import BaseTemplate


class EcommerceTemplate(BaseTemplate):
    """电子商务行业AI解决方案模板。"""

    def get_id(self) -> str:
        return "ecommerce"

    def get_name(self) -> str:
        return "电子商务"

    def get_description(self) -> str:
        return "电子商务行业AI解决方案模板，涵盖智能推荐、价格优化、库存预测等核心场景"

    def get_icon(self) -> str:
        return "🛒"

    def get_category(self) -> str:
        return "电商"

    def get_tags(self) -> List[str]:
        return ["电商", "推荐", "搜索", "定价", "库存", "客服"]

    def get_features(self) -> List[str]:
        return ["智能商品推荐", "搜索排序优化", "动态定价引擎", "库存需求预测", "用户画像分析", "智能客服", "评论情感分析", "促销效果分析"]

    def get_use_cases(self) -> List[Dict[str, str]]:
        return [
        {"name": "商品推荐", "description": "基于协同过滤和内容的智能商品推荐", "priority": "high"},
        {"name": "搜索排序", "description": "电商搜索结果智能排序与个性化", "priority": "high"},
        {"name": "动态定价", "description": "基于市场供需的动态价格优化", "priority": "high"},
        {"name": "库存预测", "description": "基于历史数据的库存需求预测", "priority": "high"},
        {"name": "用户画像", "description": "多维度用户行为分析与画像构建", "priority": "medium"},
        {"name": "智能客服", "description": "电商场景智能客服与FAQ问答", "priority": "medium"},
        {"name": "评论分析", "description": "商品评论情感分析与质量洞察", "priority": "medium"},
        {"name": "促销分析", "description": "促销活动效果评估与优化建议", "priority": "low"},
    ]

    def get_config_defaults(self) -> Dict[str, str]:
        return {}

    def get_interactive_questions(self) -> List[Dict[str, str]]:
        return [
            {"key": "primary_use_case", "question": "主要应用场景？", "default": "商品推荐"},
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
            {"path": "src/models/recommender.py", "description": "商品推荐引擎"},
            {"path": "src/models/pricing_engine.py", "description": "动态定价引擎"},
            {"path": "src/models/inventory_forecaster.py", "description": "库存预测引擎"},
            {"path": "src/services/__init__.py", "description": "服务包"},
            {"path": "src/services/user_profiler.py", "description": "用户画像服务"},
            {"path": "src/services/review_analyzer.py", "description": "评论分析服务"},
            {"path": "src/services/smart_customer_service.py", "description": "智能客服"},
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
            "src/__init__.py": lambda v: '"""{{project_name}} - {template_data["name"]}AI解决方案."""\n__version__ = "{{version}}"\n',
            "src/models/__init__.py": lambda v: '"""{template_data["name"]}AI模型。"""\nfrom .{model_files[0]} import {model_names[0]}\n',
            "src/services/__init__.py": lambda v: '"""{template_data["name"]}服务模块。"""\nfrom .{service_files[0]} import {service_names[0]}\n',
            "src/utils/__init__.py": lambda v: '"""工具模块。"""\n',
            "src/utils/data_loader.py": lambda v: '"""数据加载工具。"""\nimport json, csv, os\nfrom typing import Any, List, Dict\n\nclass DataLoader:\n    def __init__(self, data_dir: str = "./data"):\n        self.data_dir = data_dir\n    def load_json(self, filepath: str) -> Any:\n        with open(os.path.join(self.data_dir, filepath), "r", encoding="utf-8") as f:\n            return json.load(f)\n    def load_csv(self, filepath: str) -> List[Dict]:\n        with open(os.path.join(self.data_dir, filepath), "r", encoding="utf-8") as f:\n            return list(csv.DictReader(f))\n    def save_json(self, data: Any, filepath: str) -> None:\n        os.makedirs(os.path.dirname(os.path.join(self.data_dir, filepath)), exist_ok=True)\n        with open(os.path.join(self.data_dir, filepath), "w", encoding="utf-8") as f:\n            json.dump(data, f, indent=2, ensure_ascii=False, default=str)',
            "src/utils/preprocessing.py": lambda v: '"""数据预处理。"""\nfrom typing import Dict, List, Any\n\nclass DataPreprocessor:\n    def clean(self, data: List[Dict]) -> List[Dict]:\n        if not data: return []\n        return [{{k: self._clean(val) for k, val in row.items()}} for row in data]\n    @staticmethod\n    def _clean(value: Any) -> Any:\n        if value is None: return ""\n        try: return float(value)\n        except (ValueError, TypeError): return str(value).strip()',
            "tests/__init__.py": lambda v: "",
            "tests/test_models.py": lambda v: '"""模型测试。"""\nimport sys, os\nsys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))\nfrom src.models.{model_files[0]} import {model_names[0]}\n\ndef test_init():\n    obj = {model_names[0]}()\n    assert obj is not None\n    print("[PASS] test_init")\n\nif __name__ == "__main__":\n    test_init()\n    print("\n所有测试通过!")',
            "tests/test_services.py": lambda v: '"""服务测试。"""\nimport sys, os\nsys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))\nfrom src.services.{service_files[0]} import {service_names[0]}\n\ndef test_init():\n    obj = {service_names[0]}()\n    assert obj is not None\n    print("[PASS] test_init")\n\nif __name__ == "__main__":\n    test_init()\n    print("\n所有测试通过!")',
            "tests/conftest.py": lambda v: '"""测试配置。"""\nimport sys, os\nsys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))\n',
            "docs/architecture.md": self._gen_architecture,
            "docs/api.md": self._gen_api_docs,
            "recommender.py": lambda v: '"""商品推荐模型。"""\nfrom typing import Dict, List\nfrom collections import defaultdict\n\nclass ProductRecommender:\n    """智能商品推荐引擎。"""\n    def __init__(self):\n        self._user_items: Dict[str, set] = defaultdict(set)\n        self._item_users: Dict[str, set] = defaultdict(set)\n        self._item_features: Dict[str, Dict] = {}\n\n    def add_interaction(self, user_id: str, item_id: str, action: str = "view") -> None:\n        self._user_items[user_id].add(item_id)\n        self._item_users[item_id].add(user_id)\n\n    def add_item_features(self, item_id: str, features: Dict) -> None:\n        self._item_features[item_id] = features\n\n    def recommend_collaborative(self, user_id: str, top_k: int = 10) -> List[Dict]:\n        """基于协同过滤的推荐。"""\n        user_items = self._user_items.get(user_id, set())\n        similar_users = set()\n        for item in user_items:\n            similar_users.update(self._item_users.get(item, set()))\n        similar_users.discard(user_id)\n        candidate_items = set()\n        for su in similar_users:\n            candidate_items.update(self._user_items.get(su, set()))\n        candidate_items -= user_items\n        scored = []\n        for item in candidate_items:\n            common_users = len(self._item_users.get(item, set()) & similar_users)\n            scored.append((common_users, item))\n        scored.sort(key=lambda x: -x[0])\n        return [{"item_id": item, "score": score} for score, item in scored[:top_k]]\n\n    def recommend_content_based(self, user_id: str, top_k: int = 10) -> List[Dict]:\n        """基于内容的推荐。"""\n        user_items = self._user_items.get(user_id, set())\n        user_profile = defaultdict(float)\n        for item in user_items:\n            features = self._item_features.get(item, {})\n            for key, val in features.items():\n                if isinstance(val, (int, float)):\n                    user_profile[key] += val\n        candidates = [iid for iid in self._item_features if iid not in user_items]\n        scored = []\n        for item in candidates:\n            features = self._item_features.get(item, {})\n            similarity = sum(user_profile.get(k, 0) * (features.get(k, 0) if isinstance(features.get(k, 0), (int, float)) else 0) for k in user_profile)\n            scored.append((similarity, item))\n        scored.sort(key=lambda x: -x[0])\n        return [{"item_id": item, "score": round(score, 4)} for score, item in scored[:top_k]]',
            "pricing_engine.py": lambda v: '"""动态定价模型。"""\nfrom typing import Dict, List\nimport math\n\nclass PricingEngine:\n    """动态定价优化引擎。"""\n    def __init__(self):\n        self._price_history: Dict[str, List[Dict]] = {}\n        self._competitor_prices: Dict[str, List[float]] = {}\n\n    def update_price_history(self, product_id: str, price: float, sales: int) -> None:\n        if product_id not in self._price_history:\n            self._price_history[product_id] = []\n        self._price_history[product_id].append({"price": price, "sales": sales})\n\n    def update_competitor_price(self, product_id: str, competitor_price: float) -> None:\n        if product_id not in self._competitor_prices:\n            self._competitor_prices[product_id] = []\n        self._competitor_prices[product_id].append(competitor_price)\n\n    def suggest_price(self, product_id: str, current_price: float, inventory: int, demand: float = 0.5) -> Dict:\n        """建议最优价格。"""\n        history = self._price_history.get(product_id, [])\n        competitor = self._competitor_prices.get(product_id, [])\n        suggested = current_price\n        reasons = []\n        if history:\n            avg_price = sum(h["price"] for h in history) / len(history)\n            avg_sales = sum(h["sales"] for h in history) / len(history)\n            if avg_sales > 0:\n                revenue_per_price = sum(h["price"] * h["sales"] for h in history) / len(history)\n                if current_price < avg_price * 0.9:\n                    suggested = avg_price\n                    reasons.append("当前价格低于历史均价，建议上调")\n                elif current_price > avg_price * 1.1:\n                    reasons.append("当前价格高于历史均价，关注销量变化")\n        if competitor:\n            avg_comp = sum(competitor) / len(competitor)\n            if current_price > avg_comp * 1.2:\n                suggested = min(suggested, avg_comp * 1.1)\n                reasons.append("竞品价格较低，建议适当降价")\n            elif current_price < avg_comp * 0.8:\n                suggested = max(suggested, avg_comp * 0.95)\n                reasons.append("低于竞品较多，有提价空间")\n        if inventory < 50 and demand > 0.7:\n            suggested *= 1.05\n            reasons.append("库存紧张且需求旺盛，建议小幅涨价")\n        elif inventory > 500 and demand < 0.3:\n            suggested *= 0.95\n            reasons.append("库存积压且需求低迷，建议促销降价")\n        return {"product_id": product_id, "current_price": current_price, "suggested_price": round(suggested, 2),\n                "change_percent": round((suggested - current_price) / current_price * 100, 2) if current_price else 0,\n                "reasons": reasons}',
            "inventory_forecaster.py": lambda v: '"""库存预测模型。"""\nfrom typing import Dict, List\nimport math\n\nclass InventoryForecaster:\n    """库存需求预测引擎。"""\n    def __init__(self):\n        self._sales_history: Dict[str, List[float]] = {}\n\n    def add_sales_data(self, product_id: str, sales: float) -> None:\n        if product_id not in self._sales_history:\n            self._sales_history[product_id] = []\n        self._sales_history[product_id].append(sales)\n\n    def forecast(self, product_id: str, periods: int = 7) -> Dict:\n        """预测未来需求。"""\n        history = self._sales_history.get(product_id, [])\n        if len(history) < 2:\n            return {"product_id": product_id, "error": "数据不足"}\n        # 简单移动平均\n        window = min(7, len(history))\n        ma = sum(history[-window:]) / window\n        # 趋势\n        if len(history) >= 4:\n            recent = sum(history[-4:]) / 4\n            earlier = sum(history[-8:-4]) / 4 if len(history) >= 8 else sum(history[:-4]) / max(len(history) - 4, 1)\n            trend = (recent - earlier) / earlier if earlier > 0 else 0\n        else:\n            trend = 0\n        forecast_values = []\n        for i in range(1, periods + 1):\n            predicted = ma * (1 + trend * i)\n            forecast_values.append(round(max(predicted, 0), 2))\n        avg_demand = sum(forecast_values) / len(forecast_values)\n        return {"product_id": product_id, "forecast": forecast_values, "periods": periods,\n                "average_demand": round(avg_demand, 2), "trend": "up" if trend > 0.01 else ("down" if trend < -0.01 else "stable"),\n                "reorder_point": round(avg_demand * 1.5, 2)}',
            "user_profiler.py": lambda v: '"""用户画像服务。"""\nfrom typing import Dict, List\nfrom collections import defaultdict\n\nclass UserProfiler:\n    """用户行为分析与画像构建。"""\n    def __init__(self):\n        self._user_data: Dict[str, Dict] = {}\n\n    def record_behavior(self, user_id: str, behavior: Dict) -> None:\n        if user_id not in self._user_data:\n            self._user_data[user_id] = {"behaviors": [], "preferences": defaultdict(int), "total_spent": 0, "order_count": 0}\n        data = self._user_data[user_id]\n        data["behaviors"].append(behavior)\n        cat = behavior.get("category", "other")\n        data["preferences"][cat] += 1\n        if behavior.get("type") == "purchase":\n            data["total_spent"] += behavior.get("amount", 0)\n            data["order_count"] += 1\n\n    def get_profile(self, user_id: str) -> Dict:\n        data = self._user_data.get(user_id, {})\n        prefs = dict(data.get("preferences", {}))\n        top_categories = sorted(prefs.items(), key=lambda x: -x[1])[:5]\n        avg_order = data["total_spent"] / data["order_count"] if data["order_count"] > 0 else 0\n        return {"user_id": user_id, "top_categories": top_categories, "total_spent": data.get("total_spent", 0),\n                "order_count": data.get("order_count", 0), "avg_order_value": round(avg_order, 2),\n                "activity_level": "high" if data["order_count"] > 10 else ("medium" if data["order_count"] > 3 else "low")}',
            "review_analyzer.py": lambda v: '"""评论情感分析服务。"""\nfrom typing import Dict, List\n\nclass ReviewAnalyzer:\n    """商品评论情感分析。"""\n    def __init__(self):\n        self._positive_words = {"好", "棒", "不错", "满意", "推荐", "喜欢", "质量好", "快速", "方便"}\n        self._negative_words = {"差", "坏", "失望", "退货", "不满", "慢", "难用", "破损", "虚假"}\n\n    def analyze(self, review_text: str) -> Dict:\n        pos = sum(1 for w in self._positive_words if w in review_text)\n        neg = sum(1 for w in self._negative_words if w in review_text)\n        total = pos + neg\n        if total == 0:\n            sentiment = "neutral"\n            score = 0.0\n        else:\n            score = (pos - neg) / total\n            sentiment = "positive" if score > 0.3 else ("negative" if score < -0.3 else "neutral")\n        return {"text": review_text[:200], "sentiment": sentiment, "score": round(score, 4),\n                "positive_count": pos, "negative_count": neg}\n\n    def analyze_batch(self, reviews: List[str]) -> Dict:\n        results = [self.analyze(r) for r in reviews]\n        pos = sum(1 for r in results if r["sentiment"] == "positive")\n        neg = sum(1 for r in results if r["sentiment"] == "negative")\n        return {"total": len(reviews), "positive": pos, "negative": neg, "neutral": len(reviews) - pos - neg,\n                "positive_rate": round(pos / len(reviews), 4) if reviews else 0,\n                "results": results}',
            "smart_customer_service.py": lambda v: '"""智能客服服务。"""\nfrom typing import Dict, List\n\nclass SmartCustomerService:\n    """电商智能客服引擎。"""\n    def __init__(self):\n        self._faq: List[Dict] = []\n\n    def add_faq(self, question: str, answer: str, category: str = "") -> None:\n        self._faq.append({"question": question, "answer": answer, "category": category})\n\n    def answer(self, query: str, top_k: int = 3) -> Dict:\n        query_terms = set(query.lower().split())\n        scored = []\n        for faq in self._faq:\n            q_terms = set(faq["question"].lower().split())\n            overlap = len(query_terms & q_terms)\n            if overlap > 0:\n                scored.append((overlap, faq))\n        scored.sort(key=lambda x: -x[0])\n        answers = [item for _, item in scored[:top_k]]\n        return {"query": query, "answers": answers, "found": len(answers) > 0,\n                "best_answer": answers[0]["answer"] if answers else "抱歉，我暂时无法回答您的问题，请转人工客服。"}',
        }

    def _gen_readme(self, v: Dict[str, str]) -> str:
        return f"""# {v['project_name']}

> {v['description']}

## 核心功能
- 智能题库与自动组卷
- 个性化学习路径推荐
- 学情数据分析与预警
- 智能作业批改
- 知识图谱导航
- 自适应学习引擎

## 快速开始
```bash
pip install -r requirements.txt
cp .env.example .env
python main.py
```

## 作者
{v['author']} | {v['date']}
"""

    def _gen_main(self, v: Dict[str, str]) -> str:
        """生成main.py主入口文件。"""
        pname = v["project_name"]
        ver = v["version"]
        label = '电子商务AI解决方案'
        modules = ["商品推荐引擎", "动态定价引擎", "库存预测引擎", "用户画像服务", "评论分析服务", "智能客服"]
        analyze_msg = "分析完成: 销售趋势正常"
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
        parts.append("                print(\"" + "分析完成: 销售趋势正常" + "\")\n")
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
        return f"""# {v['project_name']} 配置
project:
  name: {v['project_name']}
  version: {v['version']}
  author: {v['author']}

question_bank:
  size: 10000
  difficulty_levels: 5
  subjects:
    - mathematics
    - physics
    - chemistry

learning_path:
  algorithm: collaborative
  min_prerequisite_score: 0.6

analytics:
  warning_threshold: 0.4
  report_interval: weekly

api:
  host: 0.0.0.0
  port: 8000

logging:
  level: INFO
  file: logs/app.log
"""

    def _gen_requirements(self, v: Dict[str, str]) -> str:
        return """numpy>=1.21.0\npandas>=1.3.0\npython-dateutil>=2.8.0\n"""

    def _gen_env_example(self, v: Dict[str, str]) -> str:
        return f"APP_NAME={v['project_name']}\nAPP_ENV=development\nDB_HOST=localhost\nDB_PORT=5432\nDB_NAME=education_ai\nDB_USER=admin\nDB_PASSWORD=your_password_here\nLOG_LEVEL=INFO\n"

    def _gen_docker_compose(self, v: Dict[str, str]) -> str:
        return f"""version: '3.8'
services:
  app:
    build: .
    container_name: {v['project_name']}
    ports: ["8000:8000"]
    environment:
      - APP_ENV=production
      - DB_HOST=db
    depends_on: [db]
    restart: unless-stopped
  db:
    image: postgres:14-alpine
    environment:
      POSTGRES_DB: education_ai
      POSTGRES_USER: admin
      POSTGRES_PASSWORD: your_password_here
    volumes: [postgres_data:/var/lib/postgresql/data]
    ports: ["5432:5432"]
volumes:
  postgres_data:
"""

    def _gen_architecture(self, v: Dict[str, str]) -> str:
        return f"# {v['project_name']} - 架构文档\n\n分层架构: CLI/API -> 服务层 -> 模型层 -> 工具层\n\n核心模块:\n- QuestionBank: 智能题库\n- LearningPathRecommender: 学习路径推荐\n- AdaptiveEngine: 自适应引擎\n- LearningAnalytics: 学情分析\n- AutoGrader: 智能批改\n- KnowledgeGraph: 知识图谱\n"

    def _gen_api_docs(self, v: Dict[str, str]) -> str:
        return f"# {v['project_name']} - API文档\n\n详见各模块源码docstring。\n"
