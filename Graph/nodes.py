from Graph.state import AgentState
from langgraph.prebuilt import ToolNode
from Schemas.schema import RepoAnalysis
from langgraph.types import interrupt


def group_tools(tools):
    """It will group the tools in 3 categories."""
    github_tools = []
    math_tools = []
    weather_tools = []

    github_tools_name = ["fetch_repo", "get_contributors", "get_open_issues"]
    weather_tools_name = ["get_weather"]
    math_tools_name = ["add", "sub", "multiply", "divide", "mod"]

    for tool in tools:
        if tool.name in github_tools_name:
            github_tools.append(tool)
        elif tool.name in weather_tools_name:
            weather_tools.append(tool)
        elif tool.name in math_tools_name:
            math_tools.append(tool)

    return github_tools, weather_tools, math_tools

def create_tool_nodes(tools):
    github_tools, weather_tools, math_tools = group_tools(tools)

    github_node = ToolNode(github_tools)
    weather_node = ToolNode(weather_tools)
    math_node = ToolNode(math_tools)

    return(
        github_node,
        weather_node,
        math_node
    )

async def agent_node(state: AgentState, llm):
    response = await llm.ainvoke(state["messages"])
    return {"messages" : [response]}

async def post_processing_node(state: AgentState):
    return state

async def repo_detection_node(state:AgentState):
    first_msg = state["messages"][0]
    content = getattr(first_msg, "content", "").lower()
    repo_keywords = ["repository", "repo", "github"]
    is_repo_request = any(keyword in content for keyword in repo_keywords)
    return {"save_report" : is_repo_request}

async def repo_analysis_node(state: AgentState, llm):
    llm_with_structure = llm.with_structured_output(RepoAnalysis)
    final_summary = state["messages"][-1].content
    result = await llm_with_structure.ainvoke(
        f"""
        Convert the following repository analysis
        into the RepoAnalysis schema.

        {final_summary}
        """
    )
    return {"repo_analysis" : result}

async def approval_node(state : AgentState):
    approval = interrupt(
        {
            "message" : "Approve repository report?",
            "repo_analysis" : state["repo_analysis"]
        }
    )
    return {"approval_status" : approval}

async def save_report_node(state: AgentState):

    report = state["repo_analysis"]

    filename = (
        f"{report.repo_name.replace('/', '_')}.txt"
    )

    with open(filename, "w", encoding="utf-8") as f:
        f.write(
            report.model_dump_json(indent=4)
        )
    return {}
