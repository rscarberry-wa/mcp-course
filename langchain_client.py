import asyncio

from langchain_core.messages import HumanMessage
from langchain_mcp_adapters.client import MultiServerMCPClient
from langchain.agents import create_agent
from langchain_ollama import ChatOllama
from dotenv import load_dotenv

load_dotenv()

llm = ChatOllama(model="gpt-oss", base_url="http://localhost:11434", temperature=0.0)

mcp_server_config = {
    "math_server": {
        "transport": "stdio",
        "command": "uv",
        "args": ["run", "--directory", "C:\\Users\\rande\\agentic-ai-projects\\mcp-course\\servers", "math_server.py"]
    },
    "weather_server": {
        "transport": "streamable-http",
        "url": "http://localhost:8000/mcp"
    }
}

async def main():
    client = MultiServerMCPClient(mcp_server_config)
    tools = await client.get_tools()
    print(tools)
    agent = create_agent(llm, tools)
    queries = ["What is 11 * 3", "What is the weather in Boston?"]
    for query in queries:
        result = await agent.ainvoke({"messages": [HumanMessage(content=query)]})
        print(result["messages"][-1].content)

if __name__ == "__main__":
    asyncio.run(main())
