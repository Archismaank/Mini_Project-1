from langgraph.graph import StateGraph, START, END
from langgraph.checkpoint.memory import MemorySaver
from Graph.state import AgentState
from Graph.routers import tool_router, report_router, approval_router
from Client.agent_factory import get_llm_and_tools
from Graph.nodes import agent_node, post_processing_node, create_tool_nodes, repo_analysis_node, repo_detection_node, approval_node, save_report_node
from functools import partial

async def build_graph():
    llm, tools = await get_llm_and_tools()

    github_node, weather_node, math_node = (create_tool_nodes(tools))

    builder = StateGraph(AgentState)

    builder.add_node("agent", partial(agent_node, llm=llm))
    builder.add_node("github_tools", github_node)
    builder.add_node("weather_tools", weather_node)
    builder.add_node("math_tools", math_node)
    builder.add_node("post_processing", post_processing_node)
    builder.add_node("repo_analysis", partial(repo_analysis_node, llm=llm))
    builder.add_node("repo_detection", repo_detection_node)
    builder.add_node("approval", approval_node)
    builder.add_node("save_report", save_report_node)

    builder.add_edge(START, "agent")
    builder.add_conditional_edges(
        "agent",
        tool_router,
        {
            "github_tools" : "github_tools",
            "weather_tools" : "weather_tools",
            "math_tools" : "math_tools",
            "post_processing" : "post_processing"
        }
    )

    builder.add_edge("github_tools", "agent")
    builder.add_edge("weather_tools", "agent")
    builder.add_edge("math_tools", "agent")
    builder.add_edge("post_processing", "repo_detection")
    builder.add_conditional_edges(
        "repo_detection",
        report_router,
        {
            "repo_analysis" : "repo_analysis",
            "end" : END
        }
    )
    builder.add_edge("repo_analysis", "approval")
    builder.add_conditional_edges(
        "approval",
        approval_router,
        {
            "save_report": "save_report",
            "end": END
        }
    )
    builder.add_edge("save_report", END)

    graph = builder.compile(checkpointer = MemorySaver())

    return graph
