"""
ML Interview Assistant - FastAPI Backend
FastAPI后端服务
"""

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import List, Optional
import uvicorn

from src.core.interviewer import AIInterviewer, QuestionBank, QuestionType, Difficulty

# 初始化FastAPI应用
app = FastAPI(
    title="ML Interview Assistant API",
    description="AI-Powered Interview Assistant",
    version="1.0.0"
)

# CORS配置
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# 全局变量
interviewer = AIInterviewer()
question_bank = QuestionBank()


# 请求/响应模型
class QuestionRequest(BaseModel):
    topic: Optional[str] = "machine_learning"
    difficulty: Optional[str] = "medium"
    count: Optional[int] = 10


class AnswerRequest(BaseModel):
    question_id: str
    answer: str


class InterviewResponse(BaseModel):
    question: str
    question_id: str
    difficulty: str
    topic: str
    hints: List[str]


class AnswerResponse(BaseModel):
    score: int
    feedback: str
    model_answer: str
    hints: List[str]
    follow_ups: List[str]


@app.get("/")
async def root():
    """根路径"""
    return {
        "message": "ML Interview Assistant API",
        "version": "1.0.0",
        "endpoints": {
            "questions": "/api/questions",
            "interview": "/api/interview/start",
            "answer": "/api/interview/answer",
            "report": "/api/interview/report",
            "health": "/health"
        }
    }


@app.get("/health")
async def health_check():
    """健康检查"""
    return {"status": "healthy"}


@app.post("/api/questions", response_model=List[dict])
async def get_questions(request: QuestionRequest):
    """获取面试题列表"""
    try:
        topic = QuestionType(request.topic) if request.topic else None
        difficulty = Difficulty(request.difficulty) if request.difficulty else None
        
        questions = question_bank.get_questions(
            question_type=topic,
            difficulty=difficulty,
            count=request.count
        )
        
        return [
            {
                "id": q.id,
                "question": q.question,
                "type": q.type.value,
                "difficulty": q.difficulty.value,
                "keywords": q.keywords
            }
            for q in questions
        ]
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.post("/api/interview/start", response_model=InterviewResponse)
async def start_interview(request: QuestionRequest):
    """开始面试"""
    try:
        topic = QuestionType(request.topic) if request.topic else QuestionType.MACHINE_LEARNING
        difficulty = Difficulty(request.difficulty) if request.difficulty else Difficulty.MEDIUM
        
        q = interviewer.start_interview(topic=topic, difficulty=difficulty)
        
        if not q:
            raise HTTPException(status_code=404, detail="No questions available")
        
        return InterviewResponse(
            question=q.question,
            question_id=q.id,
            difficulty=q.difficulty.value,
            topic=q.type.value,
            hints=q.hints
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.post("/api/interview/answer", response_model=AnswerResponse)
async def submit_answer(request: AnswerRequest):
    """提交回答"""
    try:
        result = interviewer.submit_answer(request.answer)
        
        if "error" in result:
            raise HTTPException(status_code=400, detail=result["error"])
        
        return AnswerResponse(
            score=result["score"],
            feedback=result["feedback"],
            model_answer=result["model_answer"],
            hints=result["hints"],
            follow_ups=result["follow_ups"]
        )
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.get("/api/interview/report")
async def get_report():
    """获取面试报告"""
    try:
        report = interviewer.get_performance_report()
        return report
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.get("/api/topics")
async def get_topics():
    """获取支持的面试类型"""
    return {
        "topics": [
            {"id": t.value, "name": t.name, "description": t.value}
            for t in QuestionType
        ],
        "difficulties": [
            {"id": d.value, "name": d.name}
            for d in Difficulty
        ]
    }


# 启动命令
if __name__ == "__main__":
    print("🚀 Starting ML Interview Assistant API...")
    print("📚 API Documentation: http://localhost:8000/docs")
    uvicorn.run(app, host="0.0.0.0", port=8000)
