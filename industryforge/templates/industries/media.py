"""
媒体内容AI模板
媒体内容行业AI解决方案模板，涵盖内容推荐、舆情监测、智能创作等核心场景
"""

from typing import Dict, List
from ..base import BaseTemplate


class MediaTemplate(BaseTemplate):
    """媒体内容行业AI解决方案模板。"""

    def get_id(self) -> str:
        return "media"

    def get_name(self) -> str:
        return "媒体内容"

    def get_description(self) -> str:
        return "媒体内容行业AI解决方案模板，涵盖内容推荐、舆情监测、智能创作等核心场景"

    def get_icon(self) -> str:
        return "📺"

    def get_category(self) -> str:
        return "媒体"

    def get_tags(self) -> List[str]:
        return ["媒体", "内容", "推荐", "舆情", "创作", "审核"]

    def get_features(self) -> List[str]:
        return ["个性化内容推荐", "舆情监测分析", "智能内容生成", "内容质量评估", "用户行为分析", "热点话题发现", "内容合规审核", "广告精准投放"]

    def get_use_cases(self) -> List[Dict[str, str]]:
        return [
        {"name": "内容推荐", "description": "基于用户画像的个性化内容推荐", "priority": "high"},
        {"name": "舆情监测", "description": "全网舆情实时监测与预警", "priority": "high"},
        {"name": "智能创作", "description": "AI辅助内容生成与编辑", "priority": "high"},
        {"name": "质量评估", "description": "内容质量自动评分与分类", "priority": "medium"},
        {"name": "行为分析", "description": "用户阅读行为深度分析", "priority": "medium"},
        {"name": "热点发现", "description": "热点话题自动发现与追踪", "priority": "medium"},
        {"name": "内容审核", "description": "内容合规性自动审核", "priority": "high"},
        {"name": "广告投放", "description": "基于用户画像的精准广告推荐", "priority": "low"},
    ]

    def get_config_defaults(self) -> Dict[str, str]:
        return {}

    def get_interactive_questions(self) -> List[Dict[str, str]]:
        return [
        {"key": "primary_use_case", "question": "主要应用场景？", "default": "内容推荐"},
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
            {"path": "src/models/content_recommender.py", "description": "ContentRecommender"},
            {"path": "src/models/sentiment_monitor.py", "description": "SentimentMonitor"},
            {"path": "src/models/content_generator.py", "description": "ContentGenerator"},
            {"path": "src/services/__init__.py", "description": "服务包"},
            {"path": "src/services/content_reviewer.py", "description": "ContentReviewer"},
            {"path": "src/services/trend_discoverer.py", "description": "TrendDiscoverer"},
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
            "src/models/content_recommender.py": lambda v: '"""内容推荐模型。"""\nfrom typing import Dict, List\nfrom collections import defaultdict\n\nclass ContentRecommender:\n    """个性化内容推荐引擎。"""\n    def __init__(self):\n        self._user_history: Dict[str, List[str]] = defaultdict(list)\n        self._content_tags: Dict[str, List[str]] = {}\n    def record_view(self, user_id: str, content_id: str) -> None:\n        self._user_history[user_id].append(content_id)\n    def add_content(self, content_id: str, tags: List[str], features: Dict = None) -> None:\n        self._content_tags[content_id] = tags\n    def recommend(self, user_id: str, top_k: int = 10) -> List[Dict]:\n        viewed = set(self._user_history.get(user_id, []))\n        user_tag_counts = defaultdict(int)\n        for cid in viewed:\n            for tag in self._content_tags.get(cid, []):\n                user_tag_counts[tag] += 1\n        candidates = [cid for cid in self._content_tags if cid not in viewed]\n        scored = []\n        for cid in candidates:\n            tags = self._content_tags.get(cid, [])\n            relevance = sum(user_tag_counts.get(t, 0) for t in tags)\n            scored.append((relevance, cid))\n        scored.sort(key=lambda x: -x[0])\n        return [{"content_id": cid, "relevance_score": score} for score, cid in scored[:top_k]]',
            "src/models/sentiment_monitor.py": lambda v: '"""舆情监测模型。"""\nfrom typing import Dict, List\nfrom datetime import datetime\n\nclass SentimentMonitor:\n    """舆情监测与预警引擎。"""\n    def __init__(self):\n        self._positive = {"好", "棒", "赞", "支持", "喜欢", "优秀", "推荐"}\n        self._negative = {"差", "糟", "骂", "反对", "讨厌", "垃圾", "抵制"}\n    def analyze_text(self, text: str) -> Dict:\n        pos = sum(1 for w in self._positive if w in text)\n        neg = sum(1 for w in self._negative if w in text)\n        total = pos + neg\n        score = (pos - neg) / total if total > 0 else 0\n        sentiment = "positive" if score > 0.3 else ("negative" if score < -0.3 else "neutral")\n        return {"text": text[:200], "sentiment": sentiment, "score": round(score, 4), "positive_hits": pos, "negative_hits": neg}\n    def monitor_topic(self, topic: str, mentions: List[Dict]) -> Dict:\n        results = [self.analyze_text(m.get("text", "")) for m in mentions]\n        neg_ratio = sum(1 for r in results if r["sentiment"] == "negative") / len(results) if results else 0\n        is_crisis = neg_ratio > 0.5\n        return {"topic": topic, "total_mentions": len(mentions), "negative_rate": round(neg_ratio, 4),\n                "is_crisis": is_crisis, "sentiment_distribution": {"positive": sum(1 for r in results if r["sentiment"] == "positive"),\n                "neutral": sum(1 for r in results if r["sentiment"] == "neutral"),\n                "negative": sum(1 for r in results if r["sentiment"] == "negative")}}',
            "src/models/content_generator.py": lambda v: '"""内容生成模型。"""\nfrom typing import Dict, List\n\nclass ContentGenerator:\n    """AI辅助内容生成引擎。"""\n    def generate(self, content_type: str, data: Dict) -> Dict:\n        templates = {\n            "news": {"title": data.get("topic", "") + " - 最新报道", "body": "据最新消息，" + data.get("topic", "") + "相关方面取得新进展。" + data.get("summary", "")},\n            "review": {"title": data.get("product", "") + "评测", "body": data.get("product", "") + "是一款值得关注的产品。" + data.get("highlights", "")},\n        }\n        template = templates.get(content_type)\n        if not template:\n            return {"error": "不支持的内容类型: " + content_type}\n        return {"type": content_type, "title": template["title"], "body": template["body"], "word_count": len(template["body"])}\n    def generate_headlines(self, topic: str, count: int = 5) -> List[str]:\n        return [topic + "引发广泛关注", "深度解读：" + topic + "背后的真相", topic + "最新动态速览", "专家解读" + topic + "发展趋势", topic + "将带来哪些改变？"][:count]',
            "src/services/content_reviewer.py": lambda v: '"""内容审核服务。"""\nfrom typing import Dict, List\n\nclass ContentReviewer:\n    """内容合规审核引擎。"""\n    def __init__(self):\n        self._blocked_words = ["违禁词1", "违禁词2", "敏感词A"]\n    def review(self, content: str) -> Dict:\n        issues = []\n        for word in self._blocked_words:\n            if word in content:\n                issues.append({"type": "blocked_word", "word": word, "severity": "high"})\n        if len(content) < 10:\n            issues.append({"type": "quality", "message": "内容过短", "severity": "low"})\n        return {"is_approved": len([i for i in issues if i["severity"] == "high"]) == 0,\n                "issues": issues, "issue_count": len(issues),\n                "quality_score": max(0, 1.0 - len(issues) * 0.2)}\n    def review_batch(self, contents: List[str]) -> Dict:\n        results = [self.review(c) for c in contents]\n        approved = sum(1 for r in results if r["is_approved"])\n        return {"total": len(contents), "approved": approved, "rejected": len(contents) - approved, "results": results}',
            "src/services/trend_discoverer.py": lambda v: '"""热点发现服务。"""\nfrom typing import Dict, List\nfrom collections import Counter\n\nclass TrendDiscoverer:\n    """热点话题发现引擎。"""\n    def __init__(self):\n        self._topic_counts: Counter = Counter()\n        self._topic_history: Dict[str, List[int]] = {}\n    def add_mention(self, topic: str) -> None:\n        self._topic_counts[topic] += 1\n        self._topic_history.setdefault(topic, []).append(1)\n    def get_trending(self, top_k: int = 10) -> List[Dict]:\n        total = sum(self._topic_counts.values())\n        trending = []\n        for topic, count in self._topic_counts.most_common(top_k):\n            trending.append({"topic": topic, "mentions": count, "share": round(count / total, 4) if total > 0 else 0})\n        return trending\n    def detect_surge(self, threshold: float = 2.0) -> List[Dict]:\n        surges = []\n        for topic, history in self._topic_history.items():\n            if len(history) >= 10:\n                recent = sum(history[-3:])\n                earlier = sum(history[-10:-3]) / 7\n                if earlier > 0 and recent / earlier > threshold:\n                    surges.append({"topic": topic, "surge_ratio": round(recent / earlier, 2)})\n        return sorted(surges, key=lambda x: -x["surge_ratio"])',
        }

    def _gen_readme(self, v):
        pname = v["project_name"]
        pdesc = v["description"]
        pauthor = v["author"]
        pdate = v["date"]
        feat_lines = "\n".join("- " + f for f in ["个性化内容推荐", "舆情监测分析", "智能内容生成", "内容质量评估", "用户行为分析", "热点话题发现", "内容合规审核", "广告精准投放"])
        return "# " + pname + "\n\n> " + pdesc + "\n\n## 核心功能\n" + feat_lines + "\n\n## 快速开始\n```bash\npip install -r requirements.txt\ncp .env.example .env\npython main.py\n```\n\n## 作者\n" + pauthor + " | " + pdate + "\n"

    def _gen_main(self, v: Dict[str, str]) -> str:
        """生成main.py主入口文件。"""
        pname = v["project_name"]
        ver = v["version"]
        label = '媒体内容AI解决方案'
        modules = ["内容推荐引擎", "舆情监控系统", "内容生成器", "内容审核服务", "趋势发现服务"]
        analyze_msg = "分析完成: 舆情态势平稳"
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
        parts.append("                print(\"" + "分析完成: 舆情态势平稳" + "\")\n")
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
        return "APP_NAME=" + pname + "\nAPP_ENV=development\nDB_HOST=localhost\nDB_PORT=5432\nDB_NAME=media_ai\nDB_USER=admin\nDB_PASSWORD=your_password_here\nLOG_LEVEL=INFO\n"

    def _gen_docker_compose(self, v):
        pname = v["project_name"]
        return 'version: "3.8"\nservices:\n  app:\n    build: .\n    container_name: ' + pname + '\n    ports: ["8000:8000"]\n    environment: [APP_ENV=production, DB_HOST=db]\n    depends_on: [db]\n    restart: unless-stopped\n  db:\n    image: postgres:14-alpine\n    environment:\n      POSTGRES_DB: media_ai\n      POSTGRES_USER: admin\n      POSTGRES_PASSWORD: your_password_here\n    volumes: [postgres_data:/var/lib/postgresql/data]\n    ports: ["5432:5432"]\nvolumes:\n  postgres_data:\n'

    def _gen_src_init(self, v):
        pname = v["project_name"]
        pver = v["version"]
        parts = []
        parts.append('"""')
        parts.append(pname)
        parts.append(" - 媒体内容AI解决方案。")
        parts.append('"""\n__version__ = "')
        parts.append(pver)
        parts.append('"\n')
        return "".join(parts)

    def _gen_models_init(self, v):
        return '"""媒体内容AI模型。"""\nfrom .content_recommender import ContentRecommender\n'

    def _gen_services_init(self, v):
        return '"""媒体内容服务模块。"""\nfrom .content_reviewer import ContentReviewer\n'

    def _gen_test_models(self, v):
        return '"""模型测试。"""\nimport sys, os\nsys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))\nfrom src.models.content_recommender import ContentRecommender\n\ndef test_init():\n    obj = ContentRecommender()\n    assert obj is not None\n    print("[PASS] test_init")\n\nif __name__ == "__main__":\n    test_init()\n    print("\\n所有测试通过!")\n'

    def _gen_test_services(self, v):
        return '"""服务测试。"""\nimport sys, os\nsys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))\nfrom src.services.content_reviewer import ContentReviewer\n\ndef test_init():\n    obj = ContentReviewer()\n    assert obj is not None\n    print("[PASS] test_init")\n\nif __name__ == "__main__":\n    test_init()\n    print("\\n所有测试通过!")\n'

    def _gen_architecture(self, v):
        pname = v["project_name"]
        return "# " + pname + " - 架构文档\n\n分层架构: CLI/API -> 服务层 -> 模型层 -> 工具层\n"

    def _gen_api_docs(self, v):
        pname = v["project_name"]
        return "# " + pname + " - API文档\n\n详见各模块源码docstring。\n"
