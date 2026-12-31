import os
import json
from dotenv import load_dotenv
from openai import OpenAI
from openai.types.chat import ChatCompletionMessageParam, ChatCompletionToolUnionParam
from typing import cast
import argparse
from prompts import system_prompt
from call_function import available_functions

load_dotenv()

openai_api_key = os.getenv("OPENROUTER_API_KEY")
openai_model = os.getenv("OPENAI_MODEL", "gpt-4.1-mini")

if openai_api_key is None:
    raise RuntimeError(
        "OPENROUTER_API_KEY is not set in the environment variables.")

client = OpenAI(api_key=openai_api_key)


parser = argparse.ArgumentParser(description="Chatbot")
parser.add_argument("user_prompt", type=str, help="User Prompt")
parser.add_argument("--verbose", action="store_true",
                    help="Enable verbose output")
args = parser.parse_args()

messages: list[ChatCompletionMessageParam] = [
    # {
    #     "role": "system",
    #     "content": "You are a very helpful and polite assistant speaking in a very polite manner - trying to answer everything that has been asked to you in simple and plain understandable english with utmost respect"
    # },
    {
        "role": "system",
        "content": system_prompt
    }
]


def makeAiCall(content):
    messages.append({
                    "role": "user",
                    "content": content
                    })
    response = client.chat.completions.create(
        model=openai_model,
        messages=messages,
        tools=available_functions,
    )
    if response is None or response.usage is None:
        raise RuntimeError("AI didn't respond properly - please try again!")
    completion_tokens = response.usage.completion_tokens
    prompt_tokens = response.usage.prompt_tokens
    message = response.choices[0].message
    for tool_call in message.tool_calls or []:
        function = getattr(tool_call, "function", None)
        if function is None:
            continue
        function_args = json.loads(function.arguments or "{}")
        print(f"Calling function: {function.name}({function_args})")
    response_content = message.content
    return (completion_tokens, prompt_tokens, response_content)


def main():
    print("Hello from boot-dev-ai-agent!", end="\n\n")
    content = args.user_prompt
    completion_tokens, prompt_tokens, response_content = makeAiCall(content)
    if args.verbose:
        print("User prompt:", content, end="\n")
        print("Prompt tokens:", prompt_tokens, end="\n")
        print("Response tokens:", completion_tokens, end="\n")
    print("Response: ", response_content, end="\n")


if __name__ == "__main__":
    main()
