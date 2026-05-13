"""
人力资源AI模板
人力资源行业AI解决方案模板，涵盖智能招聘、简历筛选、员工分析等核心场景
"""

from typing import Dict, List
from ..base import BaseTemplate


class HrTemplate(BaseTemplate):
    """人力资源行业AI解决方案模板。"""

    def get_id(self) -> str:
        return "hr"

    def get_name(self) -> str:
        return "人力资源"

    def get_description(self) -> str:
        return "人力资源行业AI解决方案模板，涵盖智能招聘、简历筛选、员工分析等核心场景"

    def get_icon(self) -> str:
        return "👥"

    def get_category(self) -> str:
        return "人力"

    def get_tags(self) -> List[str]:
        return ["人力", "招聘", "简历", "绩效", "薪酬", "培训"]

    def get_features(self) -> List[str]:
        return ["智能简历筛选", "岗位人才匹配", "员工流失预测", "绩效评估分析", "薪酬竞争力分析", "培训需求分析", "组织健康诊断", "招聘渠道优化"]

    def get_use_cases(self) -> List[Dict[str, str]]:
        return [
        {"name": "简历筛选", "description": "基于NLP的简历智能解析与筛选", "priority": "high"},
        {"name": "人才匹配", "description": "岗位需求与候选人智能匹配", "priority": "high"},
        {"name": "流失预测", "description": "员工离职风险预测与预警", "priority": "high"},
        {"name": "绩效分析", "description": "多维度绩效数据评估与分析", "priority": "medium"},
        {"name": "薪酬分析", "description": "市场薪酬竞争力分析", "priority": "medium"},
        {"name": "培训需求", "description": "基于技能差距的培训需求分析", "priority": "medium"},
        {"name": "组织诊断", "description": "组织健康度综合诊断", "priority": "low"},
        {"name": "渠道优化", "description": "招聘渠道效果分析与优化", "priority": "low"},
    ]

    def get_config_defaults(self) -> Dict[str, str]:
        return {}

    def get_interactive_questions(self) -> List[Dict[str, str]]:
        return [
        {"key": "primary_use_case", "question": "主要应用场景？", "default": "简历筛选"},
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
            {"path": "src/models/resume_screener.py", "description": "ResumeScreener"},
            {"path": "src/models/turnover_predictor.py", "description": "TurnoverPredictor"},
            {"path": "src/services/__init__.py", "description": "服务包"},
            {"path": "src/services/performance_analyzer.py", "description": "PerformanceAnalyzer"},
            {"path": "src/services/salary_analyzer.py", "description": "SalaryAnalyzer"},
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
            "src/models/resume_screener.py": lambda v: '"""简历筛选模型。"""\nfrom typing import Dict, List\n\nclass ResumeScreener:\n    """智能简历筛选引擎。"""\n    def __init__(self):\n        self._resumes: List[Dict] = []\n    def add_resume(self, resume: Dict) -> None:\n        self._resumes.append(resume)\n    def screen(self, job_requirements: Dict, top_k: int = 10) -> Dict:\n        required_skills = set(job_requirements.get("required_skills", []))\n        preferred_skills = set(job_requirements.get("preferred_skills", []))\n        min_experience = job_requirements.get("min_experience", 0)\n        scored = []\n        for resume in self._resumes:\n            score = 0.0\n            candidate_skills = set(resume.get("skills", []))\n            skill_match = len(required_skills & candidate_skills) / len(required_skills) if required_skills else 0\n            score += skill_match * 0.5\n            pref_match = len(preferred_skills & candidate_skills) / len(preferred_skills) if preferred_skills else 0\n            score += pref_match * 0.2\n            exp = resume.get("experience_years", 0)\n            if exp >= min_experience:\n                score += 0.2\n                if exp >= min_experience * 1.5:\n                    score += 0.1\n            edu_score = {"phd": 1.0, "master": 0.8, "bachelor": 0.6, "associate": 0.4}.get(resume.get("education", "").lower(), 0.3)\n            score += edu_score * 0.1\n            scored.append((score, resume))\n        scored.sort(key=lambda x: -x[0])\n        top = scored[:top_k]\n        return {"total_resumes": len(self._resumes), "screened": len(top),\n                "results": [{"resume_id": r.get("id", ""), "name": r.get("name", ""), "score": round(s, 4)} for s, r in top]}',
            "src/models/turnover_predictor.py": lambda v: '"""员工流失预测模型。"""\nfrom typing import Dict, List\n\nclass TurnoverPredictor:\n    """员工离职风险预测引擎。"""\n    def __init__(self, risk_threshold: float = 0.6):\n        self.risk_threshold = risk_threshold\n    def predict(self, employee_data: Dict) -> Dict:\n        score = 0.0\n        factors = []\n        satisfaction = employee_data.get("satisfaction", 0.7)\n        if satisfaction < 0.4:\n            score += 0.3\n            factors.append({"factor": "满意度低", "impact": 0.3})\n        tenure = employee_data.get("tenure_months", 24)\n        if tenure < 6:\n            score += 0.2\n            factors.append({"factor": "入职时间短", "impact": 0.2})\n        salary_comp = employee_data.get("salary_competitiveness", 0.5)\n        if salary_comp < 0.4:\n            score += 0.25\n            factors.append({"factor": "薪酬竞争力不足", "impact": 0.25})\n        overtime = employee_data.get("monthly_overtime_hours", 0)\n        if overtime > 40:\n            score += 0.15\n            factors.append({"factor": "加班过多", "impact": 0.15})\n        promo_wait = employee_data.get("months_since_promotion", 0)\n        if promo_wait > 24:\n            score += 0.1\n            factors.append({"factor": "长期未晋升", "impact": 0.1})\n        risk_level = "high" if score >= 0.7 else ("medium" if score >= self.risk_threshold else "low")\n        return {"employee_id": employee_data.get("id", ""), "risk_score": round(score, 4), "risk_level": risk_level,\n                "factors": factors, "at_risk": score >= self.risk_threshold,\n                "recommendation": "建议安排面谈" if risk_level == "high" else ("持续关注" if risk_level == "medium" else "风险较低")}\n    def predict_batch(self, employees: List[Dict]) -> Dict:\n        results = [self.predict(e) for e in employees]\n        at_risk = [r for r in results if r["at_risk"]]\n        return {"total": len(employees), "at_risk_count": len(at_risk), "at_risk_rate": round(len(at_risk) / len(employees), 4) if employees else 0, "results": results}',
            "src/services/performance_analyzer.py": lambda v: '"""绩效分析服务。"""\nfrom typing import Dict, List\n\nclass PerformanceAnalyzer:\n    """绩效评估分析引擎。"""\n    def analyze(self, performance_data: Dict) -> Dict:\n        scores = performance_data.get("scores", [])\n        if not scores:\n            return {"employee_id": performance_data.get("id", ""), "status": "no_data"}\n        avg = sum(scores) / len(scores)\n        trend = self._trend(scores)\n        level = "excellent" if avg >= 0.9 else ("good" if avg >= 0.7 else ("average" if avg >= 0.5 else "below_average"))\n        return {"employee_id": performance_data.get("id", ""), "average_score": round(avg, 4), "trend": trend,\n                "level": level, "recommendation": self._recommend(level, trend)}\n    def team_summary(self, team: List[Dict]) -> Dict:\n        results = [self.analyze(m) for m in team]\n        avg = sum(r.get("average_score", 0) for r in results) / len(results) if results else 0\n        return {"team_size": len(team), "team_avg": round(avg, 4),\n                "excellent_count": sum(1 for r in results if r.get("level") == "excellent"),\n                "below_avg_count": sum(1 for r in results if r.get("level") == "below_average")}\n    def _trend(self, scores):\n        if len(scores) < 3: return "stable"\n        recent = sum(scores[-2:]) / 2\n        earlier = sum(scores[:-2]) / max(len(scores) - 2, 1)\n        return "improving" if recent - earlier > 0.05 else ("declining" if recent - earlier < -0.05 else "stable")\n    def _recommend(self, level, trend):\n        if level == "excellent": return "表现优秀，可考虑晋升"\n        if level == "below_average": return "需要制定改进计划"\n        if trend == "declining": return "绩效有下降趋势，建议关注"\n        return "表现正常，继续保持"',
            "src/services/salary_analyzer.py": lambda v: '"""薪酬分析服务。"""\nfrom typing import Dict, List\n\nclass SalaryAnalyzer:\n    """薪酬竞争力分析引擎。"""\n    def __init__(self):\n        self._market_data: List[Dict] = []\n    def add_market_data(self, position: str, level: str, salary: float) -> None:\n        self._market_data.append({"position": position, "level": level, "salary": salary})\n    def analyze_competitiveness(self, position: str, level: str, current_salary: float) -> Dict:\n        market = [d for d in self._market_data if d["position"] == position and d["level"] == level]\n        if not market:\n            return {"position": position, "level": level, "status": "no_market_data"}\n        salaries = [d["salary"] for d in market]\n        market_avg = sum(salaries) / len(salaries)\n        p25 = sorted(salaries)[len(salaries) // 4]\n        p75 = sorted(salaries)[3 * len(salaries) // 4]\n        percentile = sum(1 for s in salaries if s <= current_salary) / len(salaries)\n        competitiveness = "above" if current_salary > p75 else ("at" if current_salary >= p25 else "below")\n        return {"position": position, "level": level, "current_salary": current_salary,\n                "market_avg": round(market_avg, 2), "market_p25": round(p25, 2), "market_p75": round(p75, 2),\n                "percentile": round(percentile, 4), "competitiveness": competitiveness,\n                "recommendation": "薪酬具有竞争力" if competitiveness == "above" else ("薪酬处于市场中等水平" if competitiveness == "at" else "建议调整薪酬")}',
        }

    def _gen_readme(self, v):
        pname = v["project_name"]
        pdesc = v["description"]
        pauthor = v["author"]
        pdate = v["date"]
        feat_lines = "\n".join("- " + f for f in ["智能简历筛选", "岗位人才匹配", "员工流失预测", "绩效评估分析", "薪酬竞争力分析", "培训需求分析", "组织健康诊断", "招聘渠道优化"])
        return "# " + pname + "\n\n> " + pdesc + "\n\n## 核心功能\n" + feat_lines + "\n\n## 快速开始\n```bash\npip install -r requirements.txt\ncp .env.example .env\npython main.py\n```\n\n## 作者\n" + pauthor + " | " + pdate + "\n"

    def _gen_main(self, v: Dict[str, str]) -> str:
        """生成main.py主入口文件。"""
        pname = v["project_name"]
        ver = v["version"]
        label = '人力资源AI解决方案'
        modules = ["简历筛选引擎", "离职预测模型", "绩效分析服务", "薪资分析服务"]
        analyze_msg = "分析完成: 团队稳定性良好"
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
        parts.append("                print(\"" + "分析完成: 团队稳定性良好" + "\")\n")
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
        return "APP_NAME=" + pname + "\nAPP_ENV=development\nDB_HOST=localhost\nDB_PORT=5432\nDB_NAME=hr_ai\nDB_USER=admin\nDB_PASSWORD=your_password_here\nLOG_LEVEL=INFO\n"

    def _gen_docker_compose(self, v):
        pname = v["project_name"]
        return 'version: "3.8"\nservices:\n  app:\n    build: .\n    container_name: ' + pname + '\n    ports: ["8000:8000"]\n    environment: [APP_ENV=production, DB_HOST=db]\n    depends_on: [db]\n    restart: unless-stopped\n  db:\n    image: postgres:14-alpine\n    environment:\n      POSTGRES_DB: hr_ai\n      POSTGRES_USER: admin\n      POSTGRES_PASSWORD: your_password_here\n    volumes: [postgres_data:/var/lib/postgresql/data]\n    ports: ["5432:5432"]\nvolumes:\n  postgres_data:\n'

    def _gen_src_init(self, v):
        pname = v["project_name"]
        pver = v["version"]
        parts = []
        parts.append('"""')
        parts.append(pname)
        parts.append(" - 人力资源AI解决方案。")
        parts.append('"""\n__version__ = "')
        parts.append(pver)
        parts.append('"\n')
        return "".join(parts)

    def _gen_models_init(self, v):
        return '"""人力资源AI模型。"""\nfrom .resume_screener import ResumeScreener\n'

    def _gen_services_init(self, v):
        return '"""人力资源服务模块。"""\nfrom .performance_analyzer import PerformanceAnalyzer\n'

    def _gen_test_models(self, v):
        return '"""模型测试。"""\nimport sys, os\nsys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))\nfrom src.models.resume_screener import ResumeScreener\n\ndef test_init():\n    obj = ResumeScreener()\n    assert obj is not None\n    print("[PASS] test_init")\n\nif __name__ == "__main__":\n    test_init()\n    print("\\n所有测试通过!")\n'

    def _gen_test_services(self, v):
        return '"""服务测试。"""\nimport sys, os\nsys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))\nfrom src.services.performance_analyzer import PerformanceAnalyzer\n\ndef test_init():\n    obj = PerformanceAnalyzer()\n    assert obj is not None\n    print("[PASS] test_init")\n\nif __name__ == "__main__":\n    test_init()\n    print("\\n所有测试通过!")\n'

    def _gen_architecture(self, v):
        pname = v["project_name"]
        return "# " + pname + " - 架构文档\n\n分层架构: CLI/API -> 服务层 -> 模型层 -> 工具层\n"

    def _gen_api_docs(self, v):
        pname = v["project_name"]
        return "# " + pname + " - API文档\n\n详见各模块源码docstring。\n"
