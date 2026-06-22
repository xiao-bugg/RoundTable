from __future__ import annotations

import json
import os
from typing import List

from pydantic import BaseModel, ConfigDict, Field, ValidationError
from docs.schema.schemas import (
    UUIDStr,
    DiscussionCreateSchema,
    ParticipantRole,
    ParticipantSchema,
    GuestGenerationRequestSchema
)

# ----- Deepseek V4 Pro environment key loader -----
# Backend-only: API key must be loaded from local .env or server environment variables.
# Frontend must never store or transmit DEEPSEEK_API_KEY.
DEEPSEEK_API_KEY = os.environ.get('DEEPSEEK_API_KEY')
if not DEEPSEEK_API_KEY:
    raise EnvironmentError('Missing DEEPSEEK_API_KEY in local .env environment variables')

# ----- Structured prompt builder -----

def build_deepseek_guest_generation_prompt(discussion_id: str, persona_focus: str, target_guest_count: int) -> str:
    return (
        'You are Deepseek V4 Pro, generating structured guest profiles for an AI roundtable discussion. '
        'Respond with pure JSON only. No markdown, no explanation, no additional text. '\
        'Output must be valid JSON object matching the schema: {"discussion_id":"...","generated_guests":[{"name":"...","expertise":"...","role":"host|guest","persona_tag":"...","summary":"..."}]}. '\
        f'Discussion ID: {discussion_id}. '
        f'Persona focus: {persona_focus}. '
        f'Target guest count: {target_guest_count}. '
        'Generate exactly target_guest_count profiles, each with unique name and distinct expertise, role must be guest except if host is required. '
        'All returned fields must be present and non-empty strings, summary length should be between 10 and 800 characters. '
        'Do not include other keys or nested objects beyond generated_guests array.'
    )

# ----- Response schema -----

class GuestProfileModel(BaseModel):
    model_config = ConfigDict(extra='forbid')

    name: str = Field(..., min_length=1, max_length=100)
    expertise: str = Field(..., min_length=10, max_length=500)
    role: str = Field(..., regex='^(host|guest)$')
    persona_tag: str = Field(..., min_length=3, max_length=80)
    summary: str = Field(..., min_length=10, max_length=800)

class GuestGenerationModel(BaseModel):
    model_config = ConfigDict(extra='forbid')

    discussion_id: str = Field(..., min_length=10, max_length=64)
    generated_guests: List[GuestProfileModel]

# ----- JSON parsing and validation -----

class DeepseekResponseError(Exception):
    pass


def parse_deepseek_response(raw_text: str) -> GuestGenerationModel:
    try:
        payload = json.loads(raw_text)
    except json.JSONDecodeError as exc:
        raise DeepseekResponseError(f'Invalid JSON response from Deepseek: {exc}') from exc

    try:
        return GuestGenerationModel.model_validate(payload)
    except ValidationError as exc:
        raise DeepseekResponseError(f'Deepseek response validation failed: {exc}') from exc

# ----- Example local call wrapper -----

def call_deepseek_model(prompt: str, api_key: str) -> str:
    # Deepseek V4 Pro client调用逻辑应与后端完全隔离，并导入此工具函数。
    # 这里保留示例占位符，实际后端使用官方 SDK 或 HTTP 客户端执行请求。
    raise NotImplementedError('Replace with actual Deepseek V4 Pro HTTP client call using DEEPSEEK_API_KEY')


def generate_guest_profiles(discussion_id: str, persona_focus: str, target_guest_count: int) -> GuestGenerationModel:
    prompt = build_deepseek_guest_generation_prompt(discussion_id, persona_focus, target_guest_count)
    raw_response = call_deepseek_model(prompt, DEEPSEEK_API_KEY)
    return parse_deepseek_response(raw_response)
