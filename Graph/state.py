from typing import Annotated
from typing_extensions import TypedDict
from langgraph.graph.message import add_messages
from Schemas.schema import RepoAnalysis


class AgentState(TypedDict):
    messages : Annotated[list, add_messages]
    repo_analysis : RepoAnalysis | None
    save_report : bool
    approval_status : bool | None
    