import json

def execute_tool(tool_name: str):
    if tool_name == "Read":
        arguments = json.loads(tool_call.function.arguments)
        file_path = arguments["file_path"]
        with open(file_path, 'r') as file:
                print(file.read())