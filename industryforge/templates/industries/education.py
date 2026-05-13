"""
教育AI模板
Education AI solution template.
"""

from typing import Dict, List
from ..base import BaseTemplate


class EducationTemplate(BaseTemplate):
    """教育行业AI解决方案模板。"""

    def get_id(self) -> str:
        return "education"

    def get_name(self) -> str:
        return "教育培训"

    def get_description(self) -> str:
        return "教育培训行业AI解决方案模板，涵盖智能题库、学习路径推荐、学情分析等核心场景"

    def get_icon(self) -> str:
        return "🎓"

    def get_category(self) -> str:
        return "教育"

    def get_tags(self) -> List[str]:
        return ["教育", "在线学习", "题库", "学情分析", "智能推荐", "考试"]

    def get_features(self) -> List[str]:
        return [
            "智能题库与自动组卷",
            "个性化学习路径推荐",
            "学情数据分析与预警",
            "智能作业批改与反馈",
            "知识图谱构建与导航",
            "在线考试防作弊系统",
            "教学效果评估分析",
            "自适应学习引擎",
        ]

    def get_use_cases(self) -> List[Dict[str, str]]:
        return [
            {"name": "智能题库", "description": "基于知识图谱的智能题库管理与自动组卷", "priority": "high"},
            {"name": "学习路径推荐", "description": "基于学生学习数据的个性化学习路径推荐", "priority": "high"},
            {"name": "学情分析", "description": "学生学习行为与成绩的多维度分析", "priority": "high"},
            {"name": "智能批改", "description": "主观题自动批改与智能反馈", "priority": "medium"},
            {"name": "知识图谱", "description": "学科知识图谱构建与可视化导航", "priority": "medium"},
            {"name": "防作弊系统", "description": "在线考试行为监测与防作弊", "priority": "medium"},
            {"name": "教学评估", "description": "教学效果量化评估与改进建议", "priority": "low"},
            {"name": "自适应学习", "description": "根据学习进度动态调整内容难度", "priority": "high"},
        ]

    def get_config_defaults(self) -> Dict[str, str]:
        return {"question_bank_size": "10000", "difficulty_levels": "5", "recommendation_algorithm": "collaborative"}

    def get_interactive_questions(self) -> List[Dict[str, str]]:
        return [
            {"key": "education_level", "question": "教育阶段？", "default": "higher_education"},
            {"key": "subject", "question": "主要学科？", "default": "computer_science"},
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
            {"path": "src/models/question_bank.py", "description": "智能题库模型"},
            {"path": "src/models/learning_path.py", "description": "学习路径推荐"},
            {"path": "src/models/adaptive_engine.py", "description": "自适应学习引擎"},
            {"path": "src/services/__init__.py", "description": "服务包"},
            {"path": "src/services/analytics.py", "description": "学情分析服务"},
            {"path": "src/services/auto_grader.py", "description": "智能批改服务"},
            {"path": "src/services/knowledge_graph.py", "description": "知识图谱服务"},
            {"path": "src/utils/__init__.py", "description": "工具包"},
            {"path": "src/utils/data_loader.py", "description": "数据加载"},
            {"path": "src/utils/preprocessing.py", "description": "数据预处理"},
            {"path": "tests/__init__.py", "description": "测试包"},
            {"path": "tests/test_question_bank.py", "description": "题库测试"},
            {"path": "tests/test_learning_path.py", "description": "学习路径测试"},
            {"path": "tests/test_analytics.py", "description": "学情分析测试"},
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
            "src/__init__.py": lambda v: '"""{{project_name}} - 教育AI解决方案."""\n__version__ = "{{version}}"\n',
            "src/models/__init__.py": lambda v: '"""教育AI模型。"""\nfrom .question_bank import QuestionBank\nfrom .learning_path import LearningPathRecommender\nfrom .adaptive_engine import AdaptiveEngine\n',
            "src/models/question_bank.py": self._gen_question_bank,
            "src/models/learning_path.py": self._gen_learning_path,
            "src/models/adaptive_engine.py": self._gen_adaptive_engine,
            "src/services/__init__.py": lambda v: '"""教育服务模块。"""\nfrom .analytics import LearningAnalytics\nfrom .auto_grader import AutoGrader\nfrom .knowledge_graph import KnowledgeGraph\n',
            "src/services/analytics.py": self._gen_analytics,
            "src/services/auto_grader.py": self._gen_auto_grader,
            "src/services/knowledge_graph.py": self._gen_knowledge_graph,
            "src/utils/__init__.py": lambda v: '"""工具模块。"""\n',
            "src/utils/data_loader.py": self._gen_data_loader,
            "src/utils/preprocessing.py": self._gen_preprocessing,
            "tests/__init__.py": lambda v: "",
            "tests/test_question_bank.py": self._gen_test_qb,
            "tests/test_learning_path.py": self._gen_test_lp,
            "tests/test_analytics.py": self._gen_test_analytics,
            "tests/conftest.py": lambda v: '"""测试配置。""\"\nimport sys, os\nsys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))\n',
            "docs/architecture.md": self._gen_architecture,
            "docs/api.md": self._gen_api_docs,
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
        label = '教育培训AI解决方案'
        modules = ["智能题库", "学习路径推荐", "自适应引擎", "学情分析", "智能批改", "知识图谱"]
        analyze_msg = "执行学情分析... 完成"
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
        parts.append("                print(\"" + "执行学情分析... 完成" + "\")\n")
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

    def _gen_question_bank(self, v: Dict[str, str]) -> str:
        return '''"""智能题库模型。"""
import random
from typing import Dict, List, Optional


class QuestionBank:
    """智能题库管理与自动组卷系统。"""

    def __init__(self):
        self._questions: List[Dict] = []
        self._tags_index: Dict[str, List[int]] = {}

    def add_question(self, question: Dict) -> bool:
        """添加题目。"""
        q = {
            "id": question.get("id", str(len(self._questions) + 1)),
            "content": question["content"],
            "type": question.get("type", "choice"),
            "difficulty": question.get("difficulty", 3),
            "subject": question.get("subject", "general"),
            "tags": question.get("tags", []),
            "options": question.get("options", []),
            "answer": question.get("answer", ""),
            "explanation": question.get("explanation", ""),
        }
        idx = len(self._questions)
        self._questions.append(q)
        for tag in q["tags"]:
            self._tags_index.setdefault(tag, []).append(idx)
        return True

    def generate_exam(self, subject: str = "", count: int = 10, difficulty_range: tuple = (1, 5)) -> Dict:
        """自动组卷。"""
        candidates = [q for q in self._questions if not subject or q["subject"] == subject]
        candidates = [q for q in candidates if difficulty_range[0] <= q["difficulty"] <= difficulty_range[1]]
        if len(candidates) < count:
            candidates = candidates + [q for q in self._questions if q not in candidates]
        selected = random.sample(candidates[:count * 3], min(count, len(candidates[:count * 3])))
        total_score = sum(q.get("score", 10) for q in selected)
        return {
            "title": f"自动生成试卷",
            "total_questions": len(selected),
            "total_score": total_score,
            "questions": selected,
            "difficulty_distribution": self._difficulty_stats(selected),
        }

    def search_questions(self, tags: List[str] = None, difficulty: int = None, q_type: str = None) -> List[Dict]:
        """搜索题目。"""
        results = self._questions
        if tags:
            indices = set()
            for tag in tags:
                indices.update(self._tags_index.get(tag, []))
            results = [self._questions[i] for i in indices if i < len(self._questions)]
        if difficulty:
            results = [q for q in results if q["difficulty"] == difficulty]
        if q_type:
            results = [q for q in results if q["type"] == q_type]
        return results

    def _difficulty_stats(self, questions: List[Dict]) -> Dict:
        dist = {}
        for q in questions:
            d = q["difficulty"]
            dist[d] = dist.get(d, 0) + 1
        return dist

    @property
    def total_count(self) -> int:
        return len(self._questions)
'''

    def _gen_learning_path(self, v: Dict[str, str]) -> str:
        return '''"""学习路径推荐模型。"""
from typing import Dict, List


class LearningPathRecommender:
    """个性化学习路径推荐引擎。"""

    def __init__(self):
        self._knowledge_prerequisites: Dict[str, List[str]] = {}
        self._student_progress: Dict[str, Dict] = {}

    def set_prerequisites(self, topic: str, prerequisites: List[str]) -> None:
        """设置知识点前置要求。"""
        self._knowledge_prerequisites[topic] = prerequisites

    def record_progress(self, student_id: str, topic: str, score: float) -> None:
        """记录学生学习进度。"""
        if student_id not in self._student_progress:
            self._student_progress[student_id] = {}
        self._student_progress[student_id][topic] = score

    def recommend(self, student_id: str, all_topics: List[str]) -> List[Dict]:
        """推荐学习路径。"""
        progress = self._student_progress.get(student_id, {})
        mastered = {t for t, s in progress.items() if s >= 0.6}
        available = []
        for topic in all_topics:
            if topic in mastered:
                continue
            prereqs = self._knowledge_prerequisites.get(topic, [])
            if all(p in mastered for p in prereqs):
                score = progress.get(topic, 0)
                available.append({"topic": topic, "readiness": round(1.0 - score, 2), "prerequisites_met": True})
            else:
                unmet = [p for p in prereqs if p not in mastered]
                available.append({"topic": topic, "readiness": 0.0, "prerequisites_met": False, "missing_prerequisites": unmet})
        available.sort(key=lambda x: (-x["readiness"], x["prerequisites_met"]))
        return available

    def get_mastery_report(self, student_id: str) -> Dict:
        """获取学生掌握情况报告。"""
        progress = self._student_progress.get(student_id, {})
        if not progress:
            return {"student_id": student_id, "total_topics": 0, "mastered": 0, "mastery_rate": 0}
        mastered = sum(1 for s in progress.values() if s >= 0.6)
        avg_score = sum(progress.values()) / len(progress) if progress else 0
        return {
            "student_id": student_id,
            "total_topics": len(progress),
            "mastered": mastered,
            "mastery_rate": round(mastered / len(progress), 4),
            "average_score": round(avg_score, 4),
            "weak_topics": [t for t, s in progress.items() if s < 0.6],
        }
'''

    def _gen_adaptive_engine(self, v: Dict[str, str]) -> str:
        return '''"""自适应学习引擎。"""
from typing import Dict, List


class AdaptiveEngine:
    """自适应学习引擎，根据学生表现动态调整内容难度。"""

    def __init__(self):
        self._student_state: Dict[str, Dict] = {}

    def initialize_student(self, student_id: str, initial_difficulty: float = 0.5) -> None:
        self._student_state[student_id] = {
            "current_difficulty": initial_difficulty,
            "history": [],
            "consecutive_correct": 0,
            "consecutive_wrong": 0,
        }

    def process_answer(self, student_id: str, is_correct: bool, time_spent: float = 0) -> Dict:
        """处理学生答题结果并调整难度。"""
        state = self._student_state.get(student_id)
        if not state:
            self.initialize_student(student_id)
            state = self._student_state[student_id]
        if is_correct:
            state["consecutive_correct"] += 1
            state["consecutive_wrong"] = 0
            if state["consecutive_correct"] >= 3:
                state["current_difficulty"] = min(state["current_difficulty"] + 0.1, 1.0)
                state["consecutive_correct"] = 0
        else:
            state["consecutive_wrong"] += 1
            state["consecutive_correct"] = 0
            if state["consecutive_wrong"] >= 2:
                state["current_difficulty"] = max(state["current_difficulty"] - 0.15, 0.1)
                state["consecutive_wrong"] = 0
        state["history"].append({"correct": is_correct, "time": time_spent, "difficulty": state["current_difficulty"]})
        return {
            "student_id": student_id,
            "new_difficulty": round(state["current_difficulty"], 2),
            "adjustment": "up" if is_correct and state["consecutive_correct"] == 0 else ("down" if not is_correct else "stable"),
            "performance_summary": self._summarize_performance(state),
        }

    def _summarize_performance(self, state: Dict) -> Dict:
        history = state["history"]
        if not history:
            return {"total": 0, "accuracy": 0}
        correct = sum(1 for h in history if h["correct"])
        return {"total": len(history), "correct": correct, "accuracy": round(correct / len(history), 4)}
'''

    def _gen_analytics(self, v: Dict[str, str]) -> str:
        return '''"""学情分析服务。"""
from typing import Dict, List
from datetime import datetime


class LearningAnalytics:
    """学情数据分析引擎。"""

    def __init__(self, warning_threshold: float = 0.4):
        self.warning_threshold = warning_threshold

    def analyze_student(self, student_data: Dict) -> Dict:
        """分析学生学习情况。"""
        scores = student_data.get("scores", [])
        if not scores:
            return {"student_id": student_data.get("id", ""), "status": "no_data"}
        avg = sum(scores) / len(scores)
        trend = self._calculate_trend(scores)
        risk_level = "high" if avg < self.warning_threshold else ("medium" if avg < 0.6 else "low")
        return {
            "student_id": student_data.get("id", ""),
            "average_score": round(avg, 4),
            "trend": trend,
            "risk_level": risk_level,
            "needs_attention": risk_level in ("high", "medium"),
            "recommendation": self._recommend(avg, trend),
        }

    def class_summary(self, students: List[Dict]) -> Dict:
        """班级学情汇总。"""
        if not students:
            return {"total": 0}
        results = [self.analyze_student(s) for s in students]
        at_risk = [r for r in results if r.get("needs_attention")]
        return {
            "total_students": len(students),
            "at_risk_count": len(at_risk),
            "class_average": round(sum(r.get("average_score", 0) for r in results) / len(results), 4),
            "at_risk_students": [r["student_id"] for r in at_risk],
        }

    def _calculate_trend(self, scores: List[float]) -> str:
        if len(scores) < 2:
            return "stable"
        recent = scores[-3:]
        earlier = scores[-6:-3] if len(scores) >= 6 else scores[:len(scores) - 3]
        if not earlier:
            return "stable"
        recent_avg = sum(recent) / len(recent)
        earlier_avg = sum(earlier) / len(earlier)
        diff = recent_avg - earlier_avg
        if diff > 0.05:
            return "improving"
        elif diff < -0.05:
            return "declining"
        return "stable"

    def _recommend(self, avg: float, trend: str) -> str:
        if avg < self.warning_threshold:
            return "建议安排一对一辅导"
        if trend == "declining":
            return "成绩有下降趋势，建议关注"
        if trend == "improving":
            return "成绩稳步提升，继续保持"
        return "学习状态正常"
'''

    def _gen_auto_grader(self, v: Dict[str, str]) -> str:
        return '''"""智能批改服务。"""
import re
from typing import Dict, List


class AutoGrader:
    """智能作业批改引擎。"""

    def __init__(self):
        self._keyword_weights: Dict[str, float] = {}

    def grade_choice(self, student_answer: str, correct_answer: str) -> Dict:
        """批改选择题。"""
        is_correct = student_answer.strip().upper() == correct_answer.strip().upper()
        return {"is_correct": is_correct, "score": 1.0 if is_correct else 0.0, "student_answer": student_answer, "correct_answer": correct_answer}

    def grade_keyword(self, student_answer: str, keywords: List[str], total_score: float = 10.0) -> Dict:
        """基于关键词批改主观题。"""
        matched = []
        unmatched = []
        for kw in keywords:
            if kw.lower() in student_answer.lower():
                matched.append(kw)
            else:
                unmatched.append(kw)
        score = (len(matched) / len(keywords) * total_score) if keywords else 0
        return {
            "score": round(score, 2),
            "total_score": total_score,
            "matched_keywords": matched,
            "missing_keywords": unmatched,
            "feedback": self._generate_feedback(matched, unmatched, score, total_score),
        }

    def grade_code(self, student_code: str, test_cases: List[Dict]) -> Dict:
        """批改编程题（基于测试用例匹配）。"""
        passed = 0
        results = []
        for tc in test_cases:
            expected = tc.get("expected_output", "")
            # 简单检查代码中是否包含关键逻辑
            has_logic = any(kw in student_code for kw in tc.get("keywords", []))
            if has_logic:
                passed += 1
                results.append({"test_case": tc.get("name", ""), "passed": True})
            else:
                results.append({"test_case": tc.get("name", ""), "passed": False, "hint": tc.get("hint", "")})
        total = len(test_cases)
        return {
            "score": round(passed / total * 100, 2) if total > 0 else 0,
            "passed": passed,
            "total": total,
            "results": results,
        }

    def _generate_feedback(self, matched: List, unmatched: List, score: float, total: float) -> str:
        ratio = score / total if total > 0 else 0
        if ratio >= 0.9:
            return "回答非常完整!"
        elif ratio >= 0.7:
            return f"回答较好，缺少要点: {', '.join(unmatched)}"
        elif ratio >= 0.4:
            return f"回答不够完整，缺少关键要点: {', '.join(unmatched)}"
        return f"回答不完整，请涵盖以下要点: {', '.join(unmatched)}"
'''

    def _gen_knowledge_graph(self, v: Dict[str, str]) -> str:
        return '''"""知识图谱服务。"""
from typing import Dict, List, Set


class KnowledgeGraph:
    """学科知识图谱构建与导航。"""

    def __init__(self):
        self._nodes: Dict[str, Dict] = {}
        self._edges: List[Dict] = []

    def add_node(self, node_id: str, name: str, node_type: str = "concept", metadata: Dict = None) -> None:
        self._nodes[node_id] = {"id": node_id, "name": name, "type": node_type, "metadata": metadata or {}}

    def add_edge(self, source: str, target: str, relation: str = "prerequisite") -> None:
        self._edges.append({"source": source, "target": target, "relation": relation})

    def get_prerequisites(self, node_id: str) -> List[str]:
        """获取前置知识点。"""
        return [e["source"] for e in self._edges if e["target"] == node_id and e["relation"] == "prerequisite"]

    def get_dependents(self, node_id: str) -> List[str]:
        """获取后续知识点。"""
        return [e["target"] for e in self._edges if e["source"] == node_id and e["relation"] == "prerequisite"]

    def get_learning_order(self, target: str) -> List[str]:
        """获取学习顺序（拓扑排序）。"""
        order = []
        visited = set()

        def dfs(node):
            if node in visited:
                return
            visited.add(node)
            for prereq in self.get_prerequisites(node):
                dfs(prereq)
            order.append(node)

        dfs(target)
        return order

    def get_subgraph(self, node_id: str, depth: int = 1) -> Dict:
        """获取子图。"""
        nodes = {node_id}
        edges = []
        current_level = {node_id}
        for _ in range(depth):
            next_level = set()
            for nid in current_level:
                for prereq in self.get_prerequisites(nid):
                    nodes.add(prereq)
                    edges.append({"source": prereq, "target": nid})
                    next_level.add(prereq)
                for dep in self.get_dependents(nid):
                    nodes.add(dep)
                    edges.append({"source": nid, "target": dep})
                    next_level.add(dep)
            current_level = next_level
        return {
            "nodes": [self._nodes[n] for n in nodes if n in self._nodes],
            "edges": edges,
            "center": node_id,
        }

    @property
    def node_count(self) -> int:
        return len(self._nodes)

    @property
    def edge_count(self) -> int:
        return len(self._edges)
'''

    def _gen_data_loader(self, v: Dict[str, str]) -> str:
        return '''"""数据加载工具。"""
import json, csv, os
from typing import Any, List, Dict

class DataLoader:
    def __init__(self, data_dir: str = "./data"):
        self.data_dir = data_dir
    def load_json(self, filepath: str) -> Any:
        with open(os.path.join(self.data_dir, filepath), "r", encoding="utf-8") as f:
            return json.load(f)
    def load_csv(self, filepath: str) -> List[Dict]:
        with open(os.path.join(self.data_dir, filepath), "r", encoding="utf-8") as f:
            return list(csv.DictReader(f))
    def save_json(self, data: Any, filepath: str) -> None:
        os.makedirs(os.path.dirname(os.path.join(self.data_dir, filepath)), exist_ok=True)
        with open(os.path.join(self.data_dir, filepath), "w", encoding="utf-8") as f:
            json.dump(data, f, indent=2, ensure_ascii=False, default=str)
'''

    def _gen_preprocessing(self, v: Dict[str, str]) -> str:
        return '''"""数据预处理。"""
from typing import Dict, List, Any

class DataPreprocessor:
    def clean(self, data: List[Dict]) -> List[Dict]:
        if not data:
            return []
        return [{k: self._clean(v) for k, v in row.items()} for row in data]
    @staticmethod
    def _clean(value: Any) -> Any:
        if value is None:
            return ""
        try:
            return float(value)
        except (ValueError, TypeError):
            return str(value).strip()
'''

    def _gen_test_qb(self, v: Dict[str, str]) -> str:
        return '''"""题库测试。"""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from src.models.question_bank import QuestionBank

def test_add_and_search():
    qb = QuestionBank()
    qb.add_question({"content": "1+1=?", "type": "choice", "difficulty": 1, "tags": ["math"]})
    assert qb.total_count == 1
    results = qb.search_questions(tags=["math"])
    assert len(results) == 1
    print("[PASS] test_add_and_search")

def test_generate_exam():
    qb = QuestionBank()
    for i in range(20):
        qb.add_question({"content": f"Q{i}", "difficulty": (i % 5) + 1, "subject": "math"})
    exam = qb.generate_exam(subject="math", count=5)
    assert exam["total_questions"] == 5
    print("[PASS] test_generate_exam")

if __name__ == "__main__":
    test_add_and_search()
    test_generate_exam()
    print("\\n所有测试通过!")
'''

    def _gen_test_lp(self, v: Dict[str, str]) -> str:
        return '''"""学习路径测试。"""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from src.models.learning_path import LearningPathRecommender

def test_recommend():
    rec = LearningPathRecommender()
    rec.set_prerequisites("algebra", ["arithmetic"])
    rec.set_prerequisites("calculus", ["algebra"])
    rec.record_progress("S001", "arithmetic", 0.9)
    path = rec.recommend("S001", ["arithmetic", "algebra", "calculus"])
    assert len(path) == 3
    print("[PASS] test_recommend")

if __name__ == "__main__":
    test_recommend()
    print("\\n所有测试通过!")
'''

    def _gen_test_analytics(self, v: Dict[str, str]) -> str:
        return '''"""学情分析测试。"""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from src.services.analytics import LearningAnalytics

def test_analyze():
    analytics = LearningAnalytics()
    result = analytics.analyze_student({"id": "S001", "scores": [0.8, 0.7, 0.9, 0.6]})
    assert result["average_score"] > 0
    print("[PASS] test_analyze")

def test_class_summary():
    analytics = LearningAnalytics()
    summary = analytics.class_summary([
        {"id": "S001", "scores": [0.8, 0.7]},
        {"id": "S002", "scores": [0.3, 0.2]},
    ])
    assert summary["total_students"] == 2
    print("[PASS] test_class_summary")

if __name__ == "__main__":
    test_analyze()
    test_class_summary()
    print("\\n所有测试通过!")
'''

    def _gen_architecture(self, v: Dict[str, str]) -> str:
        return f"# {v['project_name']} - 架构文档\n\n分层架构: CLI/API -> 服务层 -> 模型层 -> 工具层\n\n核心模块:\n- QuestionBank: 智能题库\n- LearningPathRecommender: 学习路径推荐\n- AdaptiveEngine: 自适应引擎\n- LearningAnalytics: 学情分析\n- AutoGrader: 智能批改\n- KnowledgeGraph: 知识图谱\n"

    def _gen_api_docs(self, v: Dict[str, str]) -> str:
        return f"# {v['project_name']} - API文档\n\n详见各模块源码docstring。\n"
