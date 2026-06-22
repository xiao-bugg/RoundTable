\# AI圆桌WebApp API契约文档（SDD 契约驱动）

\## 基础全局规范

1\. 接口基础前缀：`/api/v1`

2\. 会话隔离标识：所有接口携带 `discussion\_id`，多场讨论数据完全隔离

3\. 统一响应格式

```json

{

&#x20; "code": 200,

&#x20; "msg": "操作成功",

&#x20; "data": {}

}
{
  "discussion_id": "uuid字符串",
  "participant_id": "uuid字符串",
  "run_status": "standby/ready/speaking",
  "thought_snippet": "专家简短思考摘要"
}
{
  "discussion_id": "uuid字符串",
  "participant_id": "uuid字符串",
  "name": "嘉宾姓名",
  "content": "1-2句发言内容",
  "sentiment": "neutral/positive/negative"
}
{
  "discussion_id": "uuid字符串",
  "consensus_list": [],
  "divergence_list": []
}

