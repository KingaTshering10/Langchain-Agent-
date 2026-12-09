import json
import uuid
from pathlib import Path
from pprint import pprint
from pydantic import BaseModel, Field
from openai import AzureOpenAI
import os
from dotenv import load_dotenv

# Load the API key from the .env file
load_dotenv()

api_key = os.getenv("AZURE_OPENAI_API_KEY")
endpoint = os.getenv("AZURE_OPENAI_ENDPOINT")
deployment = os.getenv("AZURE_OPENAI_DEPLOYMENT")
api_version = os.getenv("AZURE_OPENAI_API_VERSION")

# =========================
# SUPPORT TOOL
# =========================
from langchain_core.tools import tool

class SupportTicket(BaseModel):
    """Model to capture details for raising a support ticket."""
    email_address: str = Field(..., description="Email address of the user submitting the ticket")
    description: str = Field(..., description="Description of the technical issue")

@tool(args_schema=SupportTicket)
def support_ticket(email_address: str, description: str) -> str:
    script_dir = Path.cwd()
    ticket_number = str(uuid.uuid4()).replace('-', '')[:6]
    file_name = f"ticket-{ticket_number}.txt"
    file_path = script_dir / file_name

    text = (
        f"Support ticket: {ticket_number}\n"
        f"Submitted by: {email_address}\n"
        f"Description:\n{description}"
    )
    file_path.write_text(text)

    message_json = json.dumps({
        "message": f"Support ticket {ticket_number} submitted. File saved as {file_name}"
    })
    return message_json


client = AzureOpenAI(
    azure_endpoint=endpoint,
    api_key=api_key,
    api_version=api_version
)

# =========================
# BUILD TOOL SCHEMA FOR OAI
# =========================
tools_for_oai = [
    {
        "type": "function",
        "function": {
            "name": "support_ticket",
            "description": "Submit a support ticket with email and issue description.",
            "parameters": {
                "type": "object",
                "properties": {
                    "email_address": {"type": "string", "description": "Email of the user"},
                    "description": {"type": "string", "description": "Description of the issue"},
                },
                "required": ["email_address", "description"],
            },
        },
    }
]

# =========================
# CONVERSATION LOOP
# =========================
conversation_history = [
    {
        "role": "system",
        "content": (
            "You are a helpful technical support assistant. "
            "When a user reports an issue, ask for their email address and issue description. "
            "Once you have both, call the `support_ticket` tool to create a support ticket."
            "Once support ticket is generated, inform the user."
        ),
    }
]

while True:
    user_query = input("You: ")
    if user_query.lower().strip() in ["quit", "exit"]:
        print("Conversation ended.")
        break

    conversation_history.append({"role": "user", "content": user_query})

    # === Send request to Azure OpenAI ===
    response = client.chat.completions.create(
        model=deployment,
        messages=conversation_history,
        tools=tools_for_oai,
    )

    choice = response.choices[0].message

    # === If model triggers tool ===
    if choice.tool_calls:
        tool_call = choice.tool_calls[0]
        tool_name = tool_call.function.name
        tool_input = json.loads(tool_call.function.arguments)

        print(f"\n Tool requested: {tool_name}")
        print(f" Input: {tool_input}")

        try:
            # Directly call Python function
            if tool_name == "support_ticket":
                result = support_ticket.run(tool_input)

            # Append tool and assistant tool call messages
            conversation_history.append(choice)
            conversation_history.append({
                "role": "tool",
                "tool_call_id": tool_call.id,
                "content": str(result),
            })

            # Send tool output back to model for final response
            follow_up = client.chat.completions.create(
                model=deployment,
                messages=conversation_history,
            )

            final_answer = follow_up.choices[0].message.content
            conversation_history.append({"role": "assistant", "content": final_answer})

        except Exception as e:
            final_answer = f"Error calling tool: {e}"
            conversation_history.append({"role": "assistant", "content": final_answer})

    else:
        # === Normal assistant message ===
        final_answer = choice.content
        conversation_history.append({"role": "assistant", "content": final_answer})

    print("\n=== Assistant’s Response ===")
    print(final_answer)
    print("============================\n")
