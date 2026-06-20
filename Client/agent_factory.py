from langchain_mcp_adapters.client import MultiServerMCPClient
from langchain.chat_models import init_chat_model
from dotenv import load_dotenv
import os
import asyncio
load_dotenv()

openai_key = os.getenv("OPENAI_API_KEY")

async def get_llm_and_tools():

    client = MultiServerMCPClient(
        {
            "Github":{
                "url" : "http://localhost:8000/mcp",
                "transport" : "streamable-http"
            },
            "Math" : {
                "command" : "python",
                "args" : ["Servers/math_server.py"],
                "transport" : "stdio"
            },
            "Weather" : {
                "command" : "python",
                "args" : ["Servers/weather_server.py"],
                "transport" :"stdio"
            }
        }
    )
    tools = await client.get_tools()

    llm = init_chat_model("gpt-4o-mini")
    llm_with_tools = llm.bind_tools(tools)
    
    return llm_with_tools, tools

"""
# testing here my tools name
async def main():
    agent, tools = await get_agent_and_tools()

    for tool in tools:
        print(tool.name)

asyncio.run(main())
"""