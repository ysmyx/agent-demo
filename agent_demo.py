# -*- coding: utf-8 -*-
import os
from openai import OpenAI
import time

# ================= 配置区 =================
# 请在这里填入你的 API Key
# 如果你用的是 DeepSeek，保留 base_url；如果是 OpenAI，删掉 base_url 这一行
client = OpenAI(
    api_key="sk-87916181c89244d49b652787f79c3bb4",
    base_url="https://api.deepseek.com" # <--- 如果用 OpenAI 官方，请删除此行
)

MODEL_NAME = "deepseek-chat" # <--- 如果用 OpenAI，改为 "gpt-4o"

# ================= 模拟 Agent 逻辑 =================

def run_agent(role_name, system_prompt, user_input):
    """
    模拟一个 Agent 的运行，并打印带格式的日志
    """
    print(f"\n{'='*60}")
    print(f"\U0001f680 [{role_name}] 正在思考...")
    print(f"{'='*60}")

    start_time = time.time()

    try:
        response = client.chat.completions.create(
            model=MODEL_NAME,
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": user_input}
            ],
            temperature=0.7
        )

        content = response.choices[0].message.content
        usage = response.usage

        # 模拟打字机效果输出，增加演示的真实感
        print(f"\U0001f4ac [{role_name}]:\n{content}")

        # 打印 Token 消耗统计（这是审核的关键证据！）
        print(f"\n\U0001f4ca [系统统计] Prompt Tokens: {usage.prompt_tokens} | Completion Tokens: {usage.completion_tokens} | Total: {usage.total_tokens}")

        return content

    except Exception as e:
        print(f"\u274c 发生错误: {e}")
        return None

# ================= 主流程 =================

if __name__ == "__main__":
    print(">>> 启动 Hermes 多智能体协作系统演示...")

    # 1. Planner (规划者)
    task_description = "请帮我写一个 Python 脚本，用于批量重命名文件夹里的图片，要求按日期排序，并重命名为 'YYYY-MM-DD_序号.jpg' 的格式。"
    plan = run_agent(
        role_name="Planner (规划者)",
        system_prompt="你是一个资深软件架构师。请将用户的模糊需求拆解为具体的、可执行的步骤列表。不要写代码，只写步骤。",
        user_input=task_description
    )

    if not plan: exit()

    # 2. Executor (执行者)
    code = run_agent(
        role_name="Executor (执行者)",
        system_prompt="你是一个高级 Python 工程师。根据规划者的步骤编写完整的、可直接运行的 Python 代码。包含必要的注释和异常处理。",
        user_input=f"请根据以下规划编写代码：\n{plan}"
    )

    if not code: exit()

    # 3. Reviewer (审查者)
    review = run_agent(
        role_name="Reviewer (审查者)",
        system_prompt="你是一个严格的代码审计员。检查代码是否存在安全隐患（如路径遍历）、逻辑错误或性能问题。如果有问题，指出并给出修改建议；如果没有，回复 'Code Approved'。",
        user_input=f"请审查以下代码：\n{code}"
    )

    print("\n" + "="*60)
    print("\u2705 演示流程结束。请截图保存上述日志作为使用证明。")
    print("="*60)
