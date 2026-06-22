erDiagram
    DISCUSSION {
        int discussion_id PK "自增主键，会话唯一标识（隔离多讨论）"
        string topic "讨论议题标题"
        int guest_count "参会专家人数（默认4）"
        datetime create_time "创建时间"
        string status "会话状态：created/running/finished"
        string final_summary "讨论结束主持人总结文本"
    }

    PARTICIPANT {
        int participant_id PK
        int discussion_id FK "关联所属圆桌，多讨论数据隔离核心外键"
        string role "角色：host主持人 / expert专家"
        string name "姓名"
        string title "职业/头衔"
        string stance "核心立场观点"
        string color_tag "专属UI色值（#xxxxxx）"
    }

    SPEECH {
        int speech_id PK
        int discussion_id FK
        int participant_id FK "发言人ID"
        string content "发言正文，限制1-2句"
        datetime speak_time "发言推送时间"
    }

    AGENTRUNTIMESTATE {
        int state_id PK
        int discussion_id FK
        int participant_id FK
        string run_status "待机standby/准备ready/发言speaking"
        string thought_snippet "公开思考摘要，隐藏完整chain-of-thought"
    }

    CONSENSUSDIVERGENCE {
        int record_id PK
        int discussion_id FK
        string type "共识consensus / 分歧divergence"
        string content "观点文本"
        datetime update_time "实时更新时间，不等讨论结束"
    }

    %% 关联关系
    DISCUSSION ||--o{ PARTICIPANT : "包含多位主持人+专家"
    DISCUSSION ||--o{ SPEECH : "产生多条发言"
    DISCUSSION ||--o{ CONSENSUSDIVERGENCE : "持续生成共识分歧"
    PARTICIPANT ||--|| AGENTRUNTIMESTATE : "每位参会人实时状态唯一"
    PARTICIPANT ||--o{ SPEECH : "可多次发言"