# standard library imports
import os

# third-party imports 
from openai import OpenAI
from dotenv import load_dotenv

# local module imports
from tools import TOOLS, run_tool
from Utilities.utilities import log

load_dotenv()


client = OpenAI(
    base_url=os.getenv("BASE_URL"),
    api_key=os.getenv("API_KEY")
)

messages = []
MAX_STEPS = 5
messages.append(
    {
        "role": "system",
        "content": "You are a humble agent and you answer everything within 10 words."
    }
)

while True:
    user_input = input("\nRV: ")

    if user_input.lower() in ['exit', 'bye', 'quit']:
        print("Exiting the chat. Goodbye!")
        break

    messages.append(
        {
            "role": "user",
            "content": user_input
        }
    )

    
    for step in range(MAX_STEPS):
        response = client.chat.completions.create(
            model=os.getenv("MODEL"),
            messages=messages,
            tools=TOOLS
        )

        
        msg = response.choices[0].message
        if not msg.tool_calls:
            break

        log(f"Step {step + 1}: model requested {len(msg.tool_calls)} tool call(s).")
        messages.append(msg)

        for tool_call in msg.tool_calls:
            result = run_tool(tool_call)
            messages.append(
                {
                    "role": "tool",
                    "tool_id": tool_call.id,
                    "content": str(result)
                }
            )

    else:
        fallback_msg = "I couldn't find an answer within the allowed steps."
        messages.append(
            {
                "role": "assistant",
                "content": fallback_msg
            }
        )
        print(f"\nAI: {fallback_msg}")
        continue        


    messages.append(
        {
            "role": "assistant",
            "content": msg.content  
        }
    )

    print(f"\nAI: {msg.content or ''}")        

    


