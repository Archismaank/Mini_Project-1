from Client.agent_factory import get_agent_and_tools
from Graph.nodes import group_tools, create_tool_node
import asyncio

async def main():
    agent, tools = await get_agent_and_tools()

    github_tools, weather_tools, math_tools = group_tools(tools)

    print("GitHub:")
    for tool in github_tools:
        print(tool.name)

    print("\nWeather:")
    for tool in weather_tools:
        print(tool.name)

    print("\nMath:")
    for tool in math_tools:
        print(tool.name)

    print("\n")
    github_node, weather_node, math_node = (
        create_tool_node(tools)
    )

    print(type(github_node))
    print(type(weather_node))
    print(type(math_node))

asyncio.run(main())