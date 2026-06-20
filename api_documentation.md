# AI 圆桌 Web App RESTful 接口文档

## 1. 讨论会话模块

### 1.1 创建讨论会话
- 方法：POST
- 路径：/api/discussions
- 权限：仅主持人或系统管理员
- 请求体：DiscussionCreateSchema
  - title: string(3-200)
  - topic: string(3-120)
  - status: enum(active|closed|archived)
  - summary: string|null(<=2000)
- 响应：DiscussionResponseSchema
- 异常：400 参数格式错误；401 未授权；409 discussion_id 已存在

### 1.2 更新讨论会话
- 方法：PATCH
- 路径：/api/discussions/{discussion_id}
- 权限：主持人或管理员
- 请求体：DiscussionUpdateSchema
  - title?: string(3-200)
  - topic?: string(3-120)
  - status?: enum(active|closed|archived)
  - summary?: string|null
- 响应：DiscussionResponseSchema
- 异常：400 参数格式错误；401 未授权；404 discussion_id 未找到

### 1.3 获取讨论会话列表或查询
- 方法：GET
- 路径：/api/discussions
- 权限：已登录用户
- 请求参数：DiscussionQuerySchema
  - discussion_id?: string
  - status?: enum(active|closed|archived)
  - topic?: string(<=120)
- 响应：List[DiscussionResponseSchema]
- 异常：400 参数格式错误；401 未授权

### 1.4 获取单个讨论会话
- 方法：GET
- 路径：/api/discussions/{discussion_id}
- 权限：已登录用户
- 响应：DiscussionResponseSchema
- 异常：401 未授权；404 discussion_id 未找到

## 2. 发言人模块

### 2.1 添加发言人
- 方法：POST
- 路径：/api/participants
- 权限：主持人或管理员
- 请求体：ParticipantCreateSchema
  - discussion_id: string
  - name: string(1-100)
  - role: enum(host|guest)
  - profile?: string(<=800)
- 响应：ParticipantResponseSchema
- 异常：400 参数格式错误；401 未授权；404 discussion_id 未找到

### 2.2 更新发言人信息
- 方法：PATCH
- 路径：/api/participants/{participant_id}
- 权限：主持人或管理员
- 请求体：ParticipantUpdateSchema
  - name?: string(1-100)
  - role?: enum(host|guest)
  - is_active?: 0|1
  - profile?: string(<=800)
- 响应：ParticipantResponseSchema
- 异常：400 参数格式错误；401 未授权；404 participant_id 未找到

### 2.3 查询发言人列表
- 方法：GET
- 路径：/api/participants
- 权限：已登录用户
- 请求参数：ParticipantQuerySchema
  - discussion_id: string
  - role?: enum(host|guest)
  - is_active?: 0|1
- 响应：List[ParticipantResponseSchema]
- 异常：400 参数格式错误；401 未授权

### 2.4 获取单个发言人
- 方法：GET
- 路径：/api/participants/{participant_id}
- 权限：已登录用户
- 响应：ParticipantResponseSchema
- 异常：401 未授权；404 participant_id 未找到

## 3. 发言记录模块

### 3.1 添加发言记录
- 方法：POST
- 路径：/api/utterances
- 权限：主持人或嘉宾
- 请求体：UtteranceCreateSchema
  - discussion_id: string
  - participant_id: string
  - sequence: integer>=1
  - content: string(1-5000)
  - content_type: enum(text|audio|note)
  - sentiment: enum(neutral|positive|negative)
  - is_question: 0|1
- 响应：UtteranceResponseSchema
- 异常：400 参数格式错误；401 未授权；404 discussion_id/participant_id 未找到

### 3.2 更新发言记录
- 方法：PATCH
- 路径：/api/utterances/{utterance_id}
- 权限：主持人或管理员
- 请求体：UtteranceUpdateSchema
  - content?: string(1-5000)
  - content_type?: enum(text|audio|note)
  - sentiment?: enum(neutral|positive|negative)
  - is_question?: 0|1
- 响应：UtteranceResponseSchema
- 异常：400 参数格式错误；401 未授权；404 utterance_id 未找到

### 3.3 查询发言记录
- 方法：GET
- 路径：/api/utterances
- 权限：已登录用户
- 请求参数：UtteranceQuerySchema
  - discussion_id: string
  - participant_id?: string
  - sequence?: integer>=1
- 响应：List[UtteranceResponseSchema]
- 异常：400 参数格式错误；401 未授权

### 3.4 获取单条发言记录
- 方法：GET
- 路径：/api/utterances/{utterance_id}
- 权限：已登录用户
- 响应：UtteranceResponseSchema
- 异常：401 未授权；404 utterance_id 未找到

## 4. 共识分歧模块

### 4.1 创建共识记录
- 方法：POST
- 路径：/api/consensus
- 权限：主持人或管理员
- 请求体：ConsensusCreateSchema
  - discussion_id: string
  - source_utterance_id: string
  - summary: string(10-2000)
  - consensus_level: enum(strong|moderate|tentative)
  - agreed_by_count: integer>=0
- 响应：ConsensusResponseSchema
- 异常：400 参数格式错误；401 未授权；404 discussion_id/utterance_id 未找到

### 4.2 更新共识记录
- 方法：PATCH
- 路径：/api/consensus/{consensus_id}
- 权限：主持人或管理员
- 请求体：ConsensusUpdateSchema
  - summary?: string(10-2000)
  - consensus_level?: enum(strong|moderate|tentative)
  - agreed_by_count?: integer>=0
- 响应：ConsensusResponseSchema
- 异常：400 参数格式错误；401 未授权；404 consensus_id 未找到

### 4.3 查询共识记录
- 方法：GET
- 路径：/api/consensus
- 权限：已登录用户
- 请求参数：ConsensusQuerySchema
  - discussion_id: string
  - consensus_level?: enum(strong|moderate|tentative)
- 响应：List[ConsensusResponseSchema]
- 异常：400 参数格式错误；401 未授权

### 4.4 查询单个共识记录
- 方法：GET
- 路径：/api/consensus/{consensus_id}
- 权限：已登录用户
- 响应：ConsensusResponseSchema
- 异常：401 未授权；404 consensus_id 未找到

### 4.5 创建分歧记录
- 方法：POST
- 路径：/api/divergence
- 权限：主持人或管理员
- 请求体：DivergenceCreateSchema
  - discussion_id: string
  - source_utterance_id: string
  - issue_topic: string(3-200)
  - description: string(10-2000)
  - divergence_type: enum(opinion|fact|priority)
  - status: enum(open|pending|resolved)
- 响应：DivergenceResponseSchema
- 异常：400 参数格式错误；401 未授权；404 discussion_id/utterance_id 未找到

### 4.6 更新分歧记录
- 方法：PATCH
- 路径：/api/divergence/{divergence_id}
- 权限：主持人或管理员
- 请求体：DivergenceUpdateSchema
  - issue_topic?: string(3-200)
  - description?: string(10-2000)
  - divergence_type?: enum(opinion|fact|priority)
  - status?: enum(open|pending|resolved)
- 响应：DivergenceResponseSchema
- 异常：400 参数格式错误；401 未授权；404 divergence_id 未找到

### 4.7 查询分歧记录
- 方法：GET
- 路径：/api/divergence
- 权限：已登录用户
- 请求参数：DivergenceQuerySchema
  - discussion_id: string
  - divergence_type?: enum(opinion|fact|priority)
  - status?: enum(open|pending|resolved)
- 响应：List[DivergenceResponseSchema]
- 异常：400 参数格式错误；401 未授权

### 4.8 查询单个分歧记录
- 方法：GET
- 路径：/api/divergence/{divergence_id}
- 权限：已登录用户
- 响应：DivergenceResponseSchema
- 异常：401 未授权；404 divergence_id 未找到

## 5. 嘉宾生成模块

### 5.1 生成圆桌嘉宾配置
- 方法：POST
- 路径：/api/guests/generate
- 权限：主持人或管理员
- 请求体：GuestGenerationRequestSchema
  - discussion_id: string
  - target_guest_count: integer>=1
  - persona_focus: string(5-120)
- 响应：GuestGenerationResponseSchema
  - discussion_id: string
  - generated_guests: [
      name: string(1-100),
      expertise: string(10-500),
      role: enum(host|guest),
      persona_tag: string(3-80),
      summary: string(10-800)
    ]
- 异常：400 参数格式错误；401 未授权；404 discussion_id 未找到

## 全局异常规范
- 400: 请求参数校验失败
- 401: 未授权或令牌缺失
- 403: 权限不足
- 404: 资源未找到
- 409: 资源冲突或状态冲突
- 500: 内部服务错误
