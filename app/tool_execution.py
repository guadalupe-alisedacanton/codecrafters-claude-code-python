import json
from typing import Any
import subprocess

def execute_tool(tool_call: dict[str: Any]):
    function = tool_call.function
    id = tool_call.id
    content = ""
    arguments = json.loads(function.arguments)
    if function.name == "Read":
        content = read_tool(arguments)
    elif function.name == "Write":
        content = write_tool(arguments)
    elif function.name == "Bash":
        content = bash_tool(arguments)

    return {
        "role": "tool",
        "tool_call_id": id,
        "content": content
        }

def read_tool(function_arguments: dict[str, Any]):
    """
    Reads and outputs the content to the file at the specified path
    """
    file_path = function_arguments["file_path"]
    with open(file_path, 'r') as file:
        return file.read()

def write_tool(function_arguments: dict[str, Any]):
    """
    Write the content to the file at the specified path
     - If the file doesn't exist, create it
     - If the file exists, overwrite it with the new content
    """
    file_path = function_arguments["file_path"]
    content = function_arguments["content"]
    with open(file_path, 'w') as file:
        file.write(content)
    return content

def bash_tool(function_arguments: dict[str, Any]):
    command = function_arguments["command"]
    result = subprocess.run(command, shell=True, capture_output=True, text=True)
    return result.stderr + result.stdout