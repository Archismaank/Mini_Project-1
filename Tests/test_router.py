from langchain_core.messages import AIMessage
from Graph.routers import tool_router

state = {
    "messages": [
        AIMessage(
            content="",
            tool_calls=[
                {
                    "name": "fetch_repo",
                    "args": {
                        "repo_name": "langchain-ai/langchain"
                    },
                    "id": "1",
                    "type": "tool_call"
                }
            ]
        )
    ]
}

print(tool_router(state))

state = {
    "messages": [
        AIMessage(
            content="",
            tool_calls=[
                {
                    "name": "get_weather",
                    "args": {
                        "location": "Bangalore"
                    },
                    "id": "1",
                    "type": "tool_call"
                }
            ]
        )
    ]
}

print(tool_router(state))

state = {
    "messages": [
        AIMessage(
            content="",
            tool_calls=[
                {
                    "name": "multiply",
                    "args": {
                        "a": 10,
                        "b": 20
                    },
                    "id": "1",
                    "type": "tool_call"
                }
            ]
        )
    ]
}

print(tool_router(state))

state = {
    "messages": [
        AIMessage(
            content="The weather in Bangalore is 28°C."
        )
    ]
}

print(tool_router(state))

