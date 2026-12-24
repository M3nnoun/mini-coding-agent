import json
from groq import Groq
from dotenv import load_dotenv
from .prompts import system_prompt
from call_function import call_function
import sys

load_dotenv()
client = Groq()


def call_model(messages, tools: list | None = None):
    """Call the model and return the full response object."""
    return client.chat.completions.create(
        model="qwen/qwen3.8-27b",
        messages=messages,
        tools=tools,
    )


def _format_tool_calls(message) -> str:
    """Return a printable string for the model's tool calls, or its text content."""
    if message.tool_calls:
        lines = []
        for tool_call in message.tool_calls:
            function_args = json.loads(tool_call.function.arguments or "{}")
            lines.append(
                f"Calling function: {tool_call.function.name}({function_args})"
            )
        return "\n".join(lines)
    return message.content or ""


def get_final_awnser(prompt: str, tools: list | None = None) -> str:
    messages = [
        {"role": "system", "content": system_prompt},
        {"role": "user", "content": prompt},
    ]
    res = call_model(messages, tools)
    return _format_tool_calls(res.choices[0].message)


def get_response_usage(prompt: str, tools: list | None = None):
    messages = [
        {"role": "system", "content": system_prompt},
        {"role": "user", "content": prompt},
    ]
    res = call_model(messages, tools=tools)
    if res.usage is None:
        raise RuntimeError("Failed API request: no usage data returned")
    message = res.choices[0].message
    print(f"Prompt tokens: {res.usage.prompt_tokens}")
    print(f"Response tokens: {res.usage.completion_tokens}")

    if message.tool_calls:
        for tool_call in message.tool_calls:
            print(call_function(tool_call,verbose=True))
    else:
        print(f"Response: {message.content}")

def agent_loop(prompt: str, tools: list | None = None,verbose:bool=False):
    MAX_ITERATION=50
    messages = [
        {"role": "system", "content": system_prompt},
        {"role": "user", "content": prompt},
        ]
    for _ in range(MAX_ITERATION):
        res = call_model(messages, tools=tools)
        if res.usage is None:
            raise RuntimeError("Failed API request: no usage data returned")
        message = res.choices[0].message
        ## calling tools
        messages.append(message)
        if message.tool_calls:
            for tool_call in message.tool_calls:
                messages.append(call_function(tool_call,verbose))
        else:
            print(f"Response: {message.content}")
            return message.content
    # Only reached if the loop exhausted without returning
    print(f"Error: agent did not finish within {MAX_ITERATION} iterations")
    sys.exit(1)