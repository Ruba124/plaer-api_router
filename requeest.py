import os
import json
import requests
from dotenv import load_dotenv

# Load the API key securely from the .env file
load_dotenv()
api_key = os.getenv("OPENROUTER_API_KEY")

if not api_key:
    raise ValueError("Please make sure OPENROUTER_API_KEY is set inside your .env file")

url = "https://openrouter.ai/api/v1/chat/completions"
headers = {
    "Authorization": f"Bearer {api_key}",
    "Content-Type": "application/json",
}

# Prompt the user to enter a football player's name
player_name = input("Enter the name of the football player: ")

print(f"\nFetching information for {player_name}...")

# Send the request to OpenRouter
response = requests.post(
    url=url,
    headers=headers,
    data=json.dumps({
        "model": "openai/gpt-4o-mini",
        # "model": "meta-llama/llama-3.3-70b-instruct:free",
        "messages": [
            {
                "role": "system",
                "content": "You are a football expert. Provide concise and useful information about the player,we are now in 2026 ,including their current club, position, and key achievements in clear bullet points."
            },
            {
                "role": "user",
                "content": f"Give me information about the player: {player_name}"
            }
        ]
    })
)

# Check if the request was successful
if response.status_code != 200:
    print(f"API Error: {response.status_code}")
    print(response.text)
    exit()

# Extract and print the AI response
res_json = response.json()
ai_message = res_json['choices'][0]['message']['content']

print(f"\n--- Player Information: {player_name} ---")
print(ai_message)