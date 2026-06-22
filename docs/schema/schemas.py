from __future__ import annotations

from enum import Enum
from typing import Annotated, List, Optional

from pydantic import BaseModel, ConfigDict, Field, StrictInt, StrictStr
from docs.schema.schemas import (
    UUIDStr,
    DiscussionCreateSchema,
    ParticipantRole,
    ParticipantSchema,
    GuestGenerationRequestSchema
)

# ----- Shared type aliases -----
UUIDStr = Annotated[StrictStr, Field(..., min_length=10, max_length=64, description="标准 UUID 或唯一标识符")]
TimestampStr = Annotated[
    StrictStr,
    Field(
        ...,
        min_length=20,
        max_length=25,
        regex=r'^\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}Z$',
        description='UTC 时间戳，格式为 YYYY-MM-DDTHH:MM:SSZ'
    )
]

# ----- Enumerations -----

class DiscussionStatus(str, Enum):
    active = 'active'
    closed = 'closed'
    archived = 'archived'

class ParticipantRole(str, Enum):
    host = 'host'
    guest = 'guest'

class UtteranceType(str, Enum):
    text = 'text'
    audio = 'audio'
    note = 'note'

class Sentiment(str, Enum):
    neutral = 'neutral'
    positive = 'positive'
    negative = 'negative'

class ConsensusLevel(str, Enum):
    strong = 'strong'
    moderate = 'moderate'
    tentative = 'tentative'

class DivergenceType(str, Enum):
    opinion = 'opinion'
    fact = 'fact'
    priority = 'priority'

class DivergenceStatus(str, Enum):
    open = 'open'
    pending = 'pending'
    resolved = 'resolved'

# ----- Model configuration -----

class StrictBaseModel(BaseModel):
    model_config = ConfigDict(extra='forbid')

# ----- Discussion schemas -----

class DiscussionCreateSchema(StrictBaseModel):
    title: Annotated[StrictStr, Field(..., min_length=3, max_length=200, description='讨论会话标题')]
    topic: Annotated[StrictStr, Field(..., min_length=3, max_length=120, description='讨论主题')]
    status: DiscussionStatus = Field(default=DiscussionStatus.active, description='讨论状态')
    summary: Optional[Annotated[StrictStr, Field(None, max_length=2000, description='讨论会话摘要')]]

class DiscussionUpdateSchema(StrictBaseModel):
    title: Optional[Annotated[StrictStr, Field(None, min_length=3, max_length=200)]]
    topic: Optional[Annotated[StrictStr, Field(None, min_length=3, max_length=120)]]
    status: Optional[DiscussionStatus]
    summary: Optional[Annotated[StrictStr, Field(None, max_length=2000)]]

class DiscussionQuerySchema(StrictBaseModel):
    discussion_id: Optional[UUIDStr]
    status: Optional[DiscussionStatus]
    topic: Optional[Annotated[StrictStr, Field(None, max_length=120)]]

class DiscussionResponseSchema(StrictBaseModel):
    discussion_id: UUIDStr
    title: Annotated[StrictStr, Field(..., min_length=3, max_length=200)]
    topic: Annotated[StrictStr, Field(..., min_length=3, max_length=120)]
    status: DiscussionStatus
    created_at: TimestampStr
    updated_at: TimestampStr
    summary: Optional[Annotated[StrictStr, Field(None, max_length=2000)]]

# ----- Participant schemas -----

class ParticipantCreateSchema(StrictBaseModel):
    discussion_id: UUIDStr
    name: Annotated[StrictStr, Field(..., min_length=1, max_length=100, description='嘉宾或主持人姓名')]
    role: ParticipantRole
    profile: Optional[Annotated[StrictStr, Field(None, max_length=800, description='嘉宾简介')]]

class ParticipantUpdateSchema(StrictBaseModel):
    name: Optional[Annotated[StrictStr, Field(None, min_length=1, max_length=100)]]
    role: Optional[ParticipantRole]
    is_active: Optional[StrictInt] = Field(None, ge=0, le=1)
    profile: Optional[Annotated[StrictStr, Field(None, max_length=800)]]

class ParticipantQuerySchema(StrictBaseModel):
    discussion_id: UUIDStr
    role: Optional[ParticipantRole]
    is_active: Optional[StrictInt] = Field(None, ge=0, le=1)

class ParticipantResponseSchema(StrictBaseModel):
    participant_id: UUIDStr
    discussion_id: UUIDStr
    name: Annotated[StrictStr, Field(..., min_length=1, max_length=100)]
    role: ParticipantRole
    joined_at: TimestampStr
    is_active: StrictInt
    profile: Optional[Annotated[StrictStr, Field(None, max_length=800)]]

# ----- Utterance schemas -----

class UtteranceCreateSchema(StrictBaseModel):
    discussion_id: UUIDStr
    participant_id: UUIDStr
    sequence: Annotated[StrictInt, Field(..., ge=1)]
    content: Annotated[StrictStr, Field(..., min_length=1, max_length=5000)]
    content_type: UtteranceType
    sentiment: Sentiment = Field(default=Sentiment.neutral)
    is_question: StrictInt = Field(..., ge=0, le=1)

class UtteranceUpdateSchema(StrictBaseModel):
    content: Optional[Annotated[StrictStr, Field(None, min_length=1, max_length=5000)]]
    content_type: Optional[UtteranceType]
    sentiment: Optional[Sentiment]
    is_question: Optional[StrictInt] = Field(None, ge=0, le=1)

class UtteranceQuerySchema(StrictBaseModel):
    discussion_id: UUIDStr
    participant_id: Optional[UUIDStr]
    sequence: Optional[Annotated[StrictInt, Field(None, ge=1)]]

class UtteranceResponseSchema(StrictBaseModel):
    utterance_id: UUIDStr
    discussion_id: UUIDStr
    participant_id: UUIDStr
    sequence: StrictInt
    content: Annotated[StrictStr, Field(..., min_length=1, max_length=5000)]
    content_type: UtteranceType
    sentiment: Sentiment
    created_at: TimestampStr
    is_question: StrictInt

# ----- Consensus schemas -----

class ConsensusCreateSchema(StrictBaseModel):
    discussion_id: UUIDStr
    source_utterance_id: UUIDStr
    summary: Annotated[StrictStr, Field(..., min_length=10, max_length=2000)]
    consensus_level: ConsensusLevel
    agreed_by_count: Annotated[StrictInt, Field(..., ge=0)]

class ConsensusUpdateSchema(StrictBaseModel):
    summary: Optional[Annotated[StrictStr, Field(None, min_length=10, max_length=2000)]]
    consensus_level: Optional[ConsensusLevel]
    agreed_by_count: Optional[Annotated[StrictInt, Field(None, ge=0)]]

class ConsensusQuerySchema(StrictBaseModel):
    discussion_id: UUIDStr
    consensus_level: Optional[ConsensusLevel]

class ConsensusResponseSchema(StrictBaseModel):
    consensus_id: UUIDStr
    discussion_id: UUIDStr
    source_utterance_id: UUIDStr
    summary: Annotated[StrictStr, Field(..., min_length=10, max_length=2000)]
    consensus_level: ConsensusLevel
    agreed_by_count: StrictInt
    created_at: TimestampStr
    updated_at: TimestampStr

# ----- Divergence schemas -----

class DivergenceCreateSchema(StrictBaseModel):
    discussion_id: UUIDStr
    source_utterance_id: UUIDStr
    issue_topic: Annotated[StrictStr, Field(..., min_length=3, max_length=200)]
    description: Annotated[StrictStr, Field(..., min_length=10, max_length=2000)]
    divergence_type: DivergenceType
    status: DivergenceStatus

class DivergenceUpdateSchema(StrictBaseModel):
    issue_topic: Optional[Annotated[StrictStr, Field(None, min_length=3, max_length=200)]]
    description: Optional[Annotated[StrictStr, Field(None, min_length=10, max_length=2000)]]
    divergence_type: Optional[DivergenceType]
    status: Optional[DivergenceStatus]

class DivergenceQuerySchema(StrictBaseModel):
    discussion_id: UUIDStr
    divergence_type: Optional[DivergenceType]
    status: Optional[DivergenceStatus]

class DivergenceResponseSchema(StrictBaseModel):
    divergence_id: UUIDStr
    discussion_id: UUIDStr
    source_utterance_id: UUIDStr
    issue_topic: Annotated[StrictStr, Field(..., min_length=3, max_length=200)]
    description: Annotated[StrictStr, Field(..., min_length=10, max_length=2000)]
    divergence_type: DivergenceType
    status: DivergenceStatus
    created_at: TimestampStr
    resolved_at: Optional[TimestampStr]

# ----- 嘉宾生成 schemas -----

class GuestGenerationRequestSchema(StrictBaseModel):
    discussion_id: UUIDStr
    target_guest_count: Annotated[StrictInt, Field(..., ge=1, le=10, description='本次生成的目标嘉宾数量')]
    persona_focus: Annotated[StrictStr, Field(..., min_length=5, max_length=120, description='希望生成的嘉宾类型聚焦方向')]

class GuestProfileSchema(StrictBaseModel):
    name: Annotated[StrictStr, Field(..., min_length=1, max_length=100)]
    expertise: Annotated[StrictStr, Field(..., min_length=10, max_length=500)]
    role: ParticipantRole
    persona_tag: Annotated[StrictStr, Field(..., min_length=3, max_length=80)]
    summary: Annotated[StrictStr, Field(..., min_length=10, max_length=800)]

class GuestGenerationResponseSchema(StrictBaseModel):
    discussion_id: UUIDStr
    generated_guests: List[GuestProfileSchema]
