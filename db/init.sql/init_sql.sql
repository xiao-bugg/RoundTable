PRAGMA foreign_keys = ON;

BEGIN TRANSACTION;

CREATE TABLE discussion (
    discussion_id TEXT PRIMARY KEY,
    title TEXT NOT NULL,
    topic TEXT NOT NULL,
    status TEXT NOT NULL CHECK(status IN ('active','closed','archived')),
    created_at TEXT NOT NULL,
    updated_at TEXT NOT NULL,
    summary TEXT
);

CREATE TABLE participant (
    participant_id TEXT PRIMARY KEY,
    discussion_id TEXT NOT NULL,
    name TEXT NOT NULL,
    role TEXT NOT NULL CHECK(role IN ('host','guest')),
    joined_at TEXT NOT NULL,
    is_active INTEGER NOT NULL CHECK(is_active IN (0,1)),
    profile TEXT,
    FOREIGN KEY(discussion_id) REFERENCES discussion(discussion_id) ON DELETE CASCADE
);

CREATE TABLE utterance (
    utterance_id TEXT PRIMARY KEY,
    discussion_id TEXT NOT NULL,
    participant_id TEXT NOT NULL,
    sequence INTEGER NOT NULL,
    content TEXT NOT NULL,
    content_type TEXT NOT NULL CHECK(content_type IN ('text','audio','note')),
    sentiment TEXT NOT NULL CHECK(sentiment IN ('neutral','positive','negative')),
    created_at TEXT NOT NULL,
    is_question INTEGER NOT NULL CHECK(is_question IN (0,1)),
    FOREIGN KEY(discussion_id) REFERENCES discussion(discussion_id) ON DELETE CASCADE,
    FOREIGN KEY(participant_id) REFERENCES participant(participant_id) ON DELETE CASCADE
);

CREATE TABLE consensus (
    consensus_id TEXT PRIMARY KEY,
    discussion_id TEXT NOT NULL,
    source_utterance_id TEXT NOT NULL,
    summary TEXT NOT NULL,
    consensus_level TEXT NOT NULL CHECK(consensus_level IN ('strong','moderate','tentative')),
    agreed_by_count INTEGER NOT NULL CHECK(agreed_by_count >= 0),
    created_at TEXT NOT NULL,
    updated_at TEXT NOT NULL,
    FOREIGN KEY(discussion_id) REFERENCES discussion(discussion_id) ON DELETE CASCADE,
    FOREIGN KEY(source_utterance_id) REFERENCES utterance(utterance_id) ON DELETE NO ACTION
);

CREATE TABLE divergence (
    divergence_id TEXT PRIMARY KEY,
    discussion_id TEXT NOT NULL,
    source_utterance_id TEXT NOT NULL,
    issue_topic TEXT NOT NULL,
    description TEXT NOT NULL,
    divergence_type TEXT NOT NULL CHECK(divergence_type IN ('opinion','fact','priority')),
    status TEXT NOT NULL CHECK(status IN ('open','pending','resolved')),
    created_at TEXT NOT NULL,
    resolved_at TEXT,
    FOREIGN KEY(discussion_id) REFERENCES discussion(discussion_id) ON DELETE CASCADE,
    FOREIGN KEY(source_utterance_id) REFERENCES utterance(utterance_id) ON DELETE NO ACTION
);

CREATE INDEX idx_participant_discussion ON participant(discussion_id);
CREATE INDEX idx_utterance_discussion ON utterance(discussion_id);
CREATE INDEX idx_utterance_participant ON utterance(participant_id);
CREATE INDEX idx_consensus_discussion ON consensus(discussion_id);
CREATE INDEX idx_divergence_discussion ON divergence(discussion_id);

INSERT INTO discussion VALUES (
    'disc-001',
    'AI 圆桌研讨会：可持续生成式模型',
    '生成式AI伦理与可持续性',
    'active',
    '2026-06-20T09:00:00Z',
    '2026-06-20T09:45:00Z',
    '主持人与嘉宾围绕生成式AI的伦理、可靠性和共识点展开讨论。'
);

INSERT INTO participant VALUES
    ('part-001','disc-001','王主持','host','2026-06-20T09:00:00Z',1,'大会主持人，负责引导讨论与节奏控制。'),
    ('part-002','disc-001','李专家','guest','2026-06-20T09:02:00Z',1,'生成式AI安全性专家，关注模型风险与合规。'),
    ('part-003','disc-001','张教授','guest','2026-06-20T09:05:00Z',1,'学术专家，强调多样性与模型可解释性。');

INSERT INTO utterance VALUES
    ('utt-001','disc-001','part-001',1,'欢迎各位参加本次AI圆桌讨论。请先介绍您对生成式AI可持续性的核心关注点。','text','neutral','2026-06-20T09:01:00Z',0),
    ('utt-002','disc-001','part-002',2,'我认为核心在于透明度和可审计性，模型训练数据的来源必须可追溯。','text','positive','2026-06-20T09:03:20Z',0),
    ('utt-003','disc-001','part-003',3,'另外需要确保多样性语料，以避免算法偏见加剧。','text','neutral','2026-06-20T09:06:10Z',0),
    ('utt-004','disc-001','part-001',4,'如果大家同意，我们先就“数据治理”和“偏见缓解”两个方向达成初步共识。','text','positive','2026-06-20T09:08:00Z',1);

INSERT INTO consensus VALUES (
    'cons-001',
    'disc-001',
    'utt-004',
    '主持人与嘉宾初步达成共识：生成式AI应优先实施透明数据治理与偏见缓解机制。',
    'strong',
    3,
    '2026-06-20T09:09:30Z',
    '2026-06-20T09:09:30Z'
);

INSERT INTO divergence VALUES (
    'div-001',
    'disc-001',
    'utt-003',
    '多样性语料是否优先于数据可追溯性',
    '部分嘉宾认为应首先解决数据来源透明问题，部分嘉宾更强调语料多样性带来的公平性。',
    'priority',
    'open',
    '2026-06-20T09:07:00Z',
    NULL
);

COMMIT;
