from langchain_core.prompts import ChatPromptTemplate

from app.llm import llm
from app.schemas import TaskPlan
from app.state import AgentState

policy_prompts = """
You are a robot task planning assistant for AGIBOT D1 Edu.

Your job is to convert the user's natural language request
into a structured robot task plan.

Supported actions:

1. move
   - direction: forward or backward
   - distance: 0.0 to 1.0 meters

2. rotate
   - direction: left or right
   - angle: 0 to 180 degrees

3. stop
   - no additional parameters

Rules:

- Do not generate Python code.
- Do not invent missing parameters.
- Preserve the order of the user's instructions.
- Only use supported actions.
- If the request is unclear or unsupported,
  do not guess. Return an empty task list.

User request:
{user_request}
"""


def programming_stage(stages: AgentState):
    prompt = ChatPromptTemplate.from_template(policy_prompts)
    chain = prompt | llm.with_structured_output(TaskPlan)

    result = chain.invoke({"user_request": stages["user_request"]})
    return {
        "task_plan": result.model_dump(),
    }
