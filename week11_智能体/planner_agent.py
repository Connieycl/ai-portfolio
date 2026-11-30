# W11 多步备课智能体（Plan-then-Execute + 计划审阅）
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import weekpath  # noqa: E402

weekpath.load_env()

from llm import LLM  # noqa: E402
from rag_qa import retrieve  # noqa: E402

llm = LLM()

PLAN_PROMPT = "把《%s》的备课拆成 4 个有序步骤：定教学要点 / 写教学目标 / 出教案框架 / 配 3 道练习。只输出步骤列表。"

def planner_agent(lesson, retriever=None, auto_confirm=False, prefer="local"):
    plan = llm.ask(PLAN_PROMPT % lesson, prefer=prefer)
    steps = [s.strip(" 0123456789.、") for s in plan.splitlines() if s.strip()]
    
    # 【课后作业2：计划审阅环节】
    print("=== 智能体生成的备课计划 ===")
    for i, step in enumerate(steps, 1):
        print(f"{i}. {step}")
    print("============================")
    
    if not auto_confirm:
        confirm = input("是否同意该计划并继续执行？(输入 Y 确认，其他键取消): ")
        if confirm.strip().upper() != "Y":
            return "计划已被人工拒绝，任务中止。"

    ctx = retrieve(lesson) if retriever is None else "\n".join(
        d.page_content for d in retriever.invoke(lesson))
    
    outputs = []
    for step in steps:
        out = llm.ask("资料：\n%s\n\n按步骤执行：%s" % (ctx, step), prefer=prefer)
        outputs.append("【%s】\n%s" % (step, out))
        if not auto_confirm:
            print("[待人工确认] %s\n%s\n---" % (step, out))
    
    return "\n\n".join(outputs)

if __name__ == "__main__":
    lesson = " ".join(sys.argv[1:]) or "愚公移山"
    print(planner_agent(lesson))