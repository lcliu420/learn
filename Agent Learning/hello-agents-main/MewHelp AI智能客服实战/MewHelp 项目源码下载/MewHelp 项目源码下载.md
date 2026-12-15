# MewHelp 项目源码下载



下载源码压缩包，解压后按下面的步骤配置和运行。



|项|要求|说明|
|---|---|---|
|Python|3\.12\+|依赖用 [uv ](https://docs.astral.sh/uv/)管理，装好 uv 就行，Python 它会自己下，不用你手动建虚拟环境|
|Docker|Docker Desktop / Colima / Docker Engine|跑 MySQL、Milvus、MinIO、etcd，ch09 的 Langfuse 观测栈也走 Docker|
|内存|主链路 8G，做到 ch09 建议 16G|主栈四个容器约 3\-4G，Langfuse 观测栈又是六个容器，ClickHouse 最吃内存|
|磁盘|10G 以上|光 Docker 镜像就 5G 左右，ch10 的 torch 依赖又是几个 G|
|显卡|不需要|只有 ch10 微调用得上，没显卡走 CPU 也能训完，十几二十分钟的事|

## 按你的系统先把环境备齐

整套项目用 Makefile 驱动，启动脚本是 bash 写的，所以三个系统的差别只在这一步，备齐之后后面所有命令三个系统完全一样。

**macOS**

```Bash
brew install uv make      # make 一般系统自带，没有再装
```

Docker 用 Docker Desktop 或者 Colima， `make dev` 会自动帮你把 Colima 拉起来。

**Linux**

```Bash
curl -LsSf https://astral.sh/uv/install.sh | sh
sudo apt install make     # 或 yum install make
```

Docker Engine 装好之后确认一下 `docker compose version` 能出版本号。

**Windows（两条路，任选一条）**

第一条， **WSL2，推荐走这条 **。装好 WSL2 和 Ubuntu，在 Docker Desktop 的设置里打开 WSL integration，然后在 Ubuntu 里按上面 Linux 那套装 uv 和 make。项目源码解压到 WSL 的文件系统里（比如 `~/mewhelp` ），别放在 `/mnt/c/` 下面，跨文件系统读写会慢很多。这条路后面所有命令跟 Linux 一模一样，踩坑最少。

第二条， **Git Bash **。装 [Git for Windows ](https://git-scm.com/download/win)，再单独装一个 make，Git Bash 是不带 make 的：

```PowerShell
winget install ezwinports.make     # 或者 scoop install make / choco install make
```

装完 **在 Git Bash 里操作，不要用 PowerShell **。PowerShell 跑不了 `make` ，也不支持 `<` 输入重定向， `.sh` 脚本更是执行不了。实在只想用 PowerShell 的话，看文末那一节的替代命令。

## 第一步：装依赖

```Bash
uv sync
```

第一次跑会先下载 Python（ `pyproject.toml` 里写的是 `requires-python = ">=3.12"` ，uv 会取当前最新的稳定版，眼下装到的是 3\.13），再装两百多个包，几分钟没输出是正常的，别当它卡死了。这一步先跑一遍的好处是，依赖有问题当场就报出来，不会等到启动那步才发现。

## 第二步：配置 \.env

```Bash
cp .env.example .env
```

打开 `.env` ，要填的是三个 key 位。去 [\[硅基流动\] ](https://siliconflow.cn/)注册一个账号，在控制台建一个 API Key， **三个 key 位填同一个值就行 **，注册就送额度，够跑完这门课。

```Bash
CHAT_BASE_URL=https://api.siliconflow.cn/v1CHAT_MODEL=deepseek-ai/DeepSeek-V4-FlashCHAT_API_KEY=sk-xxxEMBED_API_KEY=sk-xxx        # 嵌入 BAAI/bge-m3RERANK_API_KEY=sk-xxx       # 重排 BAAI/bge-reranker-v2-m3
```

去 [硅基流动 ](https://siliconflow.cn/)注册一个账号，在控制台建一个 API Key 贴进去就行，注册就送额度，够跑完这门课。

聊天的 `DeepSeek-V4-Flash` 、ch03 的 `bge-m3` 嵌入、ch04 的 `bge-reranker-v2-m3` 重排，三样都托管在硅基流动，所以一个账号够用。分成三组是为了让你随时能单独换掉其中任何一个，不牵动另外两个。地址那两行（ `EMBED_BASE_URL` / `RERANK_BASE_URL` ）代码里有默认值，不用填。

几件事说明一下：

- 应用直连上游，没有网关进程。地址、模型名、密钥全在 `.env` ， **换模型只改 ****`.env`** **，应用代码一行不用动**

- `CHAT_MODEL` 必须写上游认的真实模型名。同一个 DeepSeek V4 Flash，在硅基流动上叫 `deepseek-ai/DeepSeek-V4-Flash` ，在 DeepSeek 官方叫 `deepseek-v4-flash` ，写错了上游会回一句 `Model does not exist`

- `CHAT_MODEL` / `CHAT_BASE_URL` / `CHAT_API_KEY` 这三项没有代码默认值，漏填会在启动时直接报 `Field required` 并指出是哪一项，不会等到第一次调模型才抛一个看不懂的 401。 `DATABASE_URL` 和 `TEST_DATABASE_URL` 保持注释状态就好， `app/config.py` 里的默认值跟注释掉的值完全一样

### 想换成别的模型（选做）

默认配好的是硅基流动上的 `DeepSeek-V4-Flash` ，不用动也能跑完全程。要换别家，改 `.env` 里三行就够：

```Bash
# 换成 DeepSeek 官方CHAT_BASE_URL=https://api.deepseek.com/v1CHAT_MODEL=deepseek-v4-flashCHAT_API_KEY=sk-你在 DeepSeek 官方建的 key
```

```Bash
# .env
CHAT_MODEL=deepseek-chat
```

改完 `make dev` 重启即可。典型报错就一个： `Model does not exist` 说明 `CHAT_MODEL` 不是这个上游认的名字，同一个模型在不同平台上的 id 常常不一样，去上游的文档里对一下。

还有一点值得留意： **有些中转端点不校验模型名，你传什么它都用自己的默认模型应答 **。这种情况下你以为在用 A，实际跑的可能是 B。想确认到底是谁在干活，直接问它「你是什么模型」。

## 第三步：起数据库，灌测试数据

```Bash
docker compose up -d              # 起 MySQL / etcd / MinIO / Milvus
```

**建表不用你操心 **。 `sql/` 目录整个挂进了 MySQL 的初始化目录，容器首次启动会按文件名顺序把 ch02 到 ch10 的建表脚本全跑一遍，表建好、ch02 和 ch03 的种子数据也一并灌进去了。

等三十秒左右，确认一下表都在：

```Bash
docker exec -i mewhelp-mysql mysql -uroot -proot mewhelp -e "SHOW TABLES;"
```

灌一遍测试数据（种子脚本是幂等的，重复跑不会出问题）：

```Bash
make seed         # ch02 FAQ,query_faq 的数据源
make seed-conv    # ch03 历史会话(挖知识用)
```

订单和物流不在数据库里，它们是 `app/tools/business.py` 按 user\_id 稳定生成的模拟数据，不落库。所以你在 MySQL 里找不到 orders 表是正常的，也不用找。这么设计是为了让你随便用什么 user\_id 都立刻有订单可查，名下必有 1001 和 2002 两笔演示单，报一个别的号（比如 9999）就会被归属校验挡下来，正好看拦截效果。

> 只有一种情况需要手动 apply 建表脚本：你之前跑过老版本、MySQL 数据卷已经存在，那次初始化没包含新章节的表。这时候按章补，比如 `docker exec -i mewhelp-mysql mysql --default-character-set=utf8mb4 -uroot -proot mewhelp < sql/ch09-ddl.sql` 。已经存在的表会报 `Table already exists` ，跳过就行。想干脆重来， `docker compose down -v` 把数据卷删掉再 `up` ，全部重建。

> `sql/` 里还有几个不是建表的迁移脚本，改的是已有表的字段，比如 `ch03-staging-review.sql` 给暂存表补了两个状态、 `ch06-ticket-type.sql` 给工单加了类型。这类脚本靠「缺哪张表」看不出来，老数据卷升上来的话，文件名不叫 `chNN-ddl.sql` 的那几个挨个跑一遍就行。

灌数据一定要带 `--default-character-set=utf8mb4` ， `make seed` 里已经带了，手动执行别漏，漏了中文会乱码。

## 第四步：建知识库（ch03 之后需要）

```Bash
make kb-build       # 切 chunk 落 MySQL
make kb-vectorize   # 向量化写进 Milvus,这步要调硅基流动
make kb-preview     # 看一眼建成什么样
```

## 第五步：启动

```Bash
make dev
```

一条命令拉起全套：依赖容器，两台 MCP Server `:8101` 和 `:8102` ，应用 `:8000` 。

浏览器打开 [http://localhost:8000 ](http://localhost:8000)就是聊天页。

`make dev` 会等 Milvus 的健康检查过了才往下走，没起来就直接退出，不会带着故障把应用拉起来，所以启动慢几十秒是正常的。

它是前台常驻进程，停的时候 Ctrl\+C 就行。如果你把它放到后台跑了，用 `make dev-down` 关掉 MCP Server 和应用。

## 端口清单

起全套会占这些端口，先确认没被别的服务占着：

|端口|服务|什么时候用|
|---|---|---|
|3306|MySQL|全程|
|19530 / 9091|Milvus / 健康检查|ch03 起|
|8000|FastAPI 应用|全程|
|8101 / 8102|物流 / 售后 MCP Server|ch08 起|
|8110|主题分类器推理服务|ch10|
|3000|Langfuse Web|ch09|
|5432 / 8123 / 6380 / 9090|Langfuse 的 Postgres / ClickHouse / Redis / MinIO|ch09|

本机装过 PostgreSQL 或者跑着别的 postgres 容器的同学注意， **5432 很容易撞 **，撞了 `make langfuse-up` 会起不来。改 `docker-compose.langfuse.yml` 里 postgres 那段的端口映射，改成 `127.0.0.1:5433:5432` 就行，容器之间走内网，改宿主端口不影响。

## 各章验收

```Bash
make test                  # 单测,不打真实模型

# ch01 纯对话与结构化提取(需 make dev 在跑)
# 中文不能用 -d 内联:Windows 会把命令行参数按 GBK 转码,后端收到乱码,报
# "There was an error parsing the body"。Git Bash 和 PowerShell 都一样,必须先落文件。
printf '{"user_id":"u1","message":"我叫王小明,昨天买了你们的智能猫砂盆"}' > q.json
curl -sN http://localhost:8000/api/chat -H 'Content-Type: application/json' --data-binary @q.json
make eval                  # 结构化提取标注样例评估

# ch02 Function Calling(需 make dev 在跑)
printf '{"user_id":"u1","message":"订单 1001 的物流到哪了"}' > q.json
curl -s http://localhost:8000/api/agent -H 'Content-Type: application/json' --data-binary @q.json
make eval-agent

# ch04 混合检索与评估(需 Milvus + 上游可用 + 知识库已建)
make smoke-rag             # Milvus + BM25 + rerank 冒烟
make eval-rag              # 四策略召回对比

# ch05 Workflow + Agent(需 make dev 在跑)
make eval-ch05

# ch06 意图识别与退款子流程
make smoke-interrupt       # interrupt/resume 中断红线冒烟,这条不打上游
make eval-ch06             # 需 make dev 在跑
uv run python -m scripts.eval_intent    # 意图分类 JSON 稳定性

# ch07 上下文管理(需 make dev 在跑)
make eval-ch07

# ch08 工具系统(需 make dev 在跑,MCP Server 由 make dev 自动拉起)
make eval-ch08

# ch09 可观测性与数据飞轮
make langfuse-up           # 起 Langfuse(localhost:3000,admin@mewhelp.local / mewhelp123)
make flywheel              # 问题池 → 标准化查重 → 待审队列
make eval-flywheel         # 评估流水线,落 eval_runs 连趋势
make cost-report           # 按意图统计 token 花销

# ch10 主题分类器(重依赖走 ml 组,uv 会按需装)
make ch10-golden           # 预标 prompt 黄金样例验证,过线才放行批量预标
make ch10-corpus           # 语料流水线
make ch10-dataset          # 分层划分 + 训练集增强
make ch10-train            # RoBERTa-wwm-ext 全参微调
make ch10-eval             # 每类 P/R/F1 + 混淆矩阵
make ch10-export           # 导出 ONNX
make classifier-up         # 推理服务 :8110
make classify-pool         # 旁路批量归类
```

Langfuse 首次启动要两三分钟，起来之后往 `.env` 追三行，链路数据才打得进去：

```Bash
LANGFUSE_PUBLIC_KEY=pk-lf-mewhelp-local
LANGFUSE_SECRET_KEY=sk-lf-mewhelp-local
LANGFUSE_BASE_URL=http://localhost:3000
```

这三个值是 compose 里预置好的，不用去 Langfuse 界面里申请，直接抄。

## 常见问题

**`make: command not found`** **（Windows） **：Git Bash 不自带 make， `winget install ezwinports.make` 装一个，或者改走 WSL2。

**PowerShell 里各种语法报错 **：PowerShell 不支持 `<` 输入重定向，也跑不了 `.sh` 脚本。换 Git Bash 或 WSL2，别在 PowerShell 里操作。

**8 月 6 日前下载过压缩包的同学，请重新下载一次 **：旧包有三个会直接导致装不上的问题，新包都修好了，覆盖解压即可，不用改任何代码——

- Windows 上的坑主要是依赖和路径，新包都修好了，覆盖解压即可，不用改任何代码

- `.env` 里 `DATABASE_URL` 保持注释状态，代码里的默认值和它一样，不设反而正常

**镜像拉不下来 **：etcd 在 `quay.io` 、Langfuse 的 MinIO 在 `cgr.dev` ，这两个源国内经常连不上。Docker Desktop 里配好镜像加速或者代理再拉。

**`make dev`** **卡在「等待 Milvus 就绪」最后退出 **：Milvus Standalone 依赖 etcd 和 MinIO，先 `docker compose ps` 看这三个容器是不是都 healthy。内存不够的话 Milvus 会反复重启，给 Docker 多分点内存。

**中文全是乱码 **：灌数据时漏了 `--default-character-set=utf8mb4` ，清库重灌一次。

**知识类问题答不上来、回答里没有引用 **：知识库还没建，跑 `make kb-build && make kb-vectorize` 。想推倒重来用 `make kb-reset` 。

**ch10 装依赖特别慢 **： `ml` 组带 torch、transformers，几个 G，只有跑训练和导出时才需要，日常起应用用不上。

**ch10 训练没走显卡 **：训练脚本按 cuda、mps、cpu 的顺序自适应。Windows 上 PyPI 装到的 torch 是 CPU 版本，想用 N 卡得自己换成 CUDA 版本的 torch。不换也没关系，这个分类器只有一亿参数、样本一千多条，CPU 上十几二十分钟也训完了。

## 附：只想用 PowerShell 的话

不推荐，但如果你确实不想装 Git Bash 或 WSL， `make` 里那些命令可以拆开手工执行。几处语法要改：

|Git Bash / macOS / Linux|PowerShell|
|---|---|
|`cp .env.example .env`|`Copy-Item .env.example .env`|
|`docker exec -i ... < sql/ch09-ddl.sql`|`Get-Content sql/ch09-ddl.sql | docker exec -i mewhelp-mysql mysql --default-character-set=utf8mb4 -uroot -proot mewhelp`|
|`printf '...' > q.json` \+ `--data-binary @q.json`|把 `printf` 换成 `Set-Content q.json '...'` ；注意这 **不是 PowerShell 独有的问题 **，Windows 上 Git Bash 同样不能用 `-d` 内联中文|
|`make dev`|拆成三步，见下|

`make dev` 拆开：

```Bash
docker compose up -duv run uvicorn app.main:app --port 8000
```

四个窗口各跑一个进程， `make dev` 帮你做的健康检查和顺序等待就得自己盯着了。所以还是建议装 Git Bash 或 WSL2。

