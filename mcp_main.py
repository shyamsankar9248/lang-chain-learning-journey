import asyncio
from pathlib import Path
from langchain.mcp import MCPAdapter
from langchain.agents import create_agent

from dotenv import load_dotenv
load_dotenv()

import os
os.environ['GROQ_API_KEY'] = os.getenv('GROQ')



async def main():
    async with MCPAdapter(Path("server.py")) as adapter:
        tools = await adapter.list_tools()
        agent = create_agent("groq:openai/gpt-oss-120b",tools)
        msg='what is the wether in madrid'
        replay =  await agent.ainvoke({'messages':[msg]})
        print(replay)

asyncio.run(main())