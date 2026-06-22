from fastapi import APIRouter
from pydantic import BaseModel

from agents import Agent, Runner
from agents.mcp import MCPServerStdio


router = APIRouter(
    prefix="/ai",
    tags=["AI - MCP Agent"]
)


class MCPChatRequest(BaseModel):
    message: str


@router.post("/mcp-chat")
async def mcp_chat(request: MCPChatRequest):
    async with MCPServerStdio(
        params={
            "command": "python",
            "args": ["-m", "app.mcp_server.server"],
        }
    ) as mcp_server:

        agent = Agent(
            name="School Management MCP Agent",
            instructions=(
                "You are an AI assistant for a school management system. "
                "Use MCP tools to answer questions about students and teachers. "
                "When the user asks for school data, use the available MCP tools. "
                "If the user asks to create a student or teacher, use the correct MCP tool. "
                "Keep responses simple and clear."
            ),
            mcp_servers=[mcp_server],
        )

        result = await Runner.run(
            starting_agent=agent,
            input=request.message,
        )

        return {
            "approach": "mcp_agent",
            "answer": result.final_output,
        }