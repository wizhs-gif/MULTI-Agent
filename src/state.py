from typing import TypedDict, Optional
from pydantic import BaseModel

class WorkflowState(TypedDict):
    """
    定义贯穿整个多 Agent 工作流的状态字典
    """
    design_doc: str                # 原始策划文档/需求
    parsed_logic: Optional[str]    # 解析后的结构化逻辑
    generated_code: Optional[str]  # 生成的 C#/C++ 代码
    test_logs: Optional[str]       # 自动化跑测或代码审查的日志
    has_error: bool                # 当前迭代是否存在错误
    iteration_count: int           # 自修正循环次数
    max_iterations: int            # 最大允许的循环次数，防止死循环
