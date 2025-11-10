# day1a_agent.py
import os
from dotenv import load_dotenv
import google.generativeai as genai

# Load API key
load_dotenv()
genai.configure(api_key=os.getenv("GOOGLE_API_KEY"))

# CORRECT MODEL: Gemini 2.5 Flash (November 2025)
model = genai.GenerativeModel("gemini-2.5-flash")

# Dummy tool
def get_weather(city):
    return f"The weather in {city} is sunny and 30°C."

# Agent logic
def agent_run(prompt):
    reasoning_prompt = f"""
You are a smart assistant.
If the user asks about weather, respond with: get_weather("<city_name>")
Otherwise, reply normally.

User: "{prompt}"
"""

    try:
        response = model.generate_content(reasoning_prompt)
        text = response.text.strip().lower()

        # Check if LLM suggests using the tool
        if "get_weather" in text or "weather" in prompt.lower():
            city = "Dhaka" if "dhaka" in prompt.lower() else "New York"
            result = get_weather(city)
            return f"(Action: get_weather)\n{result}"
        else:
            return f"(Action: none)\n{response.text}"

    except Exception as e:
        return f"Error: {str(e)}"

# Interactive loop
if __name__ == "__main__":
    print("Agent ready! Type 'quit' to exit.")
    while True:
        user_input = input("You: ")
        if user_input.lower() in ["quit", "exit"]:
            print("Agent: Goodbye!")
            break
        result = agent_run(user_input)
        print("Agent:", result)
        print("----")