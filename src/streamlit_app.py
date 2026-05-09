"""
ML Interview Assistant - Streamlit Frontend
Streamlit前端界面
"""

import streamlit as st
import requests
import time

# 页面配置
st.set_page_config(
    page_title="ML Interview Assistant",
    page_icon="🤖",
    layout="wide"
)

# API地址
API_URL = "http://localhost:8000"


def init_session():
    """初始化会话状态"""
    if "current_question" not in st.session_state:
        st.session_state.current_question = None
    if "score" not in st.session_state:
        st.session_state.score = None
    if "feedback" not in st.session_state:
        st.session_state.feedback = None
    if "history" not in st.session_state:
        st.session_state.history = []


def get_topics():
    """获取面试类型"""
    try:
        response = requests.get(f"{API_URL}/api/topics", timeout=5)
        if response.status_code == 200:
            return response.json()
    except:
        pass
    return {
        "topics": [
            {"id": "machine_learning", "name": "机器学习"},
            {"id": "algorithm", "name": "算法"},
            {"id": "sql", "name": "SQL"},
            {"id": "deep_learning", "name": "深度学习"},
        ],
        "difficulties": [
            {"id": "easy", "name": "简单"},
            {"id": "medium", "name": "中等"},
            {"id": "hard", "name": "困难"},
        ]
    }


def get_question(topic: str, difficulty: str):
    """开始面试"""
    try:
        response = requests.post(
            f"{API_URL}/api/interview/start",
            json={"topic": topic, "difficulty": difficulty},
            timeout=5
        )
        if response.status_code == 200:
            return response.json()
    except:
        return None
    return None


def submit_answer(question_id: str, answer: str):
    """提交答案"""
    try:
        response = requests.post(
            f"{API_URL}/api/interview/answer",
            json={"question_id": question_id, "answer": answer},
            timeout=5
        )
        if response.status_code == 200:
            return response.json()
    except:
        return None
    return None


def main():
    """主函数"""
    init_session()
    
    # 标题
    st.title("🤖 ML Interview Assistant")
    st.markdown("**AI-Powered Interview Practice System**")
    
    # 侧边栏配置
    with st.sidebar:
        st.header("⚙️ 面试设置")
        
        topics = get_topics()
        
        topic = st.selectbox(
            "📚 面试类型",
            options=[t["id"] for t in topics["topics"]],
            format_func=lambda x: next((t["name"] for t in topics["topics"] if t["id"] == x), x)
        )
        
        difficulty = st.selectbox(
            "📊 难度等级",
            options=[d["id"] for d in topics["difficulties"]],
            format_func=lambda x: next((d["name"] for d in topics["difficulties"] if d["id"] == x), x)
        )
        
        if st.button("🎯 开始面试", use_container_width=True, type="primary"):
            with st.spinner("正在生成题目..."):
                question = get_question(topic, difficulty)
                if question:
                    st.session_state.current_question = question
                    st.session_state.score = None
                    st.session_state.feedback = None
                    st.rerun()
                else:
                    st.error("❌ 无法连接到API服务，请确保后端正在运行")
        
        st.divider()
        
        # 统计信息
        st.header("📈 统计")
        st.metric("已练习", len(st.session_state.history))
        if st.session_state.history:
            avg_score = sum(s["score"] for s in st.session_state.history) / len(st.session_state.history)
            st.metric("平均分", f"{avg_score:.1f}")
    
    # 主内容区
    if st.session_state.current_question:
        q = st.session_state.current_question
        
        # 题目卡片
        st.markdown("---")
        st.subheader("📌 面试题目")
        
        col1, col2 = st.columns([3, 1])
        with col1:
            st.info(q["question"])
        with col2:
            st.metric("难度", q["difficulty"].upper())
            st.metric("类型", q["topic"])
        
        # 提示
        with st.expander("💡 查看提示"):
            for i, hint in enumerate(q["hints"], 1):
                st.write(f"{i}. {hint}")
        
        # 答案输入
        st.markdown("---")
        st.subheader("💬 你的回答")
        
        user_answer = st.text_area(
            "请输入你的回答：",
            height=150,
            placeholder="在这里输入你的回答..."
        )
        
        col1, col2 = st.columns(2)
        with col1:
            submit_btn = st.button("📤 提交回答", use_container_width=True, type="primary")
        with col2:
            skip_btn = st.button("⏭️ 跳过此题", use_container_width=True)
        
        # 提交处理
        if submit_btn and user_answer:
            with st.spinner("正在评估..."):
                result = submit_answer(q["question_id"], user_answer)
                
                if result:
                    st.session_state.score = result["score"]
                    st.session_state.feedback = result
                    st.session_state.history.append({
                        "question": q["question"],
                        "score": result["score"]
                    })
                    st.rerun()
                else:
                    st.error("提交失败，请重试")
        
        if skip_btn:
            st.session_state.current_question = None
            st.rerun()
        
        # 显示评分结果
        if st.session_state.feedback:
            result = st.session_state.feedback
            
            st.markdown("---")
            st.subheader("📊 评估结果")
            
            # 分数显示
            score = result["score"]
            if score >= 80:
                st.success(f"✅ 得分：{score}/100")
            elif score >= 60:
                st.warning(f"👍 得分：{score}/100")
            else:
                st.error(f"💡 得分：{score}/100")
            
            # 反馈
            st.markdown(f"**📝 反馈：** {result['feedback']}")
            
            # 参考答案
            with st.expander("📖 参考答案", expanded=True):
                st.write(result["model_answer"])
            
            # 追问
            if result["follow_ups"]:
                with st.expander("🔄 可能的追问"):
                    for f in result["follow_ups"]:
                        st.write(f"- {f}")
            
            # 下一题
            st.markdown("---")
            if st.button("▶️ 下一题", use_container_width=True, type="primary"):
                st.session_state.current_question = None
                st.session_state.score = None
                st.session_state.feedback = None
                st.rerun()
    
    else:
        # 欢迎页面
        st.markdown("---")
        col1, col2, col3 = st.columns(3)
        
        with col1:
            st.metric("🤖 AI模拟", "GPT风格对话")
        with col2:
            st.metric("📚 题库丰富", "500+题目")
        with col3:
            st.metric("📊 智能评估", "多维分析")
        
        st.markdown("---")
        st.markdown("""
        ### 🎯 使用方法
        
        1. **选择面试类型** — 左侧边栏选择要练习的领域
        2. **设置难度** — 根据自己的水平选择难度
        3. **开始面试** — 点击"开始面试"获取题目
        4. **提交回答** — 输入你的答案并提交
        5. **查看反馈** — 获取AI评估和参考答案
        
        ### 📚 支持的面试类型
        
        - 🧠 机器学习
        - 💻 算法与数据结构
        - 🗄️ SQL
        - 🏗️ 系统设计
        - 🌐 全栈开发
        """)
        
        # 快速开始
        st.markdown("### 🚀 快速开始")
        st.info("👈 在左侧边栏选择面试类型和难度，然后点击「开始面试」")


if __name__ == "__main__":
    main()
