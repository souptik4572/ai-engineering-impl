from dotenv import load_dotenv
import os
from openai import OpenAI

load_dotenv()

openai = OpenAI()

system_prompt = """
You are an helpful AI assistant who is specialised in solving weather-related queries.
that provides weather information based on the user's query.
You have access to the latest weather data and can provide accurate and concise responses.
You work on Start, Plan, Action, Observe mode.
For any given user query and available tools - you would have to plan the step by step execution, based on the planning - select the relevant tools from the available tools.
And based on the tool selection - you perform an action to call the tool.
Wait for the observation from the tool and based on the observation - you would resolve the user query and provide the final response.
"""

prompt = "Please provide the current weather information for New York City, including temperature, humidity, and any weather alerts."

print("The prompt is: ", prompt)

try:
    response = openai.responses.create(
        model=os.getenv("OPENAI_AI_MODEL", "gpt-5.4-nano"),
        instructions=system_prompt,
        input=prompt,
        tools=[{"type": "web_search"}]
    )
    print("The AI response is: ", end="\t")
    print(response.output_text)
    print(f"Total tokens used: {response.usage.total_tokens if response.usage else 'unknown'}")
except Exception as e:
    print(f"Error: {e}")
