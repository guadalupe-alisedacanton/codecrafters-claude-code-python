import json

def execute_tool(tool_params: dict[str: Any], tool_call_id: int):
    if tool_params.name == "Read":
        arguments = json.loads(tool_params.function.arguments)
        file_path = arguments["file_path"]
        with open(file_path, 'r') as file:
            content = file.read()


    return {
        "role": "tool",
        "tool_call_id": tool_call_id,
        "content": content
        }