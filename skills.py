import webbrowser
import os
import wikipedia

def execute_skill(command):
    """
    Checks if the voice command matches any specific PC skill and executes it.
    Returns a text response if a skill was executed, or None if it's a general conversation question.
    """
    command = command.lower()
    
    # Skill 1: Play YouTube videos
    if "play" in command and "youtube" in command:
        # Extract song or video name from the command
        song = command.replace("play", "").replace("on youtube", "").replace("youtube", "").strip()
        print(f"Playing '{song}' on YouTube...")
        webbrowser.open(f"https://www.youtube.com/results?search_query={song}")
        return f"Playing {song} on YouTube for you right now."
        
    # Skill 2: Open System Applications
    elif "open notepad" in command:
        os.system("notepad")
        return "I have opened Notepad for you."
    elif "open calculator" in command:
        os.system("calc")
        return "I have launched the calculator."
    elif "open chrome" in command or "open browser" in command:
        # Opens default web browser
        webbrowser.open("http://www.google.com")
        return "Opening your web browser now."
        
    # Skill 3: Search Wikipedia for facts
    elif "wikipedia" in command:
        # Clean the query
        query = command.replace("search", "").replace("wikipedia", "").replace("for", "").strip()
        if not query:
            return "What would you like to search on Wikipedia?"
            
        print(f"Searching Wikipedia for: {query}")
        try:
            # Get an exact 2-sentence summary
            results = wikipedia.summary(query, sentences=2)
            return f"According to Wikipedia: {results}"
        except wikipedia.exceptions.DisambiguationError:
            return "There are too many different pages for that topic. Please be more specific."
        except Exception:
            return "Sorry, I could not find anything on Wikipedia about that topic."
            
    # Skill 4: Telling Time
    elif "what time is it" in command or "tell me the time" in command:
        from datetime import datetime
        now = datetime.now()
        current_time = now.strftime("%I:%M %p")
        return f"The current time is {current_time}."
    
    # If the command is just a normal question "what is...", "who is...", returning None sends it to Groq AI
    return None
