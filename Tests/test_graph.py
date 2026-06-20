import asyncio

from Graph.graph_builder import build_graph

from langchain_core.messages import HumanMessage
from langgraph.types import Command


async def main():

    graph = await build_graph()

    config = {"configurable" : {"thread_id" : "test1"}}

    result = await graph.ainvoke(
        {
            "messages": [
                HumanMessage(
                    content=" Analyze the repository langchain-ai/langgraph."
                )
            ]
        },
        config = config
    )

    print(result)


    result2 = await graph.ainvoke(
        Command(resume=True),
        config=config
    )

    print(result2)

asyncio.run(main())