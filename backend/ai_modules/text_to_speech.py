import pyttsx3
import os
import threading

class TextToSpeech:
    def __init__(self):
        try:
            # Initialize engine to check if it works
            engine = pyttsx3.init()
            print("[OK] pyttsx3 (SAPI5) initialized")
        except Exception as e:
            print(f"[ERROR] pyttsx3 Init Error: {e}")
    
    def speak(self, text, output_path):
        """Convert text to speech and save as audio file via SAPI5"""
        try:
            dirname = os.path.dirname(output_path)
            if dirname:
                os.makedirs(dirname, exist_ok=True)
                
            def run_engine():
                # Re-init engine in thread to be safe with COM
                engine = pyttsx3.init()
                # Set properties (optional)
                engine.setProperty('rate', 150) # Speed
                
                # Save to file
                engine.save_to_file(text, output_path)
                engine.runAndWait()
                
            # Run in thread to prevent blocking GIL/UI loop if any
            t = threading.Thread(target=run_engine)
            t.start()
            t.join()
            
            # Verify file created
            if os.path.exists(output_path) and os.path.getsize(output_path) > 0:
                return output_path
            else:
                print("[ERROR] TTS: File creation failed or empty")
                return None
                
        except Exception as e:
            print(f"[ERROR] TTS Error: {e}")
            return None

# Global instance
tts = TextToSpeech()
