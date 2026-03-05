import asyncio

from langchain_core.messages import HumanMessage
from langchain_mcp_adapters.client import MultiServerMCPClient
from langchain.agents import create_agent
from langchain_mcp_adapters.tools import load_mcp_tools
from langchain_ollama import ChatOllama
from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client
from dotenv import load_dotenv

load_dotenv()

llm = ChatOllama(model="gpt-oss", base_url="http://localhost:11434", temperature=0.0)

stdio_server_params = StdioServerParameters(
    command="uv",
    args=["run", "--directory", "C:\\Users\\rande\\agentic-ai-projects\\mcp-course\\servers", "math_server.py"]
)

async def main():
    async with stdio_client(stdio_server_params) as (read, write):
        async with ClientSession(read_stream=read, write_stream=write) as session:
            await session.initialize()
            print("Session initialized")
            tools = await load_mcp_tools(session=session)
            print(tools)
            agent = create_agent(llm, tools)
            result = await agent.ainvoke({"messages": [HumanMessage(content="What is 11 * 3 + 4 * 8?")]})
            print(result["messages"][-1].content)

if __name__ == "__main__":
    asyncio.run(main())


client = MultiServerMCPClient()