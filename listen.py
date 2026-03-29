import speech_recognition as sr
import sounddevice as sd
import soundfile as sf
import tempfile
import os

def listen():
    """
    Listens to the microphone using sounddevice and converts speech to text using Google API.
    """
    recognizer = sr.Recognizer()
    fs = 16000  # Standard audio sample rate
    duration = 5  # Record for exactly 5 seconds
    
    print("Listening (Please speak now for 5 seconds)...")
    try:
        # 1. Record audio from Microphone
        recording = sd.rec(int(duration * fs), samplerate=fs, channels=1)
        sd.wait()  # Wait until the 5 seconds recording is finished
        
        # 2. Save the recording temporarily as a WAV file
        temp_dir = tempfile.gettempdir()
        temp_path = os.path.join(temp_dir, "jarvis_temp_audio.wav")
        sf.write(temp_path, recording, fs)
        
        print("Recognizing your voice...")
        
        # 3. Read the WAV file back into SpeechRecognition
        with sr.AudioFile(temp_path) as source:
            audio = recognizer.record(source)
            
        # 4. Ask Google API to convert the audio into text (English-India)
        text = recognizer.recognize_google(audio, language='en-in')
        print(f"You said: '{text}'")
        return text
            
    except sr.UnknownValueError:
        print("Sorry, I could not understand the audio.")
        return ""
    except sr.RequestError as e:
        print(f"Internet error or Google API limit reached: {e}")
        return ""
    except Exception as e:
        print(f"An unexpected error occurred: {e}")
        return ""

if __name__ == "__main__":
    text = listen()
