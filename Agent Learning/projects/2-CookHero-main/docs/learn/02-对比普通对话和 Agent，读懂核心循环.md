# 第二阶段：对比普通对话和 Agent，读懂核心循环

> 源码定位沿用2026-12-01核对结果，学习路线于2026-12-03校正。适用环境：Windows、VS Code、已启动的 CookHero。  
> 本文通过静态源码整理操作和预期行为，没有自动发送模型请求，也没有代替你执行实验。所有示例响应、工具调用和事件都标注性质；实际结果由你操作后记录。  
> 前置笔记：[第一阶段：注册登录与个人资料](01-注册登录与个人资料.md)。先完成注册并登录，继续使用同一个账号即可。

## 1. 这一阶段学什么，以及怎么读示例

统一路线见[八个阶段学习路线](00-八个阶段学习路线.md)。本阶段的完成标准是：**能区分模型直接回答与模型请求工具执行，并找到工具结果再次进入模型的代码。** F12只是辅助观察手段，不是本阶段的学习目标。

本阶段要体验两种不同的处理方式：

| 对比 | 普通对话 `/chat` | Agent 对话 `/agent` |
| --- | --- | --- |
| 下一步由谁组织 | 程序预先编写处理阶段，模型参与意图识别和回答 | 程序运行循环，模型决定是否调用给定工具 |
| 本阶段观察重点 | 多轮上下文、意图、文字分块、历史 | 工具名称和参数、执行结果、继续调用模型 |
| 新消息接口 | `POST /api/v1/conversation` | `POST /api/v1/agent/chat` |
| 会话字段 | `conversation_id` | `session_id` |

“普通对话”并不等于永远不检索，“Agent”也不等于每次一定调用工具。这两项都要依据实际请求和事件判断。普通对话的完整 RAG 留到第五阶段，子代理的独立执行留到第七阶段。

### 1.1 四种数据（第二遍阅读时再对照）

| 本文标签 | 数据在哪里 | 你怎么查看 | 是否是一个磁盘JSON文件 |
| --- | --- | --- | --- |
| 界面输入 | 输入框中的文本 | 页面 | 否 |
| 浏览器请求体/响应示例 | 浏览器与FastAPI之间 | F12 → Network → Payload、Response或EventStream | 通常不是 |
| 模型侧示意 | 后端与模型API之间 | 沿源码追踪组装；必要时以后专门调试，不在浏览器Payload中 | 不要求存在文件 |
| 源码节选 | 仓库中的 `.tsx/.ts/.py` 文件 | 点击链接，或VS Code中Ctrl+P打开路径，再Ctrl+G定位 | 是源码文件中的片段 |

**第一遍不用先记住上表。先完成第2节实验，再按第3节找到请求和结果；细分数据来源可在第二遍查看附录A。**

每个代码块前有来源说明。行号范围用于定位当前源码，代码改动后优先搜索给出的函数名。源码节选注明是否删节；JSON是按实现整理的教学数据，不是实际抓包。`<会话ID>`、`<调用ID>` 等占位符需要从你自己的响应中读取，不能直接当有效ID请求后端。

本阶段会实际调用模型并产生API用量；基础文字输入需要可用的模型配置，Agent实验还要求模型支持工具调用。本文不修改模型配置，也不读取或展示密钥。

### 1.2 开始前检查与实验纪律

1. 打开 [应用首页](http://localhost:5173/)，使用第一阶段已有账号登录。只在新建演示账号时，才使用第一阶段提供的演示密码；本文不知道你原有账号的真实密码。
2. 保持整组实验都使用 `localhost:5173`，不切换成另一个来源。
3. [后端状态](http://localhost:8000/) 能返回欢迎信息；前后端终端保持运行。
4. 普通对话关闭联网搜索；全部实验都不上传图片，不启用外部MCP、饮食工具和子代理。
5. 实验一新建普通会话，实验二在原会话追问，实验三新建Agent会话，实验四刷新前面两种原会话；等每次请求完成再操作。
6. 模型可能不遵循要求；“我调用了工具”的回答不等于调用证据。组合实验要检查两个工具真实的 `tool_call` 和 `tool_result`。

**本阶段不要求先导入完整公共菜谱库。** 鸡蛋和番茄的问题可能被判断为需要检索；有无来源、检索为空或报错都要如实记录。当前代码会在检索异常时提示改为直接回答；检索为空也不能把之后的常识性回答认定为成功检索。完整RAG和批量导入放在第五阶段。

## 2. 先体验：四组必做实验

本节按确认路线先做两轮烹饪问答，再对比Agent组合工具，最后检查流式与历史恢复。单独计算器和日期测试只是排查辅助。

### 实验一：普通对话首轮

**操作位置**：[普通对话新会话](http://localhost:5173/chat)，页面输入框通常提示 `Ask CookHero anything about cooking...`。

**逐字输入**（教学输入，不是代码）：

> 我只有鸡蛋和番茄，可以做什么？

**具体步骤**：

1. 直接打开上面的 `/chat` 链接。也可以从左上模式切换按钮切到 `Chat Mode`，但直接地址最容易核对。
2. 检查地址不含旧会话ID。若打开了旧会话，使用侧栏新会话入口或重新打开 `/chat`。
3. 查看输入框附近地球图标；将联网搜索保持关闭，悬停提示应是 `Enable Web Search`，不是 `Web Search enabled`。若已经高亮开启，点击一次关闭。
4. 不点附件按钮，不选择图片；粘贴上面完整一句话。
5. 按 Enter 或点击发送箭头；中文输入法还在选字时先完成上屏。Shift+Enter用于换行。
6. 等待回答完成，留意文字是否分块出现，以及地址是否变为 `/chat/<会话ID>`。

**预期现象**：出现围绕鸡蛋、番茄的菜品建议；重点看有没有意图识别、是否进入检索，以及有没有实际来源。回答措辞由模型生成，不要求与笔记相同。短回答或网络缓冲可能使分块不明显，不能只凭肉眼判定是否流式。

**在哪里观察**：Network中的 `POST /api/v1/conversation`；看 `stream: true` 和响应中的 `text` 事件，记录最终 `done.conversation_id`。

**失败先查**：401先重新登录；请求已建立但出现模型错误，查看后端终端和响应内容；回答提到没有资料时，先看 `intent.data.need_rag`，区分检索分支与模型连接问题。

### 实验二：同一普通会话追问

**操作位置**：实验一的原会话，地址仍是 `/chat/<同一个ID>`。不要点击新会话。

**逐字输入**（教学输入）：

> 如果只有十分钟，应该怎么安排？

**具体步骤**：

1. 确认实验一已结束，地址栏会话ID已经出现。
2. 在同一输入框粘贴追问，按 Enter发送。
3. 检查第二次POST的Payload是否带上相同 `conversation_id`。
4. 观察回答是否仍围绕上一轮的鸡蛋和番茄，并考虑十分钟的限制；记录意图、检索和回答的实际变化。
5. 不要求回答固定推荐哪道菜；当前重点是看同一普通会话如何结合历史，按预设流程组织回答。

**预期现象**：追问仍能结合上一轮食材，进一步建议十分钟内的安排。意图识别可能再次触发检索，具体答案和分支以实际结果为准。这是基础多轮对话观察，不在此深入长记忆或压缩机制。

**在哪里观察**：第二个POST的 `conversation_id`、原会话URL、历史气泡，以及intent、thinking、sources、text事件。

**失败先查**：是不是切换了模式、点击了新会话、从第一轮尚未完成的临时会话发送？若ID确实一致但回答不对，再沿历史读取与消息构造排查，不直接认定数据库没保存。

### 先做一次工具选择准备：不要把“取消全部”当成禁用工具

Agent输入框附近有 `Tools`、`MCP`、`Agents` 三组。`Tools` 展开后，点击本地服务器卡片展开具体工具；工具显示的名称就是 `calculator`、`datetime` 等标识。选中项有勾和高亮。

先读懂这几个现状，再进行实验三：

- 工具选择器加载时会自动选中本地工具；已启用的子代理也会同步进入选择列表。
- 本阶段只保留实验要求的工具；展开 `MCP` 和 `Agents`，确认没有额外选中项。
- 点击子代理会调用启用/禁用接口，不只是修改临时视觉勾选；若原来用过子代理，先记下状态，实验后可恢复。
- **不要取消全部后直接发送。** 前端把空选择变成 `undefined`，序列化后省略字段，后端把缺省选择用于加载全部可用工具；因此本阶段始终保留至少一个明确工具。
- 刷新或重新加载组件后要再次检查选择。最终以该次POST的 `selected_tools` 为准，而不是凭“我刚才取消过”的印象。

来源定位：[`frontend/src/components/agent/ToolSelector.tsx`](../../frontend/src/components/agent/ToolSelector.tsx)，搜索 `const loadTools =`，第 305–342 行；同文件 `loadSubagents()` 和 `handleToggleSubagent()`；[`frontend/src/components/agent/AgentChatInput.tsx`](../../frontend/src/components/agent/AgentChatInput.tsx)，搜索 `const handleSend =`，第 63–83 行；[`app/agent/context.py`](../../app/agent/context.py)，搜索 `async def build(`，第 49–133 行。

### 实验三：Agent组合工具任务

**操作位置**：[Agent新会话](http://localhost:5173/agent)，输入框提示 `Ask Agent to calculate, analyze, or plan...`。

**工具设置**：只保留 `calculator` 和 `datetime` 两项；其他本地工具、MCP和子代理均不选中。等列表加载完再核对，不要取消全部后发送。

**逐字输入**（本阶段主实验，按确认的学习路线）：

> 请使用计算器计算 128 × 36，再使用日期时间工具告诉我今天的日期。

**具体步骤**：

1. 新开 `/agent`，等工具加载后只选上述两项。
2. 粘贴完整提示词，按Enter或点击发送箭头；无需自己输入JSON或工具参数。
3. 观察文字是否逐步显示。回答完成后，点击执行详情标题或折叠箭头展开轨迹。
4. 查找 `calculator` 调用、表达式和成功结果4608。模型通常把输入中的乘号 `×` 转成工具接受的 `*`，以实际参数为准。
5. 查找 `datetime` 调用和结果，核对当前日期与实际请求的时区。
6. 将轨迹与第3节F12中看到的响应对应起来，区分“提出调用”“程序执行”“模型继续回答”。

**预期现象**：两种工具真实执行并返回结果，模型随后汇总。只看自然语言说“4608、今天是某日”不算验证成功，必须找到工具调用和结果。

**日期怎么核对**：原提示词没有限定时区，工具默认UTC，模型也可能自行指定时区。不要直接假定一定使用北京时间；若与本机日期不一致，先看参数和结果的timezone。需要进一步排查时，再用下方可选B明确指定 `Asia/Shanghai`，本笔记不伪造固定日期。

**在哪里观察**：`POST /api/v1/agent/chat` 的 `selected_tools` 应只含两个名称；响应有对应的tool_call/tool_result。记录真实事件顺序，不要求两个工具必定分成两轮模型请求；当前程序按收集到的调用顺序逐个执行。

**失败先查**：漏选/多选工具、模型不支持工具调用、执行错误或提前直接回答。组合任务失败时再做可选拆分实验，不先启用别的外部能力。事件中的iteration不严格等于模型请求次数，不能用它单独证明循环轮数。

### 实验四：刷新与历史恢复

**操作位置**：实验二和实验三已经完成的原会话页面。

**具体输入**：本实验不新增消息。准备记下两个地址，分别为 `/chat/<普通会话ID>` 和 `/agent/<Agent会话ID>`。

**具体步骤**：

1. 等前端结束生成、原POST响应流关闭，再复制当前地址；不要复制临时ID。
2. 普通对话页按Ctrl+R，等待历史加载，核对两轮用户消息和回答。
3. Agent页同样刷新，展开最终回答中的执行轨迹，检查计算器和日期结果。
4. 若刚显示完成就读不到完整Agent历史，等原POST结束后再重开一次，记录是否恢复。Agent代码先发送done事件，之后才逐条保存消息，存在短暂时间差。
5. 从侧栏重新选择这两种会话，核对URL和历史请求。

**预期现象**：历史由各自接口加载；Agent界面会过滤一部分空的中间助手消息，不一定一条数据库记录对应一个可见气泡。

**在哪里观察**：普通历史 `GET /api/v1/conversation/<ID>`；Agent历史 `GET /api/v1/agent/session/<ID>/messages`，不要与读取会话基本信息的 `/agent/session/<ID>` 混淆。

**失败先查**：是否仍是新会话空地址、ID是否属于当前账号、是否有401/404、原响应是否仍在运行、后端是否报保存失败。localStorage流式缓存的存在不等同于数据库已经完整保存。

**可选观察，不要求执行**：输入框有停止生成按钮。当前接口把处理任务与浏览器输出通过队列分开，浏览器中止读取/断线，不等于后端任务已取消，也不保证停止API用量；进程退出或保存异常仍会影响结果。完整恢复逻辑以后再展开。

### 遇到问题时，再做可选拆分实验

下面两项不计入四组必做实验。只有组合任务失败或想进一步区分两类工具时再做，分别新建Agent会话；完成后回到主实验，重新只选calculator和datetime两项。

#### 可选A：只调用计算器

**操作位置**：[Agent新会话](http://localhost:5173/agent)，输入框提示 `Ask Agent to calculate, analyze, or plan...`。

**工具设置**：`Tools` 中仅 `calculator` 选中；`datetime` 和其余工具取消。MCP、Agents没有选中项。

**逐字输入**（教学输入）：

> 请调用 calculator 工具计算 128 * 36，并告诉我计算结果。

**具体步骤**：

1. 新开 `/agent`，等工具列表加载，再完成上面的工具设置。
2. 粘贴整句，发送。不要自己填写 `expression` 参数；本实验是观察模型如何生成它。
3. 在Network的 `/agent/chat` Payload中核对 `selected_tools` 只有 `calculator`。
4. 等回答结束，点击助手气泡中的执行详情标题/折叠箭头展开轨迹。代码中的标题可能随是否运行、是否有错误变化，不要求固定显示某一句中文。
5. 查找 `calculator` 调用、表达式和执行结果，并与Response里的事件对照。

**预期现象**：模型应请求计算器；工具实际计算的结果是 **4608**。表达式可能写成 `128*36` 或等价形式，字符串不同不等于出错。若只返回4608但无调用事件，说明本次未完成“观察真实工具调用”的实验目标。

**在哪里观察**：`tool_call.name`、`tool_call.arguments.expression`、`tool_result.success`、`tool_result.result`；再看最终的文字。

**失败先查**：请求是否只给了计算器？模型是否支持工具调用？有无 `error` 事件？模型没有调工具时，可原样再发送一次并记录差异，不能无限重试掩盖结果。

#### 可选B：只调用日期时间工具

**操作位置**：新开 [Agent会话](http://localhost:5173/agent)。

**工具设置**：只选 `datetime`；取消计算器及其他工具，MCP、Agents无选中项。

**逐字输入**（教学输入）：

> 请调用 datetime 工具，timezone 使用 Asia/Shanghai，format 使用 %Y-%m-%d %H:%M:%S，告诉我当前北京时间。

**具体步骤**：

1. 等工具加载完后核对选择，只保留日期时间工具。
2. 粘贴完整提示词，发送，并检查请求的 `selected_tools`。
3. 展开轨迹，查看模型传入的 `timezone` 和 `format`。
4. 查看工具结果中的 `datetime`、`timezone`，与电脑上的北京时间比较。

**预期现象**：`timezone` 应为 `Asia/Shanghai`；实际时间取决于工具运行时刻，本文不提供“应当等于某个固定时间”的伪结果。年月日、时间戳和英文星期由Python工具生成，模型再组织回答。

**在哪里观察**：工具调用参数和 `tool_result.result`，不要只看最终自然语言。若模型未传timezone，工具默认UTC，可能出现8小时差异。

**失败先查**：是否仍选择了其他工具；参数是否错误；`Invalid timezone` 时检查IANA时区名称和运行环境的时区数据，Windows环境尤其要检查 `tzdata` 是否安装。不要为了通过实验而手工改工具返回值。

## 3. 用 F12 看一遍：发送消息后，浏览器收到了什么

这一节是在教你：**把网页上“点击发送”的动作，与程序实际发送、接收的数据对应起来。**

你前面看到笔记里的 JSON，可能会疑惑：“它是哪个文件里的？什么时候产生的？”F12可以帮你观察其中一部分真实数据。这里围绕前面Agent组合任务说明，详细字段和源码出处放在[附录 A](#appendix-a)，第二遍再看。

### 3.1 F12 是什么？

在浏览器页面按 `F12`，会打开“开发者工具”。其中的 **Network／网络** 面板，用来查看：

- 浏览器向后端请求了什么。
- 请求携带了哪些数据。
- 后端返回了什么结果。
- 哪个请求失败了。

这里只是观察，不需要修改项目代码。

### 3.2 用Agent组合任务，把过程先串起来

你在Agent页面输入下面这句话，然后点击发送。

**具体输入**（与必做实验三相同，逐字复制到聊天输入框）：

> 请使用计算器计算 128 × 36，再使用日期时间工具告诉我今天的日期。

背后大致发生下面的过程。

【来源｜教学流程示意】根据本项目的前端请求、Agent执行与流式返回流程整理，不是某个源码文件中的原样代码。

```text
输入框中的文字
    ↓
浏览器把文字和选中的工具发给后端
    ↓
后端调用模型，模型提出计算器和日期工具调用
    ↓
后端执行这两个工具
    ↓
后端把工具结果和回答陆续发给浏览器
    ↓
页面显示出来
```

**F12主要让你看到这条链路中“浏览器与后端之间”的通信。** 后端与模型平台之间的完整通信，不会直接出现在这个页面的Network里；这一部分留给源码讲解。

### 3.3 你现在可以这样操作

1. 打开 [Agent新会话页面](http://localhost:5173/agent)，使用已经登录的账号。
2. 等工具列表加载后，按实验三的方法**只保留 `calculator`、`datetime`**，取消其他工具、MCP和子代理的选择；不要取消全部工具。
3. 按 `F12`，点击 **Network／网络** 标签。
4. 可以勾选 **Preserve log／保留日志**，再在过滤框输入 `agent/chat`。注意这是Network中的过滤框，不是聊天输入框。
5. 回到网页的聊天输入框，粘贴上面完整的提示词，按Enter或点击发送箭头。
6. Network中会出现一条包含 `agent/chat` 的请求，点击它。

如果没有记录，先检查Network是不是在发送后才打开、过滤文字是否正确，以及是否选择了Fetch/XHR或All／全部。不需要为了看请求而反复发送很多次。

接下来重点看三个位置：

| 面板 | 相当于在回答什么问题 |
| --- | --- |
| **Headers／标头** | 请求发到哪里？使用什么方法？有没有报错？ |
| **Payload／载荷** | 浏览器具体把什么数据交给后端？ |
| **Response／响应**，或 **EventStream** | 后端具体把什么数据返回浏览器？ |

先按“发出去的内容看Payload，回来的内容看Response”来记。如果浏览器提供EventStream，可以在里面逐条看返回内容；没有这个标签就看Response。流还在运行时有的浏览器不会立即显示全部内容，可以等结束后再看。

### 3.4 在 Payload 里，找到你刚才输入的文字

点击 **Payload／载荷**。新建Agent会话、只选择这两个工具时，请求体通常类似下面这样。

【来源｜浏览器请求体教学示例】对应刚才的 `POST /api/v1/agent/chat`，由前端根据输入和工具选择生成。**这不是需要寻找的JSON文件，也不是实际抓包记录。** 真实数据在你自己的Payload中查看；[详细生成位置见附录 P2-J03](#p2-j03)。

```json
{
  "message": "请使用计算器计算 128 × 36，再使用日期时间工具告诉我今天的日期。",
  "agent_name": "default",
  "stream": true,
  "selected_tools": ["calculator", "datetime"]
}
```

逐项看：

- `message`：你输入框里的文字。
- `agent_name`：使用项目中的默认Agent，这里不是让你填写模型名称。
- `stream`：要求后端陆续返回结果，让页面可以一边接收一边显示。
- `selected_tools`：你允许Agent使用的工具，这里只允许计算器和日期时间工具。

这些字段由前端组装，再通过网络发给后端。**你不需要自己输入这一段JSON**；你在界面输入文字和选择工具，前端会负责生成它。

你的实际请求还可能带有 `session_id`：它表示继续哪个已有会话。第一遍先核对自己的文字和工具选择，不用要求实际Payload与示例一字不差。

如果 `selected_tools` 里出现了很多其他名字，先回到工具选择器核对。不要把后端可能使用了其他能力的结果当成本次“只选两个指定工具”的实验结果。

### 3.5 在响应中，找到工具调用和结果

接着点击 **Response／响应**，或者 **EventStream**。你可能看到许多条返回内容，第一遍先只认三个名字：

| 名字 | 用日常语言理解 |
| --- | --- |
| `tool_call` | 决定调用什么工具，以及交给工具哪些参数 |
| `tool_result` | 工具执行成功没有，返回了什么结果 |
| `text` | 页面聊天气泡里逐步显示的回答文字 |

【来源｜响应内容教学节选】下面按 `AgentService.chat()` 的返回格式编写，保留两个工具的调用、成功结果和一段回答；日期结果仅保留datetime、timezone字段，省略了会话、完成等事件及其他字段，不代表每次输出固定如此。真实内容在同一条 `agent/chat` 请求的Response/EventStream中查看；[完整示意和源码出处见附录](#p2-s01)。

```text
data: {"type":"tool_call","name":"calculator","arguments":{"expression":"128 * 36"}}

data: {"type":"tool_result","name":"calculator","success":true,"result":{"expression":"128 * 36","result":4608}}

data: {"type":"tool_call","name":"datetime","arguments":{"timezone":"<模型实际选择的时区>"}}

data: {"type":"tool_result","name":"datetime","success":true,"result":{"datetime":"<工具执行时返回的日期时间>","timezone":"<模型实际选择的时区>"}}

data: {"type":"text","content":"示例：计算结果是4608，今天的日期根据日期工具结果汇总。"}

```

可以按三句话读：

1. 第一条：后端告诉浏览器，本次要调用 `calculator`，计算的表达式是 `128 * 36`。
2. 计算器结果中，`success: true` 表示成功，里面的 `result: 4608` 才是计算结果。日期工具也会返回自己的调用和结果，日期、时间和时区以实际值为准。
3. `text` 是要显示到聊天气泡里的文字，实际可能分成多条，措辞和事件先后也可能不同。

`data:` 可以先理解成“后端陆续发送的一条内容”的前缀；此处是流式响应文本，不是一整份独立的JSON文件。更完整的规则和其他事件留到附录，不用现在背。

如果返回了错误，或者找不到工具记录，先记录真实现象，按第5节排查。页面有回答、请求显示200，都不能代替检查工具是否成功。

### 3.6 为什么要看这些？第一遍做到三件事就够了

例如，AI只回答“计算结果是4608”，你还不知道它是自己给出的答案，还是确实调用了计算器。

如果响应中同时有 **calculator成功返回4608，以及datetime的调用和日期结果**，你就有证据确认后端实际执行过工具。F12的价值就在这里：让你不只看最终一句话，还能找到对应的请求和结果。

第一遍只完成：

- [ ] 找到 `/agent/chat` 请求。
- [ ] 在Payload看见自己的输入，以及只含 `calculator`、`datetime` 的工具选择。
- [ ] 在响应中找到两个工具的调用和成功结果。

做到这些，就可以继续读第4节的源码。**模型看到的完整消息、工具描述、参数怎么拼接，都不要求在本节一次学完。** 想核对这些数据的具体来源时，再打开文末的选读附录。

## 4. 顺着源码把流程走一遍

### 4.1 前端：页面、Hook、请求封装分工

来源定位：[`frontend/src/App.tsx`](../../frontend/src/App.tsx)，搜索 `function ChatView()`，第 18–82 行。`ChatView` 根据当前路径是否以 `/agent` 开头，选择普通对话或Agent组件、上下文方法。两种聊天UI共用外层布局，并不代表共用同一个后端执行器。

阅读调用链（作者按源码整理的教学路线，不是可执行命令）：

【来源｜教学流程 P2-F01】根据ChatView、两种输入组件、Hook及API封装整理，用于逐层定位。

```text
普通输入框 ChatInput.handleSend
  → useConversation.sendMessage
  → streamConversation → POST /api/v1/conversation

Agent输入框 AgentChatInput.handleSend
  → useAgent.sendMessage
  → streamAgentChat → POST /api/v1/agent/chat
```

普通输入组件关闭联网时不填写 `extra_options.web_search`；Agent输入组件传的是选择工具名称列表。两种Hook都会提前创建用户气泡和临时助手气泡，因此“界面已经显示用户消息”也不保证服务器写库成功。

【来源｜源码 P2-C02】普通对话HTTP封装的原样节选，来源函数 `streamConversation()`；打开下方链接定位。这里能看清请求体为何是JSON，以及认证头由谁添加。

**源码位置**：[`frontend/src/services/api/conversation.ts`](../../frontend/src/services/api/conversation.ts)，搜索 `const response = await fetch`，第 22–30 行（原样节选，非完整函数）。

```tsx
  const response = await fetch(`${API_BASE}/conversation`, {
    method: 'POST',
    headers: createJsonHeaders(token),
    body: JSON.stringify({
      ...request,
      stream: true,
    }),
    signal,
  });
```

`createJsonHeaders(token)` 添加内容类型和Bearer头；`JSON.stringify()` 才把JavaScript对象变成传输文本。服务端成功响应则持续读取，不像第一阶段登录那样直接 `response.json()` 得到一次性结果。

### 4.2 普通对话：固定阶段中有条件分支

来源：[`app/api/v1/endpoints/conversation.py`](../../app/api/v1/endpoints/conversation.py)，搜索 `async def conversation(`，第 97–197 行；[`app/services/conversation_service.py`](../../app/services/conversation_service.py)，搜索 `async def chat(`，第 75–206 行。

请求先经过 `auth_gateway` 取得用户身份，端点的Pydantic模型检查消息，再由 `check_message_security()` 检查输入。端点将服务返回的事件放进队列，`StreamingResponse` 从队列向浏览器输出。

【来源｜教学流程 P2-F02】根据普通对话端点和 `ConversationService.chat()` 整理，省略图片分支的细节。

```text
收到输入与conversation_id
  → 获取/创建会话，读取用户资料、历史和摘要
  → 保存用户消息
  → 意图识别 → 需要时准备RAG/联网上下文
  → 发出sources事件 → 构造回答消息 → 模型流式生成
  → 保存助手消息 → 发出done → 后台检查历史压缩
```

关键点：

1. 服务把处理顺序写在代码里。模型可以决定是否需要检索等内容，但这里没有运行主Agent的通用工具循环。
2. 浏览器只发送当前输入和会话ID，后端 `_initialize_context()` 读取历史；实验二就是验证这条链路。
3. 意图识别、查询改写、最终回答可能分别调用模型，所以一条用户消息不保证只用一次模型API。
4. 最终生成通过 `_generate_response()`，再到 `LLMOrchestrator.stream()`；其默认模型层是normal。Agent当前使用fast，不能只配置normal后认为两个模式都可用。
5. 结果通过 `_save_response()` 保存内容、来源、意图、处理步骤等；普通对话在await保存后才发done。评估、压缩等后台机制以后再展开。

来源定位：[`app/services/conversation_service.py`](../../app/services/conversation_service.py)，搜索 `async def _initialize_context(`，第 210–275 行；[`app/conversation/llm_orchestrator.py`](../../app/conversation/llm_orchestrator.py)，搜索 `class LLMOrchestrator`，第 9–34 行；[`app/services/conversation_service.py`](../../app/services/conversation_service.py)，搜索 `async def _save_response(`，第 707–757 行。

### 4.3 Agent：先建立会话、上下文与工具目录

来源：[`app/agent/service.py`](../../app/agent/service.py)，搜索 `async def chat(`，第 131–241 行；[`app/agent/context.py`](../../app/agent/context.py)，搜索 `async def build(`，第 49–133 行；[`app/agent/context.py`](../../app/agent/context.py)，搜索 `def build_messages(`，第 172–266 行。

`AgentService.chat()` 获取或创建用户会话，发session事件，然后让 `AgentContextBuilder.build()` 读取系统提示词、用户Profile/Instruction、历史摘要、近期消息和可用工具Schema。`build_messages()` 再把这些组合成模型消息。

本阶段不上传图片，消息主体通常按system、可选摘要、近期历史、当前user消息组织。保存过的Profile/Instruction会进入系统内容，所以推荐结果可能受到个性化背景影响。本阶段只观察两种请求流程，画像和长历史如何进入上下文、何时压缩留到第六阶段深入研究。

【来源｜模型输入示意 P2-J07】根据 `AgentContextBuilder.build_messages()` 整理的最小消息列表，省略真实系统提示词、用户ID、画像和历史。用于说明角色，不是完整模型请求，不能在浏览器的 `/agent/chat` Payload直接找到整份内容。

```json
[
  {"role":"system","content":"<项目提示词与当前用户上下文>"},
  {"role":"user","content":"请使用计算器计算 128 × 36，再使用日期时间工具告诉我今天的日期。"}
]
```

工具目录在启动时注册：`setup_agent_module()` 建立本地、MCP、子代理Provider并注册工具；`AgentHub` 按名称提供Schema和实例；`DefaultAgent` 继承 `BaseAgent`，核心执行逻辑在基类。计算器的注册名是calculator，与文件名、类名、函数名不需要完全相同。

来源：[`app/agent/__init__.py`](../../app/agent/__init__.py)，搜索 `def setup_agent_module(`，第 37–74 行；[`app/agent/registry/hub.py`](../../app/agent/registry/hub.py)，搜索 `def create_tool_executor(`，第 214–254 行；[`app/agent/agents/default.py`](../../app/agent/agents/default.py)，搜索 `class DefaultAgent`，第 11–20 行。

【来源｜源码 P2-C03】`AgentService.chat()` 创建模型调用器的原样节选。它使用的层级是fast，配置来自 `config.yml` 的 `llm.fast` 与环境中的对应Key；这里不展示密钥。

**源码位置**：[`app/agent/service.py`](../../app/agent/service.py)，搜索 `invoker = provider.create_invoker(`，第 225–228 行（原样节选，非完整函数）。

```python
            invoker = provider.create_invoker(
                llm_type="fast",
                streaming=streaming,
            )
```

### 4.4 模型为什么能提出工具调用

来源：[`app/llm/provider.py`](../../app/llm/provider.py)，搜索 `def _get_llm_with_model(`，第 188–202 行；[`app/llm/provider.py`](../../app/llm/provider.py)，搜索 `async def astream_with_tools(`，第 237–245 行。

`LLMInvoker` 按模型层选择模型，绑定 `tools` 描述，再调用模型流式API。模型看到[附录 P2-J04](#p2-j04)这样的Schema，可能返回工具调用，也可能直接返回文字。程序没有在这一层把“请用工具”的中文提示词转换成固定表达式。

**浏览器请求、模型调用、Python执行是三个不同动作**：浏览器选择工具；模型生成名称和参数；执行器真正调用方法。要查完整模型输入，以后可在这些边界使用断点，仅观察脱敏值；不要为了学习把完整Key或个人资料写入日志。

### 4.5 核心：`BaseAgent.run_streaming()` 的工具循环

来源：[`app/agent/agents/base.py`](../../app/agent/agents/base.py)，搜索 `async def run_streaming(`，第 234–387 行。

【来源｜教学流程 P2-F03】作者根据run_streaming及辅助方法编排的循环图，非框架自动生成图。图中的“循环”可能包含多次模型调用。

```mermaid
flowchart TD
    A[构造消息和可用工具Schema] --> B[流式调用模型]
    B --> C{收集到工具调用吗}
    C -->|有| D[合并参数片段并解析]
    D --> E[执行工具并发出调用和结果事件]
    E --> F[追加assistant工具调用和tool结果消息]
    F --> B
    C -->|没有| G[输出最终文字并发出done]
```

**步骤一：准备执行器。** `context.available_tools` 是选中工具的Schema，`AgentHub.create_tool_executor()` 根据名称取得实例，传入当前用户ID。模型不知道Python对象本身，只收到描述。

**步骤二：收集流式输出。** `run_streaming()` 在 `for iteration in range(self.max_iterations)` 中调用 `_stream_with_tools()`。文字立即转换为CONTENT块；工具参数片段先收集，等该次模型流结束再解析。

**步骤三：按index合并参数。** `_parse_streaming_tool_calls()` 根据片段的index累积id、name、args，然后 `json.loads()` 解析参数；一个网络块不一定含完整JSON。当前解析失败会记录警告并使用空参数字典，后续工具可能失败。

来源：[`app/agent/agents/base.py`](../../app/agent/agents/base.py)，搜索 `def _parse_streaming_tool_calls(`，第 469–522 行。

**步骤四：发出调用并执行。** `_execute_tool_call()` 对普通工具走执行器，对子代理另有事件处理。本阶段只用普通本地工具。

【来源｜源码 P2-C04】`ToolExecutor.execute()` 的关键原样节选。函数前面会查找工具，下面负责解析参数并自动补入用户ID，最终调用工具的安全包装。搜索 `parsed_args` 定位；非完整函数。

**源码位置**：[`app/agent/tools/base.py`](../../app/agent/tools/base.py)，搜索 `parsed_args = tool.parse_arguments(arguments) or {}`，第 209–215 行（原样节选，非完整函数）。

```python
        parsed_args = tool.parse_arguments(arguments) or {}
        parsed_args = dict(parsed_args)
        if self.user_id and "user_id" not in parsed_args:
            parsed_args["user_id"] = self.user_id
        if event_handler and tool_name.startswith("subagent_"):
            parsed_args["event_handler"] = event_handler
        return await tool.safe_execute(**parsed_args)
```

用户ID通常由执行器补入，不需要让浏览器在每个数学参数里写它。计算器和日期工具接收 `**kwargs`，能忽略额外身份参数。`safe_execute()` 捕获异常，返回带success/error的 `ToolResult`，并不保证所有工具结果都会成功。

**步骤五：计算器真正执行。** `CalculatorTool.execute()` 使用限制了内建对象的eval和一个数学函数字典执行表达式。数学计算由Python完成，模型负责提出表达式和解释返回结果。

【来源｜源码 P2-C05】计算器执行与成功结果的原样节选，非整个工具定义。

**源码位置**：[`app/agent/tools/common/calculator.py`](../../app/agent/tools/common/calculator.py)，搜索 `result = eval(expression`，第 55–59 行（原样节选，非完整函数）。

```python
            result = eval(expression, {"__builtins__": {}}, safe_dict)

            return ToolResult(
                success=True, data={"expression": expression, "result": result}
            )
```

这是当前项目的受限eval实现，不等于已经证明它适合作为任意不可信Python代码的完整沙箱。本阶段只输入明确的算术表达式，安全性深入分析留到第八阶段。

日期工具在 `DateTimeTool.execute()` 中通过 `ZoneInfo(timezone)`、`datetime.now(tz=tz)` 和 `strftime(format)` 生成结果，而不是让大模型猜今天日期。

来源：[`app/agent/tools/common/datetime.py`](../../app/agent/tools/common/datetime.py)，搜索 `async def execute(`，第 42–76 行。

**步骤六：把结果交回模型，而不是只显示到页面。** `_append_tool_messages_streaming()` 追加assistant工具调用记录，再追加role为tool的结果；工具结果与调用通过同一个调用ID关联。

【来源｜模型回填消息示意 P2-J08】根据 `_append_tool_messages_streaming()` 构造，表示[附录 P2-J05](#p2-j05)调用之后追加的tool消息，不是SSE事件、数据库API响应或真实抓包。`content` 是JSON字符串，因此有转义引号。

来源：[`app/agent/agents/base.py`](../../app/agent/agents/base.py)，搜索 `def _append_tool_messages_streaming(`，第 567–612 行。

```json
{
  "role": "tool",
  "tool_call_id": "<与assistant调用相同的调用ID>",
  "name": "calculator",
  "content": "{\"expression\": \"128 * 36\", \"result\": 4608}"
}
```

下一轮模型看到该结果后，可能继续调用工具，也可能生成“结果是4608”的回答。**工具结果必须进入消息历史，才能成为模型下一步决策的依据。** 用户在页面看到一个工具结果，并不是模型已自动获得该结果的充分条件，这里有明确回填代码。

**步骤七：结束与上限。** 有工具时，某一轮模型流没有工具调用，就发出finish轨迹和DONE；没有工具Schema时直接流式回答后结束。默认Agent配置的最大迭代数是10，但不是10条文字或10个事件。同一轮可有多个调用。当前流式循环耗尽上限没有统一补发“达到上限”的DONE分支；如果流结束却无done，需要结合日志检查，不能把所有提前结束都解释成正常完成。

来源：[`app/agent/__init__.py`](../../app/agent/__init__.py)，搜索 `def _register_default_agent(`，第 81–97 行；[`app/agent/agents/base.py`](../../app/agent/agents/base.py)，搜索 `async def run_streaming(`，第 234–387 行。

### 4.6 内部AgentChunk如何变成浏览器事件

`BaseAgent` 返回 `AgentChunk`，`AgentService.chat()` 根据类型转换：CONTENT变text，TOOL_CALL变tool_call，TOOL_RESULT变tool_result，TRACE变trace，ERROR变error，DONE变done。不要把Python数据类的字段与网络事件字段视为完全相同。

【来源｜源码 P2-C06】`AgentService._format_event()` 尾部原样节选，说明事件如何包成SSE。前面做字符串截断与序列化清理，所以超长内容不一定原样送到浏览器。

**源码位置**：[`app/agent/service.py`](../../app/agent/service.py)，搜索 `truncated_data = _truncate_value(data, truncate_threshold)`，第 628–631 行（原样节选，非完整函数）。

```python
        truncated_data = _truncate_value(data, truncate_threshold)
        safe_data = _sanitize_value(truncated_data)
        payload = {"type": event_type, **safe_data}
        return f"data: {json.dumps(payload, ensure_ascii=False, default=str)}\n\n"
```

这里 `{ "type": event_type, **safe_data }` 把类型放到顶层，故Agent事件不是统一 `{"type": ..., "data": ...}` 的嵌套。普通对话的intent等事件则确实有data字段，需要逐类看发送实现。

### 4.7 浏览器如何一边接收一边显示

两种流式封装使用 `response.body.getReader()`、`TextDecoder` 和buffer。读取的网络分块可能把一条JSON拆成两半，也可能含多条事件；不能对每个原始分块直接JSON.parse。

【来源｜源码 P2-C07】`streamAgentChat()` 中的原样节选，展示“先缓冲完整行，再解析data内容”。这里的 `yield` 是JavaScript异步生成器交给Hook的数据，不是再次发HTTP请求。

**源码位置**：[`frontend/src/services/api/agent.ts`](../../frontend/src/services/api/agent.ts)，搜索 `buffer += decoder.decode(value, { stream: true });`，第 175–187 行（原样节选，非完整函数）。

```tsx
      buffer += decoder.decode(value, { stream: true });
      const lines = buffer.split('\n');
      buffer = lines.pop() || '';

      for (const line of lines) {
        if (line.startsWith('data: ')) {
          try {
            const data = JSON.parse(line.slice(6));
            yield data as SSEEvent;
          } catch (e) {
            console.warn('Failed to parse SSE event:', line);
          }
        }
```

`useAgent.sendMessage()` 消费事件：tool_call/tool_result/trace经过 `transformEventToTraceStep()` 进入消息trace；text追加到content；done结束流式状态并用正式session ID替换临时标识。session事件虽然提前到达，当前Hook主要在done时做ID切换。

对应普通Hook则处理intent、thinking、sources、text、done，最后记录conversation ID。收到文字片段时两者都做“旧内容 + 新内容”，因此能形成流式气泡。

来源：[`frontend/src/hooks/useAgent.ts`](../../frontend/src/hooks/useAgent.ts)，搜索 `switch (event.type)`，第 415–496 行；[`frontend/src/hooks/useConversation.ts`](../../frontend/src/hooks/useConversation.ts)，搜索 `switch (event.type)`，第 390–490 行；[`frontend/src/components/agent/AgentThinkingBlock.tsx`](../../frontend/src/components/agent/AgentThinkingBlock.tsx)，搜索 `export function AgentThinkingBlock`，第 33–176 行。

### 4.8 历史：浏览器、模型和数据库里的消息不是一回事

| 数据层 | 典型内容 | 本阶段如何看 |
| --- | --- | --- |
| 浏览器POST | 当前message、会话ID、选择工具名称 | Network的Payload |
| 模型messages | system、历史、user、assistant工具调用、tool结果 | 看消息构造和回填源码，不在POST Payload直接找全部历史 |
| 数据库记录 | 用户消息、助手消息、工具调用/结果、轨迹、来源等 | 历史接口的响应及Repository/Model源码 |

普通对话使用 `conversations`、`messages` 表，经 `ConversationRepository` 读写；Agent使用 `agent_sessions`、`agent_messages`，经 `AgentRepository` 读写。两条路径的ID和历史接口不能混用，也不意味着模式切换会自动共享同一会话历史。

AgentService会保存用户消息、中间assistant调用、tool结果、最终助手回答与trace。`useAgent.selectSession()` 读取历史后过滤一些空助手消息，再交给 `mapHistoryToMessages()` 转换；最终气泡上的trace不是只有当前网页内存里才存在。

来源：[`app/agent/service.py`](../../app/agent/service.py)，搜索 `# 8. 保存消息`，第 381–479 行；[`app/agent/database/repository.py`](../../app/agent/database/repository.py)，搜索 `async def save_message(`，第 156–197 行；[`app/agent/database/models.py`](../../app/agent/database/models.py)，搜索 `class AgentMessageModel`，第 78–139 行；[`frontend/src/hooks/useAgent.ts`](../../frontend/src/hooks/useAgent.ts)，搜索 `const history = await getAgentSessionHistory(id, token);`，第 623–634 行；[`app/database/models.py`](../../app/database/models.py)，搜索 `class ConversationModel`，第 68–108 行。

**保存时机差异要记住**：普通对话先await保存助手回复再发done；Agent在处理DONE块时先发done，随后才走保存用户、中间调用、结果和最终消息的代码。前端显示完成、HTTP响应结束、数据库保存完成，是需要分别核对的时刻。

## 5. 排查时按层定位，不要只看最后一句回答

| 现象 | 检查顺序 |
| --- | --- |
| 普通对话正常，Agent报模型错误 | Agent用fast层；确认该层接口、权限、工具调用支持，不只检查normal |
| 回答4608但没有轨迹 | 检查SSE是否有tool_call/tool_result；模型可能直接计算回答，不能算工具实验通过 |
| 已取消工具却仍调用别的 | 检查实际selected_tools、自动选择行为，以及是否把空数组转换成省略字段 |
| tool_result失败但最后回答正常 | 读success/error；模型可能仍继续组织回答，不要用最终文字掩盖执行失败 |
| 日期差8小时 | 检查模型是否传Asia/Shanghai；工具默认UTC |
| 一直显示生成中或无done | 看后端日志、错误事件、模型响应、循环上限；200不保证完成 |
| 刷新读不到最新Agent消息 | 等原POST完全结束后再查，确认保存日志和历史GET，不只看done |
| 普通追问没记住 | 检查是否同一conversation_id、历史读取与构造；再考虑模型未遵循上下文 |
| 回答几乎一次显示完 | 看Content-Type与事件流；短内容或缓冲可使视觉上不像分块，不直接认定非流式 |

本文不要求打开联网搜索、图片生成或子代理来“补救”基础实验。完整RAG、上下文压缩、子代理协作、统计评估和安全策略分别留到后续阶段，避免同时引入过多变量。

## 6. 完成清单、自查与实际体验记录

**本阶段完成标准**：能用两条业务链路解释刚才的操作——普通对话由 `ConversationService.chat()` 按预设阶段识别意图、按需检索并生成回答；Agent由 `BaseAgent.run_streaming()` 让模型决定调用、程序执行工具，再通过 `_append_tool_messages_streaming()` 将结果加入下一轮模型消息。找到请求只是观察手段，能找到并解释“结果回填”的代码才算读懂核心循环。

### 6.1 完成清单

- [ ] 找到 `/chat` 和 `/agent`，知道各自POST接口与会话ID字段。
- [ ] 用鸡蛋和番茄的问题及十分钟追问完成普通对话，记录意图、检索分支和第二轮ID。
- [ ] 只给calculator和datetime两个工具，完成原路线的组合任务。
- [ ] 核对计算器结果4608、日期结果及实际时区，记录真实轨迹。
- [ ] 能解释空工具选择为什么不能等价于禁用工具。
- [ ] 区分浏览器Payload、工具Schema、模型工具调用、Python结果、SSE。
- [ ] 等响应结束后刷新两个模式，核对各自历史和轨迹。
- [ ] 能对比ConversationService预设阶段与BaseAgent工具循环，指出结果再次进入模型的 `_append_tool_messages_streaming()`。
- [ ] 未把示意JSON当作项目文件，未把动态占位符当作有效ID。

### 6.2 自查题

1. 为什么普通对话也可能有意图识别和检索，但仍不等于主Agent的工具循环？
2. 谁决定浏览器请求里的selected_tools？谁生成expression？谁真正计算？
3. 为什么新会话的Payload可能没有ID，也没有images字段？
4. 在浏览器能否直接看到模型的完整messages？为什么？
5. 工具Schema里的parameters与实际arguments是什么关系？
6. arguments为什么有时是字符串，有时是对象？流式片段在哪合并？
7. calculator结果为什么在SSE里可能要读result.result？
8. 工具结果如何进入下一轮模型上下文？tool_call_id有什么用？
9. 哪些事件来自AgentService，哪些来自ConversationService？data字段是否统一存在？
10. 为什么TCP/HTTP读取的一块数据不等于一条完整事件？
11. 浏览器显示完成后，Agent消息是否一定已经全部保存？
12. 如果点击停止，后端任务和模型用量是否必然停止？源码依据在哪里？
13. 工具事件的iteration与模型请求次数能否直接画等号？
14. 本阶段的两种聊天分别使用哪些配置层，哪个函数决定的？

### 6.3 由你填写的实验记录

以下是作者编排的空记录表，不是已执行结果。日期、工具调用ID和时刻由真实运行产生；可只记录ID末几位用于自己比对，不记录凭据。

| 实验 | 我实际输入/设置是否一致 | 请求与ID观察 | 真实事件/结果 | 是否符合预期 | 问题与源码定位 |
| --- | --- | --- | --- | --- | --- |
| 普通首轮（必做一） | 待填写 | 待填写 | 待填写 | 待填写 | 待填写 |
| 同会话追问（必做二） | 待填写 | 待填写 | 待填写 | 待填写 | 待填写 |
| Agent组合任务（必做三） | 待填写 | 待填写 | 待填写 | 待填写 | 待填写 |
| 刷新历史（必做四） | 待填写 | 待填写 | 待填写 | 待填写 | 待填写 |

我的复述练习：从“按下发送”开始，分别用自己的话写出普通对话和Agent如何得到回答，再指出每一份JSON的发送方、接收方和来源函数。

来源与阅读顺序已经给出，但不用第一遍读完全部Hook缓存逻辑。先追“发送→模型→工具→回填→显示”的主链路，再用历史实验回看存储和恢复。

### 6.4 下一阶段

第三阶段将先在饮食页面手动创建计划和记录，再让Agent访问同一份业务数据。届时复用这里学到的证据标准：不仅看AI说“已记录”，还要看工具结果、数据库写入与页面实际变化。

<a id="appendix-a"></a>

## 附录 A：请求与模型数据详解（第二遍选读）

本附录保留原第3节的详细资料。第一次先完成正文第3节的计算器观察，不必先读完这里。普通对话请求、工具描述、模型侧数据、完整事件格式及源码来源都在下面，供第二遍结合第4节核对。

### A.1 先建立一个清晰的观察顺序

1. F12打开Network，开启Preserve log；清空旧请求。
2. 使用Fetch/XHR过滤，普通对话搜索 `conversation`，Agent搜索 `agent/chat`，工具列表搜索 `agent/tools`。
3. 发送一个实验提示词。点击请求，先看Headers中的方法、URL、状态码和Authorization；再看Payload。
4. 响应类型是 `text/event-stream`，浏览器可能提供EventStream面板；没有时查看Response。运行期间不同浏览器可能延迟展示内容，等响应结束后再看，不据此猜测后端没发送。
5. 普通HTTP错误可能在建立SSE前就返回4xx；SSE建立成功后，HTTP200也不等于全部业务成功，要继续读事件。
6. 记录字段名、工具名、状态和动态ID即可，不粘贴真实Token、API密钥或整份含凭据的请求。

| 接口 | 触发操作 | 关键观察 |
| --- | --- | --- |
| `POST /api/v1/conversation` | 普通对话发送 | message、conversation_id、stream；intent/text/done |
| `POST /api/v1/agent/chat` | Agent发送 | selected_tools、session_id、agent_name；tool_call/tool_result |
| `GET /api/v1/agent/tools` | 工具选择器加载 | servers及每个server的tools，名称来自注册工具 |
| `GET /api/v1/conversation` | 普通会话列表 | 列表及分页参数 |
| `GET /api/v1/conversation/<ID>` | 普通历史恢复 | messages |
| `GET /api/v1/agent/sessions` | Agent会话列表 | sessions、分页信息 |
| `GET /api/v1/agent/session/<ID>/messages` | Agent历史恢复 | messages及轨迹字段 |

浏览器显示的请求URL通常仍在5173端口，因为前端相对地址经Vite代理发往8000端口。接口根前缀由前端常量与后端 `API_V1_STR` 对齐。

来源定位：[`frontend/src/services/api/conversation.ts`](../../frontend/src/services/api/conversation.ts)，搜索 `export async function* streamConversation(`，第 17–39 行；[`frontend/src/services/api/agent.ts`](../../frontend/src/services/api/agent.ts)，搜索 `export async function* streamAgentChat(`，第 124–146 行；[`app/api/v1/endpoints/agent.py`](../../app/api/v1/endpoints/agent.py)，搜索 `async def get_agent_session_messages(`，第 512–554 行。

### A.2 普通对话首轮请求：JSON是浏览器发给后端的数据

<a id="p2-j01"></a>

【来源｜浏览器请求体示例 P2-J01】对应实验一的 `POST /api/v1/conversation`；在Network → Payload查看。前端 `useConversation.sendMessage()` 组装对象，`streamConversation()` 追加 `stream: true` 并序列化；后端 `ConversationRequest` 接收。以下按实验输入构造，不是实际抓包，也不需要保存成文件。

来源代码：[`frontend/src/hooks/useConversation.ts`](../../frontend/src/hooks/useConversation.ts)，搜索 `for await (const event of streamConversation({`，第 379–390 行；[`frontend/src/services/api/conversation.ts`](../../frontend/src/services/api/conversation.ts)，搜索 `export async function* streamConversation(`，第 17–39 行；[`app/api/v1/endpoints/conversation.py`](../../app/api/v1/endpoints/conversation.py)，搜索 `class ConversationRequest(`，第 57–84 行。

```json
{
  "message": "我只有鸡蛋和番茄，可以做什么？",
  "stream": true
}
```

`message` 来自输入框；`stream` 由请求封装设置。新会话没有已有ID，关闭联网搜索且无图片时，可选字段是 `undefined`，`JSON.stringify()` 会省略对象中的这些字段，因此请求不一定出现 `conversation_id: null`、`images: []` 或 `extra_options: {}`。

<a id="p2-j02"></a>

【来源｜浏览器请求体示例 P2-J02】对应实验二，同一POST的Payload；生成与接收代码同P2-J01。`<普通会话ID>` 要替换为实验一 `done` 事件或URL中的实际ID，本例只是字段示意，不能原样作为有效请求。

```json
{
  "message": "如果只有十分钟，应该怎么安排？",
  "conversation_id": "<普通会话ID>",
  "stream": true
}
```

这里没有把全套历史消息放进浏览器请求体。服务器通过ID和当前身份读取历史，再构造模型消息。若你的实际Payload多出字段，以实际前端状态和源码为准，不为了匹配示例而手改请求。

### A.3 Agent请求：工具选择仍然不是工具参数

<a id="p2-j03"></a>

【来源｜浏览器请求体示例 P2-J03】对应实验三的 `POST /api/v1/agent/chat`，查看Payload。`AgentChatInput.handleSend()` 把选择交给 `useAgent.sendMessage()`，后者指定 `agent_name: 'default'`，最终由 `streamAgentChat()` 序列化；后端由 `AgentChatRequest` 接收。此示例对应必做实验三：新会话、无图片、只选择calculator和datetime的教学形状。

来源代码：[`frontend/src/hooks/useAgent.ts`](../../frontend/src/hooks/useAgent.ts)，搜索 `for await (const event of streamAgentChat({`，第 404–415 行；[`app/api/v1/endpoints/agent.py`](../../app/api/v1/endpoints/agent.py)，搜索 `class AgentChatRequest(`，第 124–144 行。

```json
{
  "message": "请使用计算器计算 128 × 36，再使用日期时间工具告诉我今天的日期。",
  "agent_name": "default",
  "stream": true,
  "selected_tools": ["calculator", "datetime"]
}
```

浏览器告诉服务器“允许使用计算器和日期工具”，没有直接提交 `expression` 或 `timezone`。`expression` 是模型看到工具描述之后生成的参数，两者处于不同链路。

可选A只选择calculator，可选B只选择datetime，替换为各自的完整提示词；它们用于拆分排查，不替代必做实验三。续聊使用已有 `session_id`，而不是普通对话的 `conversation_id`。`agent_name` 是Agent配置标识，不是模型ID。

【来源｜源码 P2-C01】以下是工具输入组件真正的空选择处理。打开来源，搜索 `handleSend`；原样节选，保留原缩进，非完整函数。它解释了为什么空数组不能通过当前界面可靠表达“不给任何工具”。

**源码位置**：[`frontend/src/components/agent/AgentChatInput.tsx`](../../frontend/src/components/agent/AgentChatInput.tsx)，搜索 `const handleSend =`，第 63–72 行（原样节选，非完整函数）。

```tsx
  const handleSend = () => {
    if ((input.trim() || images.length > 0) && !disabled && !isStreaming) {
      onSend(
        input,
        selectedTools.length > 0 ? selectedTools : undefined,
        images.length > 0 ? images : undefined
      );
      setInput('');
      setImages([]);
      imagePreviewUrls.forEach(url => URL.revokeObjectURL(url));
```

后端默认 `selected_tools=None`，上下文构造将其交给 `AgentHub.get_tool_schemas()`；`names is None` 分支聚合全部Provider的Schema。有关工具“全部”和“空”的意义，要沿前后端完整链路判断，不能只看模型配置中的 `tools=[]`。

### A.4 工具Schema：告诉模型可用能力，不是已经执行了工具

主实验同时开放计算器和日期工具；这里为便于阅读，只展开其中计算器的Schema，不表示主实验只允许一个工具。

<a id="p2-j04"></a>

【来源｜模型侧Schema示例 P2-J04】根据 `CalculatorTool.name/description/parameters` 和 `BaseTool.to_openai_schema()` 组合生成，属于后端交给模型的工具描述。浏览器 `/agent/tools` 返回的是面向界面的分组工具信息，不保证与下面的模型Schema外形相同。此块为按源码构造的完整计算器Schema示例，不是F12抓到的模型请求。

来源：[`app/agent/tools/common/calculator.py`](../../app/agent/tools/common/calculator.py)，搜索 `class CalculatorTool(`，第 16–43 行；[`app/agent/tools/base.py`](../../app/agent/tools/base.py)，搜索 `def to_openai_schema(`，第 77–95 行。

```json
{
  "type": "function",
  "function": {
    "name": "calculator",
    "description": "执行数学计算，支持常见函数与表达式。",
    "parameters": {
      "type": "object",
      "properties": {
        "expression": {
          "type": "string",
          "description": "数学表达式，例如 '2 + 3 * 4' 或 'math.sqrt(16)'"
        }
      },
      "required": ["expression"]
    }
  }
}
```

`name` 帮助程序定位工具，`description` 帮助模型选择，`parameters` 告诉模型应生成哪些参数。描述和Schema都不会自动运行Python代码。

### A.5 模型调用与执行结果：浏览器看见的是转换后的事件

<a id="p2-j05"></a>

【来源｜模型侧调用示意 P2-J05】根据 `BaseAgent` 解析调用及 `_append_tool_messages_streaming()` 采用的函数调用结构整理。表示模型可能提出的计算器调用；不是浏览器的POST Payload，也不是一次真实模型响应。模型API与LangChain转换前后的外形可能不同，此处展示项目回填时使用的OpenAI式函数结构。

来源：[`app/agent/agents/base.py`](../../app/agent/agents/base.py)，搜索 `def _append_tool_messages_streaming(`，第 567–612 行。

```json
{
  "id": "<调用ID>",
  "type": "function",
  "function": {
    "name": "calculator",
    "arguments": "{\"expression\": \"128 * 36\"}"
  }
}
```

注意这里 `arguments` 是包含JSON文本的字符串。流式阶段参数还可能分多片到达；程序拼接后解析为字典，提供给Python执行器。浏览器SSE中的 `arguments` 已经可以是对象，不能把这两种表示误认为矛盾。

<a id="p2-j06"></a>

【来源｜Python结果数据示例 P2-J06】实验三中 `CalculatorTool.execute(expression='128 * 36')` 成功时放入 `ToolResult.data` 的数据。按源码计算规则整理，没有实际调用接口；不是完整 `ToolResult` 对象，不包含外层success/error字段。浏览器事件会把它放进 `result`。

来源：[`app/agent/tools/common/calculator.py`](../../app/agent/tools/common/calculator.py)，搜索 `async def execute(`，第 36–64 行。

```json
{
  "expression": "128 * 36",
  "result": 4608
}
```

这解释了成功事件中为什么可能要查看 `event.result.result`：外层result是事件载荷，内层result是计算器结果字段。

### A.6 SSE：一个请求里陆续返回多条事件

<a id="p2-s01"></a>

【来源｜SSE教学示意 P2-S01】对应实验三的Agent POST响应。发送位置：`AgentService.chat()` 的session、tool_call、tool_result、text、done分支，以及 `_format_event()`；接收位置：`streamAgentChat()` 和 `useAgent.sendMessage()`。看同一POST的EventStream/Response，而不是找多个工具HTTP接口。本例选择一条可能的双工具成功轨迹，省略trace事件；日期工具结果只保留datetime和timezone字段，文字、ID、时区、日期与时长均为示意或占位，不是实际运行值。

来源：[`app/agent/service.py`](../../app/agent/service.py)，搜索 `async def chat(`，第 131–393 行；[`app/agent/service.py`](../../app/agent/service.py)，搜索 `def _format_event(`，第 610–632 行；[`frontend/src/hooks/useAgent.ts`](../../frontend/src/hooks/useAgent.ts)，搜索 `switch (event.type)`，第 415–496 行。

```text
data: {"type":"session","session_id":"<Agent会话ID>","title":null}

data: {"type":"tool_call","id":"<调用ID>","name":"calculator","arguments":{"expression":"128 * 36"},"iteration":0}

data: {"type":"tool_result","name":"calculator","success":true,"result":{"expression":"128 * 36","result":4608},"error":null,"iteration":0}

data: {"type":"tool_call","id":"<日期调用ID>","name":"datetime","arguments":{"timezone":"<模型实际选择的时区>"},"iteration":1}

data: {"type":"tool_result","name":"datetime","success":true,"result":{"datetime":"<实际返回的日期时间>","timezone":"<实际返回的时区>"},"error":null,"iteration":1}

data: {"type":"text","content":"示例：计算结果是4608，今天的日期根据日期工具结果汇总。"}

data: {"type":"done","session_id":"<Agent会话ID>","thinking_duration_ms":null,"answer_duration_ms":null,"iterations":2}

```

逐项解释：

- `session` 提供会话信息；当前实现不应凭接口旧注释假定它一定含 `agent_name`。
- `tool_call` 表示决定调用，参数来自模型；不是用户点击了一个直接执行的工具按钮。
- `tool_result` 来自程序执行。当前发送给浏览器的该事件不含 `tool_call_id`，内部保存的工具事件则有；不能把内部记录字段全部照搬到SSE示例。
- `text` 是回答片段，可能出现多次，也可能在工具调用之前出现。
- `done` 的ID与时长由服务生成，示例用null表示不提供真实计时；`iterations: 2` 仅是一种“调工具后再回答”的可能情况，不是所有请求固定值。
- 每条事件以空行分隔，`data:` 后面才是可解析的JSON。整个文本块不是一份合法的独立JSON文档。

<a id="p2-s02"></a>

【来源｜SSE教学示意 P2-S02】对应实验一普通对话的POST响应，按 `ConversationService.chat()` 的实际发送字段整理。接收位置是 `streamConversation()` 与 `useConversation.sendMessage()`。示例假设本次识别为食谱查询、尝试检索但没有命中文档，因此sources为空；具体意图、分支和措辞必须看实际运行，不承诺必定检索或必定不检索。

来源：[`app/services/conversation_service.py`](../../app/services/conversation_service.py)，搜索 `async def chat(`，第 75–206 行。

```text
data: {"type":"intent","data":{"need_rag":true,"intent":"recipe_search","reason":"示例：用户询问鸡蛋和番茄可以做什么"}}

data: {"type":"thinking","content":"示例：正在检索菜谱；本次未找到直接相关资料"}

data: {"type":"sources","data":[]}

data: {"type":"text","content":"示例：可以考虑番茄炒蛋；本次没有检索来源，下面是一般做法建议。"}

data: {"type":"done","conversation_id":"<普通会话ID>"}

```

普通对话的thinking事件是程序生成的处理步骤，不是模型完整的内部思维。`sources: []` 表示没有附加来源，不等于模型一定没有回答。真实事件可多可少，图片、联网等分支会改变轨迹。

| 事件 | 本阶段主要来源 | 前端用途 |
| --- | --- | --- |
| session | AgentService | 提供会话信息，当前useAgent主要在done时切换正式ID |
| intent、thinking | ConversationService | 显示意图和程序步骤 |
| tool_call、tool_result、trace | AgentService转换内部AgentChunk | 构建轨迹与执行详情 |
| text | 两种服务 | 把片段追加到助手气泡 |
| sources | 普通对话服务 | 展示可引用来源 |
| done | 两种服务 | 标记完成、获取正式会话ID |
| error | AgentService等错误路径 | 展示业务错误；不是每种后端异常都会稳定转成该事件 |

`HTTP 200` 只说明响应已建立。还要看error事件、工具success/error、流是否正常结束；后台任务如果异常后仅记录日志并结束队列，也可能没有你期待的done。反过来，收到done也不自动证明Agent后续数据库保存已完成。
