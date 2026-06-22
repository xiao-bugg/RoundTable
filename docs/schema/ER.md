\# AI圆桌WebApp 实体ER图（SDD建模）

```mermaid

erDiagram

&#x20;   %% 1. 圆桌讨论主会话（隔离多场讨论）

&#x20;   Discussion {

&#x20;       string discussion\_id PK "会话唯一ID"

&#x20;       string topic "讨论主题"

&#x20;       int guest\_count "参会人数(含主持人)"

&#x20;       string status "状态: created/running/finished"

&#x20;       datetime create\_at "创建时间"

&#x20;       string final\_summary "主持人最终总结文案"

&#x20;   }



&#x20;   %% 2. 嘉宾/主持人实体

&#x20;   Guest {

&#x20;       string guest\_id PK "嘉宾ID"

&#x20;       string discussion\_id FK "归属会话ID"

&#x20;       string name "姓名"

&#x20;       string title "职业/头衔"

&#x20;       string stance "立场描述"

&#x20;       string color\_tag "专属区分色值"

&#x20;       string run\_status "待机/准备发言/发言中"

&#x20;       string think\_snippet "实时思考摘要(CoT)"

&#x20;   }



&#x20;   %% 3. 对话转录文本

&#x20;   Dialogue {

&#x20;       string dialogue\_id PK "单条对话ID"

&#x20;       string discussion\_id FK "归属会话ID"

&#x20;       string guest\_id FK "发言人ID"

&#x20;       string content "发言内容(1-2句)"

&#x20;       datetime speak\_at "发言时间戳"

&#x20;   }



&#x20;   %% 4. 实时共识 \& 分歧记录表

&#x20;   ConsensusDiverge {

&#x20;       string record\_id PK "记录ID"

&#x20;       string discussion\_id FK "归属会话ID"

&#x20;       string type "consensus共识 / diverge分歧"

&#x20;       string content "观点文本"

&#x20;       datetime update\_at "更新时间"

&#x20;   }



&#x20;   %% 关联关系

&#x20;   Discussion ||--o{ Guest : "包含多位嘉宾/主持人"

&#x20;   Discussion ||--o{ Dialogue : "产生多条对话"

&#x20;   Discussion ||--o{ ConsensusDiverge : "持续生成共识分歧"

&#x20;   Guest ||--o{ Dialogue : "嘉宾产生发言"

