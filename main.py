from src.state import WorkflowState
from src.agents import planner_agent, coder_agent, validator_agent


def run_workflow(design_doc: str):
    """执行多 Agent 协作工作流"""
    # 初始化状态
    state: WorkflowState = {
        "design_doc": design_doc,
        "parsed_logic": None,
        "generated_code": None,
        "test_logs": None,
        "has_error": False,
        "iteration_count": 0,
        "max_iterations": 3
    }

    # 步骤 1: 解析文档
    state = planner_agent(state)

    # 步骤 2: 生成与自我修正循环 (Long-chain Reasoning & Self-Correction)
    while state['iteration_count'] < state['max_iterations']:
        state['iteration_count'] += 1

        # 生成代码
        state = coder_agent(state)

        # 交叉验证
        state = validator_agent(state)

        # 检查是否通过
        if not state['has_error']:
            print("\n🎉 工作流执行成功！闭环完成。")
            break
        else:
            print(f"⚠️ 校验未通过，将日志回传给 Coder 进行第 {state['iteration_count'] + 1} 次尝试...")

    if state['has_error']:
        print("\n❌ 达到最大迭代次数，未能解决所有问题。")

    return state


if __name__ == "__main__":
    # 模拟一份输入给系统的非结构化需求
    sample_design = """
    项目名称：《十点半》核心牌局逻辑
    需求描述：
    我们需要一个纯扑克牌发牌与计点系统，不要包含任何骰子相关的元素。
    1. A算1点，2-10按面值算，J、Q、K 算半点（0.5点）。
    2. 玩家初始获得一张暗牌。
    3. 玩家可以选择继续要牌（明牌）或停牌。
    4. 如果总点数超过10.5，直接爆牌（Bust）并结算失败状态。
    需要处理好牌库的初始化、洗牌算法以及状态机的流转（Wait->Deal->PlayerTurn->Settle）。
    """

    print("🚀 启动自动化研发 Agent 系统...\n")
    final_state = run_workflow(sample_design)

    print("\n========== 最终输出结果 ==========")
    print(final_state.get('generated_code', '无代码生成'))
