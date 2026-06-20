# Tests/test_resume.py

import asyncio

from Graph.graph_builder import build_graph
from langgraph.types import Command

async def main():

    graph = await build_graph()

    config = {
        "configurable": {
            "thread_id": "test1"
        }
    }

    result = await graph.ainvoke(
        Command(resume=True),
        config=config
    )

    print(result)

asyncio.run(main())