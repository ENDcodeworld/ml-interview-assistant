"""
ML Interview Assistant - Tests
测试用例
"""

import pytest
import sys
import os

# 添加src目录到path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))

from src.core.interviewer import (
    QuestionBank, 
    AIInterviewer, 
    QuestionType, 
    Difficulty
)


class TestQuestionBank:
    """题库测试"""
    
    def test_load_questions(self):
        """测试题库加载"""
        bank = QuestionBank()
        assert len(bank.questions) > 0
    
    def test_get_questions_by_type(self):
        """测试按类型获取题目"""
        bank = QuestionBank()
        ml_questions = bank.get_questions(
            question_type=QuestionType.MACHINE_LEARNING,
            count=10
        )
        assert all(q.type == QuestionType.MACHINE_LEARNING for q in ml_questions)
    
    def test_get_questions_by_difficulty(self):
        """测试按难度获取题目"""
        bank = QuestionBank()
        easy_questions = bank.get_questions(
            difficulty=Difficulty.EASY,
            count=10
        )
        assert all(q.difficulty == Difficulty.EASY for q in easy_questions)
    
    def test_search_questions(self):
        """测试题目搜索"""
        bank = QuestionBank()
        results = bank.search_questions("过拟合")
        assert len(results) > 0
        assert any("过拟合" in q.question for q in results)


class TestAIInterviewer:
    """AI面试官测试"""
    
    def test_start_interview(self):
        """测试开始面试"""
        interviewer = AIInterviewer()
        question = interviewer.start_interview(
            topic=QuestionType.MACHINE_LEARNING,
            difficulty=Difficulty.MEDIUM
        )
        assert question is not None
        assert question.type == QuestionType.MACHINE_LEARNING
        assert question.difficulty == Difficulty.MEDIUM
    
    def test_submit_answer(self):
        """测试提交答案"""
        interviewer = AIInterviewer()
        interviewer.start_interview()
        
        # 提交答案
        result = interviewer.submit_answer(
            "过拟合是指模型在训练数据上表现过好。可以通过正则化、Dropout等方法避免。"
        )
        
        assert "score" in result
        assert "feedback" in result
        assert 0 <= result["score"] <= 100
    
    def test_get_performance_report(self):
        """测试获取表现报告"""
        interviewer = AIInterviewer()
        interviewer.start_interview()
        interviewer.submit_answer("测试回答")
        
        report = interviewer.get_performance_report()
        assert "total_questions" in report
        assert report["total_questions"] >= 0


class TestQuestionModel:
    """题目模型测试"""
    
    def test_question_creation(self):
        """测试题目创建"""
        from src.core.interviewer import Question
        
        q = Question(
            id="test_001",
            type=QuestionType.ALGORITHM,
            difficulty=Difficulty.HARD,
            question="测试问题",
            answer="测试答案",
            hints=["提示1"],
            keywords=["关键词"],
            follow_ups=["追问1"]
        )
        
        assert q.id == "test_001"
        assert q.type == QuestionType.ALGORITHM
        assert q.difficulty == Difficulty.HARD


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
