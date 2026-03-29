import pyttsx3

def speak(text):
    """
    Converts text to speech using pyttsx3.
    """
    # Initialize the TTS engine
    engine = pyttsx3.init()
    
    # Configure voice properties
    voices = engine.getProperty('voices')
    # Use index 0 for default Windows voice (usually David/male). Index 1 is usually Zira/female.
    if len(voices) > 0:
        engine.setProperty('voice', voices[0].id)
        
    # Set speaking rate (words per minute)
    engine.setProperty('rate', 160) 
    
    print(f"Jarvis: {text}")
    engine.say(text)
    engine.runAndWait()

if __name__ == "__main__":
    speak("Hello, I am Jarvis. My voice module is now online.")
