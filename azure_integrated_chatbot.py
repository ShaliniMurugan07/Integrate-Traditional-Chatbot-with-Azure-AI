import os
import re
import random
from datetime import datetime
from openai import AzureOpenAI

# ========================= AZURE CONFIGURATION =========================
# 1. Create free Azure account → https://azure.microsoft.com/free
# 2. In Azure Portal: Create "Azure OpenAI" resource
# 3. Deploy a model (recommended: gpt-4o-mini or gpt-35-turbo) → note the deployment name
# 4. Replace the three placeholders below with your own values
# =====================================================================

AZURE_ENDPOINT = "https://YOUR-RESOURCE-NAME.openai.azure.com/"   # e.g. https://myai.openai.azure.com/
AZURE_API_KEY = "YOUR-AZURE-OPENAI-KEY-HERE"                     # from Keys & Endpoint blade
AZURE_DEPLOYMENT = "gpt-4o-mini"                                 # exact name you deployed
API_VERSION = "2025-04-01-preview"                               # latest as of March 2026

client = AzureOpenAI(
    azure_endpoint=AZURE_ENDPOINT,
    api_key=AZURE_API_KEY,
    api_version=API_VERSION
)

def get_response(user_input):
    user_input = user_input.lower().strip()
    
    # === TRADITIONAL RULE-BASED PART (fast & reliable) ===
    if re.search(r'\b(hello|hi|hey|good morning|good afternoon)\b', user_input):
        responses = ["Hello! How can I assist you today?", 
                     "Hi there! Ready for some AI magic?", 
                     "Hey! Let's chat."]
        return random.choice(responses)
        
    elif re.search(r'how are you|how r u', user_input):
        return "I'm doing great – powered by both rules and Azure AI!"
        
    elif re.search(r'what is your name|who are you', user_input):
        return "I'm HybridBot – a traditional rule-based chatbot enhanced with Azure OpenAI!"
        
    elif re.search(r'time|clock|what time is it', user_input):
        current_time = datetime.now().strftime("%I:%M %p")
        return f"The current time is {current_time}."
        
    elif re.search(r'weather|how is the weather', user_input):
        return "I don't have live weather (traditional part), but I can ask Azure AI for anything else!"
        
    elif re.search(r'joke|tell me a joke|funny', user_input):
        jokes = [
            "Why don't scientists trust atoms? Because they make up everything!",
            "Why did the scarecrow win an award? Because he was outstanding in his field!"
        ]
        return random.choice(jokes)
        
    elif re.search(r'bye|goodbye|see you|exit', user_input):
        return "Goodbye! Thanks for chatting with the hybrid traditional + Azure AI bot!"

    # === AZURE OPENAI INTEGRATION (AI fallback for everything else) ===
    else:
        try:
            response = client.chat.completions.create(
                model=AZURE_DEPLOYMENT,
                messages=[
                    {"role": "system", "content": "You are a helpful, friendly assistant integrated into a traditional chatbot. Keep answers concise and engaging."},
                    {"role": "user", "content": user_input}
                ],
                max_tokens=300,
                temperature=0.7
            )
            return response.choices[0].message.content.strip()
        except Exception as e:
            return f"Sorry, the Azure AI service is currently unavailable. Error: {str(e)[:100]}"

# ===================== MAIN CHAT LOOP =====================
print("=== Hybrid Traditional + Azure OpenAI Chatbot ===")
print("Chatbot: Hello! I'm a traditional chatbot with Azure AI superpowers.")
print("Type 'bye' to exit.\n")

while True:
    user_input = input("You: ")
    if user_input.lower() in ['bye', 'goodbye', 'exit', 'quit']:
        print("Chatbot:", get_response(user_input))
        break
    print("Chatbot:", get_response(user_input))
