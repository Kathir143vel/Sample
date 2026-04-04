import os
from dotenv import load_dotenv
from groq import Groq
from groq import APIError, RateLimitError, AuthenticationError

load_dotenv()
client = Groq(api_key=os.getenv("GROQ_API_KEY"))

def chat(user_message, conversation_history):
    conversation_history.append({
        "role": "user",
        "content": user_message
    })
    
    try:
        response = client.chat.completions.create(
            # model="mixtral-8x7b-32768",   # Groq's fast open-source model
            model="llama-3.3-70b-versatile",   # Groq's fast open-source model
            messages=conversation_history
        )
        
        assistant_message = response.choices[0].message.content
        conversation_history.append({
            "role": "assistant", 
            "content": assistant_message
        })
        
        return assistant_message
    
    except AuthenticationError:
        error_msg = "❌ Authentication Error: Invalid API key. Please check your GROQ_API_KEY in the .env file."
        conversation_history.pop()  # Remove the user message we just added
        return error_msg
    
    except RateLimitError:
        error_msg = "⏱️ Rate Limit Exceeded: You've hit the API rate limit. Please wait a moment and try again."
        conversation_history.pop()  # Remove the user message we just added
        return error_msg
    
    except APIError as e:
        error_msg = f"🔴 API Error: {str(e)}"
        conversation_history.pop()  # Remove the user message we just added
        return error_msg

def main():
    print("🤖 AI Chatbot (type 'quit' to exit)")
    print("-" * 40)
    
    history = [
        {"role": "system", "content": "You are a helpful assistant."}
    ]
    
    while True:
        user_input = input("\nYou: ")
        if user_input.lower() == 'quit':
            break
        
        response = chat(user_input, history)
        print(f"\nAI: {response}")

if __name__ == "__main__":
    main()