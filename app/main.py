import argparse
import os
import sys

from app.completions import execute_completion
from app.tool_execution import execute_tool


def main():
    p = argparse.ArgumentParser()
    p.add_argument("-p", required=True)
    args = p.parse_args()

    """
    messages = [{ role: "user", content: prompt }]

    loop:
        response = call_api(messages)
        append response message to messages

        if response has no tool_calls:
            print response.content
            exit

        for each tool_call in response.tool_calls:
            result = execute_tool(tool_call)
            append {
                role: "tool",
                tool_call_id: tool_call.id,
                content: result
            } to messages
    """
    messages = [{"role": "user", "content": args.p}]
    while True:
        responses = execute_completion(messages)
        message = responses.choices[0].message
        messages.append(message)

        if not responses.choices or len(responses.choices) == 0:
            raise RuntimeError("no choices in response")

        # You can use print statements as follows for debugging, they'll be visible when running tests.
        print("Logs from your program will appear here!", file=sys.stderr)

        tool_calls = message.tool_calls

        if tool_calls is None:
            print(message.content)
            return

        for tool_call in tool_calls:
            tool_result = execute_tool(tool_call)
            messages.append(tool_result)
    

if __name__ == "__main__":
    main()
