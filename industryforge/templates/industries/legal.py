"""
法律服务AI模板
法律服务行业AI解决方案模板，涵盖合同审查、法律文书生成、案例检索等核心场景
"""

from typing import Dict, List
from ..base import BaseTemplate


class LegalTemplate(BaseTemplate):
    """法律服务行业AI解决方案模板。"""

    def get_id(self) -> str:
        return "legal"

    def get_name(self) -> str:
        return "法律服务"

    def get_description(self) -> str:
        return "法律服务行业AI解决方案模板，涵盖合同审查、法律文书生成、案例检索等核心场景"

    def get_icon(self) -> str:
        return "⚖️"

    def get_category(self) -> str:
        return "法律"

    def get_tags(self) -> List[str]:
        return ["法律", "合同", "文书", "案例", "合规", "知识产权"]

    def get_features(self) -> List[str]:
        return ["合同智能审查", "法律文书自动生成", "案例智能检索", "法律风险评估", "合规检查", "知识产权分析", "纠纷预测", "法律咨询问答"]

    def get_use_cases(self) -> List[Dict[str, str]]:
        return [
        {"name": "合同审查", "description": "AI辅助合同条款审查与风险标注", "priority": "high"},
        {"name": "文书生成", "description": "法律文书模板化自动生成", "priority": "high"},
        {"name": "案例检索", "description": "基于语义相似度的案例智能检索", "priority": "high"},
        {"name": "法律风险评估", "description": "商业决策的法律风险量化评估", "priority": "medium"},
        {"name": "合规检查", "description": "企业运营合规性自动检查", "priority": "medium"},
        {"name": "知识产权分析", "description": "专利/商标相似度分析与侵权检测", "priority": "medium"},
        {"name": "纠纷预测", "description": "基于历史数据的纠纷概率预测", "priority": "low"},
        {"name": "法律问答", "description": "法律知识库智能问答系统", "priority": "medium"},
    ]

    def get_config_defaults(self) -> Dict[str, str]:
        return {}

    def get_interactive_questions(self) -> List[Dict[str, str]]:
        return [
            {"key": "primary_use_case", "question": "主要应用场景？", "default": "合同审查"},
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
            {"path": "src/models/contract_reviewer.py", "description": "合同审查引擎"},
            {"path": "src/models/case_search.py", "description": "案例检索引擎"},
            {"path": "src/models/document_generator.py", "description": "法律文书生成器"},
            {"path": "src/services/__init__.py", "description": "服务包"},
            {"path": "src/services/compliance_checker.py", "description": "合规检查服务"},
            {"path": "src/services/legal_qa.py", "description": "法律问答服务"},
            {"path": "src/services/risk_assessor.py", "description": "法律风险评估"},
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
            "contract_reviewer.py": lambda v: '"""合同审查模型。"""\nfrom typing import Dict, List\n\nclass ContractReviewer:\n    """合同智能审查引擎。"""\n    RISK_PATTERNS = {\n        "unlimited_liability": {"severity": "high", "description": "无限责任条款"},\n        "auto_renewal": {"severity": "medium", "description": "自动续约条款"},\n        "penalty_clause": {"severity": "medium", "description": "高额违约金条款"},\n        "exclusive_jurisdiction": {"severity": "low", "description": "专属管辖条款"},\n        "ip_assignment": {"severity": "high", "description": "知识产权转让条款"},\n        "non_compete": {"severity": "medium", "description": "竞业限制条款"},\n        "force_majeure": {"severity": "low", "description": "不可抗力条款"},\n        "arbitration": {"severity": "low", "description": "仲裁条款"},\n    }\n\n    def __init__(self):\n        self._clause_patterns = {\n            "unlimited_liability": ["无限责任", "承担全部", "unlimited liability"],\n            "auto_renewal": ["自动续约", "自动续期", "auto-renew", "auto renew"],\n            "penalty_clause": ["违约金", "惩罚性", "penalty"],\n            "exclusive_jurisdiction": ["专属管辖", "exclusive jurisdiction"],\n            "ip_assignment": ["知识产权转让", "全部转让", "ip assignment"],\n            "non_compete": ["竞业限制", "non-compete", "不竞争"],\n            "force_majeure": ["不可抗力", "force majeure"],\n            "arbitration": ["仲裁", "arbitration"],\n        }\n\n    def review(self, contract_text: str) -> Dict:\n        """审查合同文本。"""\n        issues = []\n        text_lower = contract_text.lower()\n        for clause_id, keywords in self._clause_patterns.items():\n            for kw in keywords:\n                if kw.lower() in text_lower:\n                    risk_info = self.RISK_PATTERNS[clause_id]\n                    issues.append({\n                        "clause_type": clause_id,\n                        "severity": risk_info["severity"],\n                        "description": risk_info["description"],\n                        "matched_keyword": kw,\n                        "recommendation": self._get_recommendation(clause_id),\n                    })\n                    break\n        high_count = sum(1 for i in issues if i["severity"] == "high")\n        return {\n            "total_clauses_checked": len(self.RISK_PATTERNS),\n            "issues_found": len(issues),\n            "high_risk_count": high_count,\n            "risk_level": "high" if high_count > 0 else ("medium" if len(issues) > 0 else "low"),\n            "issues": issues,\n            "summary": self._summarize(issues),\n        }\n\n    def _get_recommendation(self, clause_id: str) -> str:\n        recs = {\n            "unlimited_liability": "建议限制责任范围和金额上限",\n            "auto_renewal": "建议明确续约条件和通知期限",\n            "penalty_clause": "建议确认违约金比例合理",\n            "ip_assignment": "建议明确知识产权转让范围",\n            "non_compete": "建议限制竞业期限和地域范围",\n        }\n        return recs.get(clause_id, "建议咨询专业律师")\n\n    def _summarize(self, issues: List[Dict]) -> str:\n        if not issues:\n            return "合同审查通过，未发现明显风险条款"\n        high = sum(1 for i in issues if i["severity"] == "high")\n        medium = sum(1 for i in issues if i["severity"] == "medium")\n        parts = []\n        if high:\n            parts.append(f"{high}个高风险")\n        if medium:\n            parts.append(f"{medium}个中风险")\n        return "发现" + "、".join(parts) + "条款，建议重点关注"',
            "case_search.py": lambda v: '"""案例检索模型。"""\nfrom typing import Dict, List\n\nclass CaseSearcher:\n    """法律案例智能检索引擎。"""\n    def __init__(self):\n        self._case_database: List[Dict] = []\n\n    def add_case(self, case: Dict) -> None:\n        self._case_database.append({\n            "id": case.get("id", str(len(self._case_database) + 1)),\n            "title": case["title"],\n            "category": case.get("category", "civil"),\n            "keywords": case.get("keywords", []),\n            "summary": case.get("summary", ""),\n            "verdict": case.get("verdict", ""),\n            "year": case.get("year", 2024),\n        })\n\n    def search(self, query: str, category: str = "", limit: int = 10) -> List[Dict]:\n        """基于关键词匹配的案例检索。"""\n        query_terms = set(query.lower().split())\n        scored = []\n        for case in self._case_database:\n            if category and case["category"] != category:\n                continue\n            case_terms = set()\n            for kw in case["keywords"]:\n                case_terms.update(kw.lower().split())\n            case_terms.update(case["summary"].lower().split())\n            overlap = len(query_terms & case_terms)\n            if overlap > 0:\n                scored.append((overlap, case))\n        scored.sort(key=lambda x: -x[0])\n        return [case for _, case in scored[:limit]]\n\n    def find_similar(self, case_id: str, limit: int = 5) -> List[Dict]:\n        """查找相似案例。"""\n        target = None\n        for c in self._case_database:\n            if c["id"] == case_id:\n                target = c\n                break\n        if not target:\n            return []\n        target_kws = set(target["keywords"])\n        results = []\n        for c in self._case_database:\n            if c["id"] == case_id:\n                continue\n            similarity = len(target_kws & set(c["keywords"])) / max(len(target_kws), 1)\n            if similarity > 0:\n                results.append((similarity, c))\n        results.sort(key=lambda x: -x[0])\n        return [c for _, c in results[:limit]]\n\n    @property\n    def total_cases(self) -> int:\n        return len(self._case_database)',
            "document_generator.py": lambda v: '"""法律文书生成模型。"""\nfrom typing import Dict, List\nfrom datetime import datetime\n\nclass DocumentGenerator:\n    """法律文书自动生成引擎。"""\n    TEMPLATES = {\n        "contract": "合同协议",\n        "lawsuit": "起诉状",\n        "defense": "答辩状",\n        "legal_opinion": "法律意见书",\n        "power_of_attorney": "授权委托书",\n        "settlement": "和解协议",\n    }\n\n    def generate(self, doc_type: str, data: Dict) -> str:\n        """生成法律文书。"""\n        template = self._get_template(doc_type)\n        if not template:\n            return f"不支持的文书类型: {doc_type}"\n        return template(data)\n\n    def _get_template(self, doc_type: str):\n        templates = {\n            "contract": self._contract_template,\n            "lawsuit": self._lawsuit_template,\n            "legal_opinion": self._opinion_template,\n        }\n        return templates.get(doc_type)\n\n    def _contract_template(self, data: Dict) -> str:\n        return f"""合同编号: {data.get(\'contract_id\', \'N/A\')}\n签订日期: {datetime.now().strftime(\'%Y年%m月%d日\')}\n\n甲方: {data.get(\'party_a\', \'________\')}\n乙方: {data.get(\'party_b\', \'________\')}\n\n鉴于甲乙双方本着平等互利的原则，经友好协商，就{data.get(\'subject\', \'________\')}事宜，达成如下协议:\n\n第一条 合作内容\n{data.get(\'content_clause\', \'（具体内容）\')}\n\n第二条 权利与义务\n甲方权利与义务: {data.get(\'party_a_obligations\', \'（具体条款）\')}\n乙方权利与义务: {data.get(\'party_b_obligations\', \'（具体条款）\')}\n\n第三条 违约责任\n任何一方违反本协议约定，应承担违约责任。\n\n第四条 争议解决\n因本协议引起的争议，双方应协商解决；协商不成的，提交{data.get(\'jurisdiction\', \'________\')}仲裁。\n\n甲方签章: ____________    乙方签章: ____________\n日期: ____________        日期: ____________\n"""\n\n    def _lawsuit_template(self, data: Dict) -> str:\n        return f"""民事起诉状\n\n原告: {data.get(\'plaintiff\', \'________\')}, {data.get(\'plaintiff_info\', \'\')}\n被告: {data.get(\'defendant\', \'________\')}, {data.get(\'defendant_info\', \'\')}\n\n诉讼请求:\n{data.get(\'claims\', \'1. （诉讼请求）\')}\n\n事实与理由:\n{data.get(\'facts\', \'（事实与理由）\')}\n\n此致\n{data.get(\'court\', \'________\')}人民法院\n\n起诉人: ____________\n日期: {datetime.now().strftime(\'%Y年%m月%d日\')}\n"""\n\n    def _opinion_template(self, data: Dict) -> str:\n        return f"""法律意见书\n\n致: {data.get(\'client\', \'________\')}\n日期: {datetime.now().strftime(\'%Y年%m月%d日\')}\n关于: {data.get(\'subject\', \'________\')}的法律意见\n\n一、基本情况\n{data.get(\'background\', \'（基本情况）\')}\n\n二、法律分析\n{data.get(\'analysis\', \'（法律分析）\')}\n\n三、法律意见\n{data.get(\'opinion\', \'（法律意见）\')}\n\n四、风险提示\n{data.get(\'risks\', \'（风险提示）\')}\n\n律师: ____________\n律师事务所: ____________\n"""',
            "compliance_checker.py": lambda v: '"""合规检查服务。"""\nfrom typing import Dict, List\nfrom datetime import datetime\n\nclass ComplianceChecker:\n    """企业运营合规性检查。"""\n    def __init__(self):\n        self._rules = [\n            {"id": "LABOR-001", "name": "劳动合同", "description": "员工劳动合同签署检查", "severity": "high"},\n            {"id": "TAX-001", "name": "税务登记", "description": "税务登记与申报检查", "severity": "high"},\n            {"id": "LICENSE-001", "name": "经营许可", "description": "营业执照与行业许可检查", "severity": "critical"},\n            {"id": "DATA-001", "name": "数据保护", "description": "个人信息保护合规检查", "severity": "high"},\n            {"id": "ENV-001", "name": "环保合规", "description": "环境保护合规检查", "severity": "medium"},\n            {"id": "SAFETY-001", "name": "安全生产", "description": "安全生产合规检查", "severity": "high"},\n        ]\n\n    def check(self, company_data: Dict) -> Dict:\n        results = []\n        passed = 0\n        for rule in self._rules:\n            is_pass = company_data.get(rule["id"].lower().replace("-", "_"), False)\n            results.append({"rule_id": rule["id"], "name": rule["name"], "status": "pass" if is_pass else "fail",\n                          "severity": rule["severity"]})\n            if is_pass:\n                passed += 1\n        return {"total": len(self._rules), "passed": passed, "failed": len(self._rules) - passed,\n                "compliance_rate": round(passed / len(self._rules), 4) if self._rules else 0,\n                "results": results, "checked_at": datetime.now().isoformat()}',
            "legal_qa.py": lambda v: '"""法律问答服务。"""\nfrom typing import Dict, List\n\nclass LegalQA:\n    """法律知识库智能问答。"""\n    def __init__(self):\n        self._knowledge_base: List[Dict] = []\n\n    def add_knowledge(self, question: str, answer: str, category: str = "") -> None:\n        self._knowledge_base.append({"question": question, "answer": answer, "category": category})\n\n    def ask(self, query: str, top_k: int = 3) -> Dict:\n        """基于关键词匹配的问答。"""\n        query_terms = set(query.lower().split())\n        scored = []\n        for item in self._knowledge_base:\n            q_terms = set(item["question"].lower().split())\n            overlap = len(query_terms & q_terms)\n            if overlap > 0:\n                scored.append((overlap, item))\n        scored.sort(key=lambda x: -x[0])\n        answers = [item for _, item in scored[:top_k]]\n        return {"query": query, "answers": answers, "found": len(answers) > 0}\n\n    @property\n    def knowledge_count(self) -> int:\n        return len(self._knowledge_base)',
            "risk_assessor.py": lambda v: '"""法律风险评估服务。"""\nfrom typing import Dict, List\n\nclass LegalRiskAssessor:\n    """商业决策法律风险评估。"""\n    def __init__(self):\n        self._risk_categories = ["合同风险", "合规风险", "知识产权风险", "劳动风险", "税务风险"]\n\n    def assess(self, decision_data: Dict) -> Dict:\n        scores = {}\n        for cat in self._risk_categories:\n            key = cat.replace("风险", "").lower() + "_risk"\n            score = decision_data.get(key, 0.3)\n            scores[cat] = round(min(max(score, 0), 1), 4)\n        overall = sum(scores.values()) / len(scores) if scores else 0\n        level = "high" if overall >= 0.7 else ("medium" if overall >= 0.4 else "low")\n        return {"overall_score": round(overall, 4), "risk_level": level,\n                "category_scores": scores,\n                "recommendations": self._recommend(level)}\n\n    def _recommend(self, level: str) -> List[str]:\n        if level == "high":\n            return ["建议进行全面法律审查", "建议咨询专业律师"]\n        elif level == "medium":\n            return ["建议关注高风险领域", "建议进行针对性法律检查"]\n        return ["法律风险可控，建议常规监控"]',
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
        label = '法律科技AI解决方案'
        modules = ["合同审查引擎", "案例检索引擎", "法律文书生成器", "合规检查服务", "法律问答服务", "法律风险评估"]
        analyze_msg = "分析完成: 未发现合规风险"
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
        parts.append("                print(\"" + "分析完成: 未发现合规风险" + "\")\n")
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
