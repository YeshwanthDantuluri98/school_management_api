import json

from fastapi import APIRouter, Depends, HTTPException
from pydantic import BaseModel
from sqlalchemy.ext.asyncio import AsyncSession

from app.database import get_db
from app.ai.openai_client import client
from app.ai.school_tools import (
    get_school_summary,
    get_all_students,
    get_students_by_class_section,
    get_all_teachers,
    get_teachers_by_subject,
)


router = APIRouter(
    prefix="/ai",
    tags=["AI - Direct OpenAI"]
)


class ChatRequest(BaseModel):
    message: str


tools = [
    {
        "type": "function",
        "name": "get_school_summary",
        "description": "Get the total number of students and teachers in the school.",
        "parameters": {
            "type": "object",
            "properties": {},
            "required": [],
        },
    },
    {
        "type": "function",
        "name": "get_all_students",
        "description": "Get all students from the school management system.",
        "parameters": {
            "type": "object",
            "properties": {},
            "required": [],
        },
    },
    {
        "type": "function",
        "name": "get_students_by_class_section",
        "description": "Get students from a specific class and section.",
        "parameters": {
            "type": "object",
            "properties": {
                "class_name": {
                    "type": "string",
                    "description": "Class name, for example 10th, 9th, 8th",
                },
                "section": {
                    "type": "string",
                    "description": "Section name, for example A, B, C",
                },
            },
            "required": ["class_name", "section"],
        },
    },
    {
        "type": "function",
        "name": "get_all_teachers",
        "description": "Get all teachers from the school management system.",
        "parameters": {
            "type": "object",
            "properties": {},
            "required": [],
        },
    },
    {
        "type": "function",
        "name": "get_teachers_by_subject",
        "description": "Get teachers by subject name.",
        "parameters": {
            "type": "object",
            "properties": {
                "subject": {
                    "type": "string",
                    "description": "Subject name, for example Mathematics, Science, English",
                }
            },
            "required": ["subject"],
        },
    },
]


async def call_tool(
    tool_name: str,
    arguments: dict,
    db: AsyncSession
):
    if tool_name == "get_school_summary":
        return await get_school_summary(db)

    if tool_name == "get_all_students":
        return await get_all_students(db)

    if tool_name == "get_students_by_class_section":
        return await get_students_by_class_section(
            db=db,
            class_name=arguments["class_name"],
            section=arguments["section"],
        )

    if tool_name == "get_all_teachers":
        return await get_all_teachers(db)

    if tool_name == "get_teachers_by_subject":
        return await get_teachers_by_subject(
            db=db,
            subject=arguments["subject"],
        )

    raise HTTPException(
        status_code=400,
        detail=f"Invalid tool name: {tool_name}"
    )


@router.post("/direct-chat")
async def direct_chat(
    request: ChatRequest,
    db: AsyncSession = Depends(get_db)
):
    input_messages = [
        {
            "role": "system",
            "content": (
                "You are an AI assistant for a school management system. "
                "Use the available tools whenever the user asks about students, teachers, "
                "student counts, teacher counts, classes, sections, or subjects. "
                "Answer in a clear and simple way."
            ),
        },
        {
            "role": "user",
            "content": request.message,
        },
    ]

    response = await client.responses.create(
        model="gpt-4o-mini",
        input=input_messages,
        tools=tools,
    )

    tool_calls = [
        item for item in response.output
        if item.type == "function_call"
    ]

    if not tool_calls:
        return {
            "approach": "direct_openai_tool_calling",
            "answer": response.output_text,
        }

    for tool_call in tool_calls:
        arguments = json.loads(tool_call.arguments or "{}")

        tool_result = await call_tool(
            tool_name=tool_call.name,
            arguments=arguments,
            db=db,
        )

        input_messages.append(tool_call)
        input_messages.append(
            {
                "type": "function_call_output",
                "call_id": tool_call.call_id,
                "output": json.dumps(tool_result),
            }
        )

    final_response = await client.responses.create(
        model="gpt-4o-mini",
        input=input_messages,
        tools=tools,
    )

    return {
        "approach": "direct_openai_tool_calling",
        "answer": final_response.output_text,
    }