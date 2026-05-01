from src.state import WorkflowState
from src.llm_client import call_llm

def planner_agent(state: WorkflowState) -> WorkflowState:
    """解析与规划 Agent：将非结构化文档拆解为逻辑树"""
    print("[Agent] 运行中: 解析与规划 Agent...")
    system_prompt = """你是一个资深游戏主程序。
    你的任务是读取非结构化的游戏策划文档，提取出核心的状态机流转图和系统规则。
    请严格输出结构化的技术需求，忽略不相关的背景描述。"""

    parsed_result = call_llm(system_prompt, state['design_doc'])
    state['parsed_logic'] = parsed_result
    return state


def coder_agent(state: WorkflowState) -> WorkflowState:
    """代码生成 Agent：根据逻辑生成实际代码，并处理反馈修正"""
    print(f"[Agent] 运行中: 代码生成 Agent (第 {state['iteration_count']} 次迭代)...")

    system_prompt = """你是一个高级 Unity C# 客户端开发工程师。
    请根据结构化的技术需求，编写严谨、符合面向对象设计原则的 C# 代码。
    如果提供了历史错误日志（Error Logs），请优先修复这些错误。"""

    user_content = f"【技术需求】\n{state['parsed_logic']}"
    if state['has_error'] and state['test_logs']:
        user_content += f"\n\n【上次生成的错误日志，请修正】\n{state['test_logs']}"

    generated = call_llm(system_prompt, user_content)
    state['generated_code'] = generated
    return state


def validator_agent(state: WorkflowState) -> WorkflowState:
    """验证与跑测 Agent：交叉验证逻辑，寻找死锁或越界问题"""
    print("[Agent] 运行中: 验证与跑测 Agent...")

    system_prompt = """你是一个极其严格的代码审查与 QA Agent。
    你的任务是审查输入的 C# 代码，寻找：
    1. 边缘状态下的死锁风险
    2. 数组越界或空指针异常
    3. 业务逻辑漏洞
    如果代码完美无缺，请直接输出 'PASS'。否则，请详细列出错误日志和修改建议。"""

    feedback = call_llm(system_prompt, state['generated_code'])

    if "PASS" in feedback.upper() and len(feedback) < 10:
        print(" -> 代码校验通过！")
        state['has_error'] = False
        state['test_logs'] = "PASS"
    else:
        print(" -> 发现逻辑漏洞，准备打回重做！")
        state['has_error'] = True
        state['test_logs'] = feedback

    return state
