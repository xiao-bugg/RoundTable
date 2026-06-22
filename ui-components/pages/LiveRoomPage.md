

\## 1. 页面定位

圆桌讨论核心运行页面，承载实时辩论全流程：

1\. 建立SSE长连接，实时接收嘉宾状态、对话、共识更新

2\. 三栏响应式布局：嘉宾面板、对话记录、共识分歧面板

3\. 支持结束讨论，调用大模型生成整场总结复盘

页面跳转携带URL参数 `discussion\_id`，全局隔离不同会话数据



\## 2. 页面三栏布局（响应式自适应）

\### 全局顶部导航栏

\- 返回首页按钮

\- 当前讨论主题展示

\- 右侧【结束讨论】按钮（仅状态running时可用）



\### 左侧栏：嘉宾状态面板（独立滚动）

容器内循环渲染 `GuestCard` 组件

每个嘉宾卡片展示：

1\. 姓名、职业头衔

2\. 立场简介

3\. 专属主题色标识

4\. 实时状态标签：待机 / 准备发言 / 发言中

5\. 实时思考摘要 think\_snippet（SSE推送动态刷新）



\### 中间主栏：对话转录面板（独立滚动）

按时间正序渲染 `DialogueBubble` 对话气泡

每条对话绑定发言嘉宾色值，区分发言人；

只展示本场 `discussion\_id` 对应对话记录，页面加载先拉取历史记录，SSE实时追加新发言。



\### 右侧栏：共识\&分歧面板（独立滚动）

分为两块区域：

1\. 共识列表（绿色标识）

2\. 分歧列表（橙色标识）

接收SSE `consensus\_update` 事件实时刷新，不重复渲染相同观点。



\## 3. 完整页面生命周期交互流程

1\. 页面加载，读取url参数 `discussion\_id`

2\. 同步调用2个基础接口拉取初始数据

&#x20;  - GET `/api/v1/discussion/{discussion\_id}` 获取会话基础信息+全部嘉宾

&#x20;  - GET `/api/v1/dialogue/list/{discussion\_id}` 加载历史对话

&#x20;  - GET `/api/v1/consensus/list/{discussion\_id}` 加载已有共识分歧

3\. 建立SSE长连接：`GET /api/v1/sse/stream/{discussion\_id}` 持续监听3类实时事件

4\. 自动调用启动接口开启辩论调度：`POST /api/v1/dialogue/start/{discussion\_id}`

5\. 用户点击【结束讨论】：

&#x20;  - 调用 PUT `/api/v1/discussion/{discussion\_id}/finish`

&#x20;  - 后端生成总结存入数据库

&#x20;  - 页面弹窗展示完整讨论复盘总结

&#x20;  - SSE长连接自动关闭，页面切换为只读模式



\## 4. SSE事件处理逻辑

1\. `guest\_status`：匹配对应嘉宾卡片，更新状态与思考摘要

2\. `new\_dialog`：追加至对话列表底部，自动滚动到底部

3\. `consensus\_update`：新增/更新右侧共识分歧条目



\## 5. 页面状态管理

```json

{

&#x20; "discussionId": "",

&#x20; "topic": "",

&#x20; "status": "running",

&#x20; "guestList": \[],

&#x20; "dialogueList": \[],

&#x20; "consensusList": \[],

&#x20; "divergeList": \[],

&#x20; "loading": true,

&#x20; "summaryText": ""

}

