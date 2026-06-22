-- 1. 圆桌讨论会话表
CREATE TABLE IF NOT EXISTS discussion (
    discussion_id TEXT PRIMARY KEY,
    topic TEXT NOT NULL,
    guest_count INTEGER NOT NULL,
    status TEXT NOT NULL DEFAULT 'created', -- created / running / finished
    create_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    final_summary TEXT
);

-- 2. 嘉宾/主持人表
CREATE TABLE IF NOT EXISTS guest (
    guest_id TEXT PRIMARY KEY,
    discussion_id TEXT NOT NULL,
    name TEXT NOT NULL,
    title TEXT NOT NULL,
    stance TEXT NOT NULL,
    color_tag TEXT NOT NULL,
    run_status TEXT NOT NULL DEFAULT 'idle', -- idle/ready/speaking
    think_snippet TEXT,
    FOREIGN KEY (discussion_id) REFERENCES discussion(discussion_id) ON DELETE CASCADE
);

-- 3. 对话记录表
CREATE TABLE IF NOT EXISTS dialogue (
    dialogue_id TEXT PRIMARY KEY,
    discussion_id TEXT NOT NULL,
    guest_id TEXT NOT NULL,
    content TEXT NOT NULL,
    speak_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (discussion_id) REFERENCES discussion(discussion_id) ON DELETE CASCADE,
    FOREIGN KEY (guest_id) REFERENCES guest(guest_id) ON DELETE CASCADE
);

-- 4. 共识分歧表
CREATE TABLE IF NOT EXISTS consensus_diverge (
    record_id TEXT PRIMARY KEY,
    discussion_id TEXT NOT NULL,
    type TEXT NOT NULL, -- consensus / diverge
    content TEXT NOT NULL,
    update_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (discussion_id) REFERENCES discussion(discussion_id) ON DELETE CASCADE
);

-- 预置5条样例讨论数据（作业硬性要求）
INSERT INTO discussion (discussion_id, topic, guest_count, status, final_summary) VALUES
('demo_001', 'AI工具会不会取代程序员', 4, 'finished', '综合嘉宾观点，AI是辅助工具，底层架构、需求决策仍依赖人类工程师，短期不存在完全替代可能'),
('demo_002', '校园外卖是否应该全面禁止', 5, 'running', NULL),
('demo_003', '大学生是否有必要学习原生前端', 4, 'created', NULL),
('demo_004', '远程办公对新人成长利弊分析', 4, 'finished', '远程办公提升效率但缺少线下师徒带教，建议混合办公模式平衡成长与效率'),
('demo_005', '开源项目商业化可行路径探讨', 5, 'created', NULL);