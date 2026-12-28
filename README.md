# 📚 Learn | 个人学习记录

为暑期实习及秋招做准备，目标岗位为 AI Agent 开发工程师。

目前主要学习 Java 后端开发与 AI Agent 应用开发。本仓库用于记录日常学习笔记、源码阅读、项目实践、面试知识点以及开发过程中遇到的问题与解决方案。

## 📂 学习目录

| 目录                                            | 学习内容                                              |
| ----------------------------------------------- | ----------------------------------------------------- |
| [Agent Learning](./Agent%20Learning/)           | LLM、RAG、MCP、Agent、Multi-Agent 及相关项目实践      |
| [Backend Development](./Backend%20Development/) | Java、Spring Boot、MySQL、Redis、消息队列及计算机基础 |
| [每日学习记录](./Learning%20Log.md)             | 按日期记录每天的学习内容和进度                        |

## 🎯 学习目标

- 掌握 Java 后端开发及常用中间件的核心原理。
- 熟悉 AI Agent 开发框架及相关技术栈。
- 通过源码阅读和项目实践提升工程开发能力。
- 持续积累算法、面试及实际开发经验。

## 🛠️ Git 常用命令

### 1. 日常学习与多设备同步

```bat
REM 进入项目目录
cd /d D:\Code\Git\learn

REM 查看当前分支及文件修改状态
git status

REM 开始学习前，拉取远程最新代码
git pull --ff-only

REM 学习结束后，将所有修改添加到暂存区
git add .

REM 检查即将提交的文件
git diff --cached --stat

REM 提交到本地仓库
git commit -m "docs: 更新学习笔记"

REM 推送到GitHub
git push
```

### 2. 其他常用命令

```bat
REM 查看远程仓库地址
git remote -v

REM 查看本地及远程跟踪分支
git branch -a

REM 获取远程最新信息，不修改工作区
git fetch origin

REM 查看最近5次提交记录
git log --oneline -5

REM 查看尚未暂存的代码修改
git diff

REM 仅暂存指定文件
git add README.md

REM 取消指定文件的暂存，保留本地修改
git restore --staged README.md

REM 创建并切换到新分支
git switch -c feature/notes

REM 切换回主分支
git switch main
```

### 3. Commit 提交规范

| 前缀     | 含义     | 示例                      |
| -------- | -------- | ------------------------- |
| docs     | 文档更新 | docs: 新增 Redis 学习笔记 |
| feat     | 新增功能 | feat: 新增用户登录功能    |
| fix      | 修复问题 | fix: 修复登录异常         |
| refactor | 代码重构 | refactor: 重构业务逻辑    |
| perf     | 性能优化 | perf: 优化查询效率        |
| test     | 测试相关 | test: 新增单元测试        |
| chore    | 日常维护 | chore: 更新 .gitignore    |

> 多设备同步原则：开始学习前先 pull，结束学习后及时 add、commit、push。