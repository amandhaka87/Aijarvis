import time
from listen import listen
from speak import speak
from brain import think
from skills import execute_skill

def main():
    """
    The main loop that ties the assistant's ears, brain, and mouth together.
    """
    # Greet the user when the application starts
    speak("Hello, I am Jarvis. All systems are initialized and my brain is online. How can I assist you today?")
    
    # Enter the continuous conversation loop
    while True:
        # Step 1: Listen to the user (Kaan)
        user_input = listen()
        
        # If the user said nothing or there was an error, skip to the next loop iteration
        if not user_input or user_input.strip() == "":
            print("Did not catch that, listening again...")
            continue
            
        print(f"\nUser: {user_input}")
            
        # Check if the user wants to stop the assistant
        if any(word in user_input.lower() for word in ["stop", "exit", "quit", "bye", "goodbye"]):
            speak("Goodbye! Shutting down systems.")
            break
            
        # Step 1.5: Identify local skills (Haath-Pair)
        skill_response = execute_skill(user_input)
        
        # If a local computer skill like opening an app was executed
        if skill_response:
            speak(skill_response)
        
        # Step 2: If no local skill, ask the Groq AI brain for a conversational response
        else:
            print("Jarvis is thinking...")
            response = think(user_input)
            
            # Step 3: Speak the AI's response
            speak(response)
        
        # Small pause before listening again to prevent recording its own immediate echo
        time.sleep(1)

if __name__ == "__main__":
    print("Starting Main Loop...")
    try:
        main()
    except KeyboardInterrupt:
        print("\nShutting down by keyboard interrupt...")
        speak("System interrupted. Shutting down.")
