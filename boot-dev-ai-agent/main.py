import os
import sys
from dotenv import load_dotenv
from openai import OpenAI
from openai.types.chat import ChatCompletionMessageParam
import argparse
from prompts import system_prompt
from call_function import available_functions, call_function
from utils import to_message_param
from config import MAX_ITERATIONS

load_dotenv()

ai_api_key = os.getenv("AI_API_KEY")
ai_model = os.getenv("AI_MODEL", "gpt-4.1-mini")
base_url = os.getenv("AI_BASE_URL", "https://api.openai.com/v1")

if ai_api_key is None:
    raise RuntimeError(
        "AI_API_KEY is not set in the environment variables.")

client = OpenAI(
    api_key=ai_api_key,
    base_url=base_url
)


parser = argparse.ArgumentParser(description="Chatbot")
parser.add_argument("user_prompt", type=str, help="User Prompt")
parser.add_argument("--verbose", action="store_true",
                    help="Enable verbose output")
args = parser.parse_args()

messages: list[ChatCompletionMessageParam] = [
    {
        "role": "system",
        "content": system_prompt
    }
]


def makeAiCall(content, verbose=False):
    messages.append({
                    "role": "user",
                    "content": content
                    })
    completion_tokens = 0
    prompt_tokens = 0
    for _ in range(MAX_ITERATIONS):
        response = client.chat.completions.create(
            model=ai_model,
            messages=messages,
            tools=available_functions,
        )
        if response is None or response.usage is None:
            raise RuntimeError(
                "AI didn't respond properly - please try again!")
        completion_tokens += response.usage.completion_tokens
        prompt_tokens += response.usage.prompt_tokens
        message = response.choices[0].message
        messages.append(to_message_param(message))
        if not message.tool_calls:
            return (completion_tokens, prompt_tokens, message.content)
        for tool_call in message.tool_calls:
            function = getattr(tool_call, "function", None)
            if function is None:
                continue
            result_message = call_function(tool_call, verbose)
            if not result_message["content"]:
                raise RuntimeError(
                    f"Function {function.name} returned no content - please check the function implementation.")
            if verbose:
                print(f"-> {result_message['content']}")
            messages.append(to_message_param(result_message))
    print(
        f"Error: Agent stopped after {MAX_ITERATIONS} iterations without producing a final response.")
    sys.exit(1)


def main():
    print("Hello from boot-dev-ai-agent!", end="\n\n")
    content = args.user_prompt
    completion_tokens, prompt_tokens, response_content = makeAiCall(
        content, args.verbose)
    if args.verbose:
        print("User prompt:", content, end="\n")
        print("Prompt tokens:", prompt_tokens, end="\n")
        print("Response tokens:", completion_tokens, end="\n")
    print("Response: ", response_content, end="\n")


if __name__ == "__main__":
    main()
