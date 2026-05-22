# MiMo 开发者 Token 申请操作指南

## 第一步：准备材料（已完成 ✅）

以下文件已保存在你的桌面（D:\Desktop\）：

| 文件 | 用途 |
|------|------|
| `agent_demo.py` | 核心代码文件 |
| `README.md` | GitHub 仓库介绍 |
| `申请文案-Q4.txt` | Q4 问题的填写内容 |

## 第二步：注册 GitHub（如果还没有账号）

1. 打开 https://github.com/signup
2. 用邮箱注册（推荐 Gmail 或 QQ 邮箱）
3. 验证邮箱即可

## 第三步：创建 GitHub 仓库并上传代码

### 3.1 创建仓库
1. 登录 GitHub 后，点击右上角 **+** → **New repository**
2. Repository name 填：`hermes-agent-demo`
3. 勾选 **Add a README file**
4. 点击 **Create repository**

### 3.2 上传代码文件
1. 进入刚创建的仓库
2. 点击 **Add file** → **Upload files**
3. 把桌面上的 `agent_demo.py` 和 `README.md` 拖进去
4. 点击 **Commit changes**

### 3.3 获取仓库链接
- 复制浏览器地址栏的链接，格式如：`https://github.com/你的用户名/hermes-agent-demo`
- 这就是要填到申请页面的 GitHub 链接

## 第四步：运行程序并截图（Q5 使用证明）

### 4.1 运行程序
在终端输入：
```bash
C:\Users\夜深明月现\.workbuddy\binaries\python\envs\default\Scripts\python.exe D:\Desktop\agent_demo.py
```

### 4.2 截图要求
需要截 2-3 张图，展示完整的运行过程：

**截图 1：Planner 输出**
- 截取 Planner 正在思考 + 输出步骤规划的部分

**截图 2：Executor 输出**
- 截取 Executor 生成代码的部分

**截图 3：Reviewer 输出 + Token 统计**
- 截取 Reviewer 的审查意见
- **重点截取 Token 消耗统计**（📊 [系统统计] Prompt Tokens: xxx | Completion Tokens: xxx | Total: xxx）

### 4.3 保存截图
- 用 `Win + PrintScreen` 截图会自动保存到 `D:\Pictures\Screenshots\`
- 或粘贴到画图/微信再保存

## 第五步：填写 MiMo 申请表

### Q2：你常使用的 AI 开发/Agent 工具
建议勾选：**Hermes Agent**（其他看你实际用过的选）

### Q3：目前主要使用的底层模型系列
勾选：**DeepSeek 系列**

### Q4：请描述你使用 Agent 或 AI 驱动构建的具体成果
**复制 `申请文案-Q4.txt` 里的内容粘贴进去。**

文案内容（约 160 字）：
```
我构建了一个基于 DeepSeek API 的多智能体协作演示系统。核心逻辑是将单一复杂任务拆解为 Planner（规划者）、Executor（执行者）、Reviewer（审查者）三个角色串联执行：Planner 将模糊需求拆解为具体可执行步骤，Executor 根据步骤生成完整可运行代码，Reviewer 进行代码安全审计和逻辑检查。系统实现了完整的 Token 消耗实时监控与统计，单次任务需经过三轮大模型对话，Token 消耗约为普通单轮对话的 5-8 倍。目前处于本地开发验证阶段，已验证三角色协作流程的可行性，正在探索扩展至更多角色和反馈闭环。
```

### Q5：使用证明与影响力证明
**上传截图：**
- 上传刚才截的 2-3 张终端运行截图
- 确保包含 Token 统计信息

**GitHub 项目链接：**
- 粘贴第三步获取的仓库链接，如：`https://github.com/你的用户名/hermes-agent-demo`

## 第六步：提交申请

检查所有信息填写完整后，提交即可。

---

## 注意事项

1. **不要夸大项目能力** — 文案如实描述了三角色协作流程，没有虚构"自纠错循环"等功能
2. **截图要真实** — 必须是你自己运行程序后的真实终端输出
3. **GitHub 仓库要公开** — 确保仓库是 Public（公开）的，审核人员才能看到

## 如果审核未通过

MiMo 的 Token 申请审核较严格，如果被拒，可以尝试：
- 完善项目，真正实现更多功能后再申请
- 同时申请其他平台的开发者计划（如 DeepSeek、MiniMax 等）
