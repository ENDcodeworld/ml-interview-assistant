"""
ML Interview Assistant - AI Interview Module
智能面试模块
"""

import random
from typing import List, Dict, Optional
from dataclasses import dataclass
from enum import Enum


class QuestionType(Enum):
    """面试题类型"""
    ALGORITHM = "algorithm"
    MACHINE_LEARNING = "machine_learning"
    DEEP_LEARNING = "deep_learning"
    SQL = "sql"
    SYSTEM_DESIGN = "system_design"
    BEHAVIORAL = "behavioral"


class Difficulty(Enum):
    """难度等级"""
    EASY = "easy"
    MEDIUM = "medium"
    HARD = "hard"


@dataclass
class Question:
    """面试题数据结构"""
    id: str
    type: QuestionType
    difficulty: Difficulty
    question: str
    answer: str
    hints: List[str]
    keywords: List[str]
    follow_ups: List[str]


class QuestionBank:
    """面试题库"""
    
    def __init__(self):
        self.questions: List[Question] = []
        self._load_questions()
    
    def _load_questions(self):
        """加载题库"""
        # 机器学习基础题
        ml_questions = [
            Question(
                id="ml_001",
                type=QuestionType.MACHINE_LEARNING,
                difficulty=Difficulty.EASY,
                question="什么是过拟合？如何避免过拟合？",
                answer="过拟合是模型在训练数据上表现很好，但在新数据上表现差的现象。避免方法：1) 增加数据量 2) 使用正则化(L1/L2) 3) Dropout 4) 交叉验证 5) 简化模型",
                hints=["从偏差-方差 tradeoff角度思考", "考虑数据增强"],
                keywords=["过拟合", "正则化", "Dropout", "交叉验证", "偏差方差"],
                follow_ups=["L1和L2正则化的区别是什么？", "Dropout的原理是什么？"]
            ),
            Question(
                id="ml_002",
                type=QuestionType.MACHINE_LEARNING,
                difficulty=Difficulty.MEDIUM,
                question="解释AUC-ROC曲线的含义",
                answer="AUC是ROC曲线下的面积，取值0-1。AUC=0.5表示随机猜测，AUC=1表示完美分类。AUC越大表示分类器效果越好。它表示随机抽取一个正例和一个负例，分类器正确排序的概率。",
                hints=["考虑所有正负例对", "与准确率的区别"],
                keywords=["AUC", "ROC", "分类阈值", "TPR", "FPR"],
                follow_ups=["如何绘制ROC曲线？", "AUC和准确率哪个更重要？"]
            ),
            Question(
                id="ml_003",
                type=QuestionType.MACHINE_LEARNING,
                difficulty=Difficulty.MEDIUM,
                question="LSTM和GRU的区别是什么？",
                answer="LSTM有3个门（遗忘门、输入门、输出门）和细胞状态。GRU有2个门（更新门、重置门），没有细胞状态。GRU参数量更少，训练更快；LSTM表达能力更强。",
                hints=["从门控机制角度对比", "考虑参数量"],
                keywords=["LSTM", "GRU", "门控", "细胞状态", "RNN"],
                follow_ups=["Transformer相比LSTM有什么优势？", "什么场景适合用LSTM？"]
            ),
            Question(
                id="ml_004",
                type=QuestionType.MACHINE_LEARNING,
                difficulty=Difficulty.EASY,
                question="K-Means聚类算法的优缺点？",
                answer="优点：1) 简单易实现 2) 收敛速度快 3) 可扩展性好。缺点：1) 需要预设K值 2) 对初始中心点敏感 3) 对异常值敏感 4) 只能发现球形簇。",
                hints=["考虑距离度量", "考虑异常值处理"],
                keywords=["K-Means", "聚类", "质心", "K值选择"],
                follow_ups=["如何选择K值？", "K-Means和DBSCAN的区别？"]
            ),
            Question(
                id="ml_005",
                type=QuestionType.MACHINE_LEARNING,
                difficulty=Difficulty.HARD,
                question="BN(Batch Normalization)的作用和原理？",
                answer="BN在每个batch上对特征进行标准化：减去均值、除以标准差。作用：1) 加速收敛 2) 缓解梯度消失 3) 允许更高学习率 4) 有轻微正则化效果。原理：通过可学习的γ和β参数恢复表达能力。",
                hints=["考虑Internal Covariate Shift", "考虑梯度流动"],
                keywords=["Batch Normalization", "标准化", "协变量偏移", "γβ参数"],
                follow_ups=["BN在训练和推理时的区别？", "LN和BN的区别？"]
            ),
        ]
        
        # 算法题
        algo_questions = [
            Question(
                id="algo_001",
                type=QuestionType.ALGORITHM,
                difficulty=Difficulty.EASY,
                question="两数之和（LeetCode 1）",
                answer="使用哈希表存储已遍历的数和其索引。遍历数组，对于每个数target-num，检查哈希表中是否存在。时间复杂度O(n)，空间复杂度O(n)。",
                hints=["考虑用字典", "一次遍历"],
                keywords=["哈希表", "字典", "时间复杂度"],
                follow_ups=["有没有空间复杂度O(1)的解法？", "扩展到三数之和？"]
            ),
            Question(
                id="algo_002",
                type=QuestionType.ALGORITHM,
                difficulty=Difficulty.MEDIUM,
                question="合并K个有序链表",
                answer="方法1：分治法，两两合并，时间复杂度O(NlogK)。方法2：最小堆，弹出最小节点。方法3：归并排序思想。",
                hints=["考虑堆的使用", "分治策略"],
                keywords=["堆", "分治", "链表", "归并"],
                follow_ups=["堆的时间复杂度是多少？", "如何优化空间复杂度？"]
            ),
        ]
        
        # SQL题
        sql_questions = [
            Question(
                id="sql_001",
                type=QuestionType.SQL,
                difficulty=Difficulty.EASY,
                question="如何找出每个部门工资最高的前3名员工？",
                answer="使用窗口函数ROW_NUMBER()或RANK()，按部门分区，按工资降序排列，然后筛选前3名。",
                hints=["窗口函数", "PARTITION BY"],
                keywords=["窗口函数", "ROW_NUMBER", "RANK", "PARTITION"],
                follow_ups=["ROW_NUMBER和RANK的区别？", "如何处理并列的情况？"]
            ),
        ]
        
        self.questions = ml_questions + algo_questions + sql_questions
    
    def get_questions(
        self, 
        question_type: Optional[QuestionType] = None,
        difficulty: Optional[Difficulty] = None,
        count: int = 10
    ) -> List[Question]:
        """获取面试题"""
        filtered = self.questions
        
        if question_type:
            filtered = [q for q in filtered if q.type == question_type]
        
        if difficulty:
            filtered = [q for q in filtered if q.difficulty == difficulty]
        
        random.shuffle(filtered)
        return filtered[:count]
    
    def search_questions(self, keyword: str) -> List[Question]:
        """搜索题目"""
        keyword = keyword.lower()
        return [
            q for q in self.questions
            if keyword in q.question.lower() or 
               keyword in q.answer.lower() or
               any(keyword in k.lower() for k in q.keywords)
        ]


class AIInterviewer:
    """AI面试官"""
    
    def __init__(self, model_name: str = "gpt-neo"):
        self.question_bank = QuestionBank()
        self.current_session: List[Dict] = []
        self.model_name = model_name
    
    def start_interview(
        self,
        topic: QuestionType = QuestionType.MACHINE_LEARNING,
        difficulty: Difficulty = Difficulty.MEDIUM
    ) -> Question:
        """开始面试"""
        questions = self.question_bank.get_questions(
            question_type=topic,
            difficulty=difficulty,
            count=1
        )
        
        if questions:
            q = questions[0]
            self.current_session = [{
                "role": "interviewer",
                "content": q.question,
                "question_id": q.id
            }]
            return q
        
        return None
    
    def submit_answer(self, answer: str) -> Dict:
        """提交答案并获取反馈"""
        if not self.current_session:
            return {"error": "No active interview session"}
        
        # 添加用户回答
        self.current_session.append({
            "role": "candidate",
            "content": answer
        })
        
        # 获取当前题目
        current_q = None
        for msg in reversed(self.current_session):
            if msg.get("question_id"):
                questions = self.question_bank.questions
                current_q = next((q for q in questions if q.id == msg["question_id"]), None)
                break
        
        if not current_q:
            return {"error": "Question not found"}
        
        # 简单的评分逻辑（实际可用LLM）
        score = self._evaluate_answer(answer, current_q)
        feedback = self._generate_feedback(score, current_q)
        
        return {
            "score": score,
            "feedback": feedback,
            "model_answer": current_q.answer,
            "hints": current_q.hints,
            "follow_ups": current_q.follow_ups
        }
    
    def _evaluate_answer(self, answer: str, question: Question) -> int:
        """评估回答质量"""
        answer_lower = answer.lower()
        
        # 检查关键词覆盖率
        keyword_hits = sum(1 for kw in question.keywords if kw.lower() in answer_lower)
        coverage = keyword_hits / len(question.keywords)
        
        # 简单评分
        score = int(min(100, coverage * 100 + len(answer) / 10))
        return score
    
    def _generate_feedback(self, score: int, question: Question) -> str:
        """生成反馈"""
        if score >= 80:
            return "✅ 回答得很好！涵盖了主要知识点。可以参考提供的参考答案进一步完善。"
        elif score >= 60:
            return "👍 回答基本正确，但可以更全面。建议补充：{}".format(
                "、".join(question.keywords[:3])
            )
        else:
            return "💡 回答不够完整。提示关键词：{}".format(
                "、".join(question.keywords[:5])
            )
    
    def get_performance_report(self) -> Dict:
        """获取面试表现报告"""
        total_questions = len([m for m in self.current_session if m.get("question_id")])
        
        return {
            "total_questions": total_questions,
            "session_length": len(self.current_session),
            "topic": self.current_session[0]["content"] if self.current_session else "",
            "status": "completed" if total_questions > 0 else "ongoing"
        }


# 示例使用
if __name__ == "__main__":
    # 初始化AI面试官
    interviewer = AIInterviewer()
    
    # 开始机器学习面试
    print("=" * 50)
    print("🤖 AI面试助手 - 机器学习面试")
    print("=" * 50)
    
    # 抽取一道题
    q = interviewer.start_interview(
        topic=QuestionType.MACHINE_LEARNING,
        difficulty=Difficulty.MEDIUM
    )
    
    if q:
        print(f"\n📌 题目：{q.question}")
        print(f"难度：{q.difficulty.value}")
        print(f"类型：{q.type.value}")
        
        # 模拟回答
        print("\n💬 请输入你的回答...")
        sample_answer = "过拟合是指模型在训练数据上表现过好，导致泛化能力下降。可以通过增加数据、正则化、Dropout等方法来避免。"
        
        result = interviewer.submit_answer(sample_answer)
        print(f"\n📊 得分：{result['score']}/100")
        print(f"📝 反馈：{result['feedback']}")
