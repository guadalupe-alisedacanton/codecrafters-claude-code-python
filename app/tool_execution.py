import json
from typing import Any


def execute_tool(tool_call: dict[str: Any]):
    function = tool_call.function
    id = tool_call.id
    content = ""
    if function.name == "Read":
        arguments = json.loads(function.arguments)
        file_path = arguments["file_path"]
        with open(file_path, 'r') as file:
            content = file.read()


    return {
        "role": "tool",
        "tool_call_id": id,
        "content": content
        }