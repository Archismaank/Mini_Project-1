from langchain_mcp_adapters.client import MultiServerMCPClient
from langchain.agents import create_agent
from dotenv import load_dotenv
from Schemas.schema import RepoAnalysis
import os
import asyncio
load_dotenv()

openai_key = os.getenv("OPENAI_API_KEY")

async def main():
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

    agent = create_agent(
        model = "gpt-4o-mini",
        tools = tools,
        response_format = RepoAnalysis
    )
    response = await agent.ainvoke(
        {
            "messages" : [{
                "role" : "user",
                "content" : "Analyze the repository langchain-ai/langchain"
            }]
        }
    )

    report = response["structured_response"]
    print(report.model_dump_json(indent=4))

asyncio.run(main())
