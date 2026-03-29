import os
from groq import Groq
from dotenv import load_dotenv

# Load environment variables from the .env file
load_dotenv()

def think(text_prompt):
    """
    Sends the user's text to the Llama-3 model via Groq API and returns the response.
    """
    api_key = os.environ.get("GROQ_API_KEY")
    if not api_key or api_key == "your_api_key_here":
        return "Error: Groq API key is missing. Please add it to the .env file."
        
    try:
        # Initialize Groq client
        client = Groq(api_key=api_key)
        
        chat_completion = client.chat.completions.create(
            messages=[
                {
                    "role": "system",
                    # Instructing the AI to be concise since we are reading it out loud
                    "content": "You are a helpful, smart, and friendly AI voice assistant named Jarvis. Always reply in exactly 1 or 2 short sentences because your answers will be spoken out loud. Do not use emojis."
                },
                {
                    "role": "user",
                    "content": text_prompt,
                }
            ],
            # Using the extremely fast and free Llama 3.1 model
            model="llama-3.1-8b-instant",
            temperature=0.7,
            max_tokens=150,
        )
        # Extract and return the assistant's typed response
        response_text = chat_completion.choices[0].message.content
        return response_text
        
    except Exception as e:
        print(f"Error communicating with Brain (Groq API): {e}")
        return "Sorry, my brain module encountered an error."

if __name__ == "__main__":
    # Test the brain locally
    print("Testing the Brain module...")
    test_question = "What is the capital of India?"
    print(f"You asked: {test_question}")
    answer = think(test_question)
    print(f"Jarvis says: {answer}")
