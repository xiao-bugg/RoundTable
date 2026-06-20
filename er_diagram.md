

```mermaid
erDiagram
    DISCUSSION {
        TEXT discussion_id PK
        TEXT title NOT NULL
        TEXT topic NOT NULL
        TEXT status NOT NULL
        TEXT created_at NOT NULL
        TEXT updated_at NOT NULL
        TEXT summary
    }

    PARTICIPANT {
        TEXT participant_id PK
        TEXT discussion_id FK
        TEXT name NOT NULL
        TEXT role NOT NULL
        TEXT joined_at NOT NULL
        INTEGER is_active NOT NULL
        TEXT profile
    }

    UTTERANCE {
        TEXT utterance_id PK
        TEXT discussion_id FK
        TEXT participant_id FK
        INTEGER sequence NOT NULL
        TEXT content NOT NULL
        TEXT content_type NOT NULL
        TEXT sentiment NOT NULL
        TEXT created_at NOT NULL
        INTEGER is_question NOT NULL
    }

    CONSENSUS {
        TEXT consensus_id PK
        TEXT discussion_id FK
        TEXT source_utterance_id FK
        TEXT summary NOT NULL
        TEXT consensus_level NOT NULL
        INTEGER agreed_by_count NOT NULL
        TEXT created_at NOT NULL
        TEXT updated_at NOT NULL
    }

    DIVERGENCE {
        TEXT divergence_id PK
        TEXT discussion_id FK
        TEXT source_utterance_id FK
        TEXT issue_topic NOT NULL
        TEXT description NOT NULL
        TEXT divergence_type NOT NULL
        TEXT status NOT NULL
        TEXT created_at NOT NULL
        TEXT resolved_at
    }

    DISCUSSION ||--o{ PARTICIPANT : contains
    DISCUSSION ||--o{ UTTERANCE : contains
    DISCUSSION ||--o{ CONSENSUS : tracks
    DISCUSSION ||--o{ DIVERGENCE : tracks
    PARTICIPANT ||--o{ UTTERANCE : speaks
    UTTERANCE ||--o{ CONSENSUS : originates
    UTTERANCE ||--o{ DIVERGENCE : originates
```
