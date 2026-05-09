/**
 * ML Interview Assistant - React Frontend
 * React前端组件
 */

import React, { useState, useEffect } from 'react';

// API配置
const API_BASE = process.env.REACT_APP_API_URL || 'http://localhost:8000';

// 面试类型选项
const TOPICS = [
  { id: 'machine_learning', name: '🧠 机器学习', color: '#22c55e' },
  { id: 'algorithm', name: '💻 算法', color: '#3b82f6' },
  { id: 'sql', name: '🗄️ SQL', color: '#a855f7' },
  { id: 'deep_learning', name: '🧬 深度学习', color: '#ec4899' },
  { id: 'system_design', name: '🏗️ 系统设计', color: '#f59e0b' },
];

// 难度选项
const DIFFICULTIES = [
  { id: 'easy', name: '简单', color: '#22c55e' },
  { id: 'medium', name: '中等', color: '#f59e0b' },
  { id: 'hard', name: '困难', color: '#ef4444' },
];

// 评分显示组件
const ScoreDisplay = ({ score }) => {
  const getScoreColor = (s) => {
    if (s >= 80) return '#22c55e';
    if (s >= 60) return '#f59e0b';
    return '#ef4444';
  };

  const getScoreLabel = (s) => {
    if (s >= 80) return '✅ 优秀';
    if (s >= 60) return '👍 良好';
    if (s >= 40) return '💪 继续努力';
    return '💡 需要改进';
  };

  return (
    <div className="score-display" style={{ textAlign: 'center', margin: '20px 0' }}>
      <div style={{
        fontSize: '64px',
        fontWeight: 'bold',
        color: getScoreColor(score)
      }}>
        {score}
      </div>
      <div style={{ fontSize: '24px', marginTop: '10px' }}>
        {getScoreLabel(score)}
      </div>
      <div style={{ color: '#666', marginTop: '5px' }}>/ 100 分</div>
    </div>
  );
};

// 面试卡片组件
const QuestionCard = ({ question, onSubmit, onSkip, disabled }) => {
  const [answer, setAnswer] = useState('');

  const handleSubmit = () => {
    if (answer.trim()) {
      onSubmit(answer);
    }
  };

  return (
    <div className="question-card">
      <div className="question-header">
        <span className="topic-tag" style={{ background: TOPICS.find(t => t.id === question.topic)?.color }}>
          {TOPICS.find(t => t.id === question.topic)?.name}
        </span>
        <span className="difficulty-tag" style={{ 
          background: DIFFICULTIES.find(d => d.id === question.difficulty)?.color 
        }}>
          {DIFFICULTIES.find(d => d.id === question.difficulty)?.name}
        </span>
      </div>
      
      <div className="question-content">
        <h2>{question.question}</h2>
      </div>

      <div className="hints-section">
        <details>
          <summary>💡 查看提示</summary>
          <ul>
            {question.hints.map((hint, i) => (
              <li key={i}>{hint}</li>
            ))}
          </ul>
        </details>
      </div>

      <div className="answer-section">
        <textarea
          value={answer}
          onChange={(e) => setAnswer(e.target.value)}
          placeholder="请输入你的回答..."
          disabled={disabled}
        />
      </div>

      <div className="action-buttons">
        <button 
          onClick={handleSubmit} 
          disabled={disabled || !answer.trim()}
          className="submit-btn"
        >
          提交回答
        </button>
        <button 
          onClick={onSkip} 
          disabled={disabled}
          className="skip-btn"
        >
          跳过此题
        </button>
      </div>
    </div>
  );
};

// 结果卡片组件
const ResultCard = ({ result, onNext }) => {
  return (
    <div className="result-card">
      <ScoreDisplay score={result.score} />
      
      <div className="feedback-section">
        <h3>📝 AI反馈</h3>
        <p>{result.feedback}</p>
      </div>

      <details className="model-answer">
        <summary>📖 参考答案</summary>
        <div className="answer-content">
          {result.model_answer}
        </div>
      </details>

      {result.follow_ups && result.follow_ups.length > 0 && (
        <details className="follow-ups">
          <summary>🔄 可能的追问</summary>
          <ul>
            {result.follow_ups.map((f, i) => (
              <li key={i}>{f}</li>
            ))}
          </ul>
        </details>
      )}

      <button onClick={onNext} className="next-btn">
        ▶️ 下一题
      </button>
    </div>
  );
};

// 主应用组件
const InterviewApp = () => {
  const [topic, setTopic] = useState('machine_learning');
  const [difficulty, setDifficulty] = useState('medium');
  const [question, setQuestion] = useState(null);
  const [result, setResult] = useState(null);
  const [loading, setLoading] = useState(false);
  const [history, setHistory] = useState([]);

  // 开始面试
  const startInterview = async () => {
    setLoading(true);
    try {
      const response = await fetch(`${API_BASE}/api/interview/start`, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ topic, difficulty }),
      });
      
      if (response.ok) {
        const data = await response.json();
        setQuestion(data);
        setResult(null);
      }
    } catch (error) {
      console.error('Error:', error);
    }
    setLoading(false);
  };

  // 提交答案
  const submitAnswer = async (answer) => {
    setLoading(true);
    try {
      const response = await fetch(`${API_BASE}/api/interview/answer`, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ 
          question_id: question.question_id, 
          answer 
        }),
      });
      
      if (response.ok) {
        const data = await response.json();
        setResult(data);
        setHistory([...history, { question: question.question, score: data.score }]);
      }
    } catch (error) {
      console.error('Error:', error);
    }
    setLoading(false);
  };

  // 下一题
  const nextQuestion = () => {
    setQuestion(null);
    setResult(null);
    startInterview();
  };

  return (
    <div className="app-container">
      <header className="app-header">
        <h1>🤖 ML Interview Assistant</h1>
        <p>AI-Powered Interview Practice System</p>
      </header>

      <main className="app-main">
        <aside className="sidebar">
          <div className="settings">
            <h3>⚙️ 面试设置</h3>
            
            <label>
              <span>📚 面试类型</span>
              <select 
                value={topic} 
                onChange={(e) => setTopic(e.target.value)}
                disabled={loading}
              >
                {TOPICS.map(t => (
                  <option key={t.id} value={t.id}>{t.name}</option>
                ))}
              </select>
            </label>

            <label>
              <span>📊 难度等级</span>
              <select 
                value={difficulty} 
                onChange={(e) => setDifficulty(e.target.value)}
                disabled={loading}
              >
                {DIFFICULTIES.map(d => (
                  <option key={d.id} value={d.id}>{d.name}</option>
                ))}
              </select>
            </label>

            <button 
              onClick={startInterview}
              disabled={loading}
              className="start-btn"
            >
              🎯 开始面试
            </button>
          </div>

          <div className="stats">
            <h3>📈 练习统计</h3>
            <div className="stat-item">
              <span>已练习</span>
              <strong>{history.length}</strong>
            </div>
            {history.length > 0 && (
              <div className="stat-item">
                <span>平均分</span>
                <strong>
                  {(history.reduce((a, b) => a + b.score, 0) / history.length).toFixed(1)}
                </strong>
              </div>
            )}
          </div>
        </aside>

        <section className="content">
          {loading && <div className="loading">加载中...</div>}
          
          {!question && !result && !loading && (
            <div className="welcome">
              <h2>👋 欢迎使用面试助手</h2>
              <p>选择面试类型和难度，开始练习吧！</p>
            </div>
          )}

          {question && !result && (
            <QuestionCard 
              question={question}
              onSubmit={submitAnswer}
              onSkip={nextQuestion}
              disabled={loading}
            />
          )}

          {result && (
            <ResultCard 
              result={result}
              onNext={nextQuestion}
            />
          )}
        </section>
      </main>
    </div>
  );
};

export default InterviewApp;
