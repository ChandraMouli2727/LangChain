from langchain_mcp_adapters.client import MultiServerMCPClient
from langchain.agents import create_agent
from langchain_groq import ChatGroq

from dotenv import load_dotenv
load_dotenv()

import asyncio
import os

async def main():
    client = MultiServerMCPClient(
        {
            "math": {
                "command": "python",
                "args": ["mathserver.py"],
                "transport": "stdio",
            },
            "weather": {
                "url": "http://localhost:8000/mcp",
                "transport": "streamable-http",
            }
        }
    )

    os.environ["GROQ_API_KEY"] = os.getenv("GROQ_API_KEY")
    tools = await client.get_tools()

    model = ChatGroq(model="qwen/qwen3.8-27b")
    agent = create_agent(model, tools)

    result = await agent.ainvoke(
        {"messages": [{"role": "user", "content": "What is 10 + 20?"}]}
    )
    print("math result:", result["messages"][-1].content)

    weather_result = await agent.ainvoke(
        {"messages": [{"role": "user", "content": "What is the weather in Tokyo?"}]}
    )
    print("weather result:", weather_result["messages"][-1].content)


if __name__ == "__main__":
    asyncio.run(main())
