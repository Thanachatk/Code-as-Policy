from typing import TypedDict, NotRequired, Any
from typing_extensions import Literal


class AgentState(TypedDict):
    user_request: str
    task_plan: NotRequired[dict[str, Any] | None]

    qa_status: NotRequired[Literal["pending", "approved", "rejected"]]
    qa_errors: NotRequired[list[str]]

    execution_result: NotRequired[dict[str, Any] | None]
