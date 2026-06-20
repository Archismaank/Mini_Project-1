from Graph.state import AgentState

def tool_router(state : AgentState):
    last_msg = state["messages"][-1]

    tool_calls = getattr(last_msg, "tool_calls", [])

    if not tool_calls:
        return "post_processing"
    
    tool_name = tool_calls[0]["name"]

    github_tools = {
        "fetch_repo", 
        "get_contributors", 
        "get_open_issues"
        }
    weather_tools = {
        "get_weather"
    }
    math_tools = {
        "add", 
        "sub", 
        "multiply", 
        "divide", 
        "mod"
    }

    if tool_name in github_tools:
        return "github_tools"
    if tool_name in weather_tools:
        return "weather_tools"
    if tool_name in math_tools:
        return "math_tools"
    raise ValueError(
        f"Unknown tool called: {tool_name}"
    )

def report_router(state: AgentState):
    if state.get("save_report", False):
        return "repo_analysis"

    return "end"

def approval_router(
    state: AgentState
):

    if state["approval_status"]:
        return "save_report"

    return "end"

