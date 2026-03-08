import whisper
from config import Config
import os

class SpeechToText:
    def __init__(self):
        # Load Whisper model (base = 74M params, good balance)
        try:
            self.model = whisper.load_model(Config.WHISPER_MODEL)
            print(f"[OK] Whisper model '{Config.WHISPER_MODEL}' loaded")
        except Exception as e:
            print(f"[ERROR] Error loading Whisper model: {e}")
            self.model = None

    def transcribe(self, audio_path, language='en', initial_prompt=None):
        """
        Convert audio to text
        """
        if not self.model:
            print("[ERROR] Whisper model not initialized")
            return ""
            
        if not os.path.exists(audio_path):
            print(f"[ERROR] Audio file not found: {audio_path}")
            return ""

        try:
            result = self.model.transcribe(
                audio_path,
                language="en",
                task="transcribe",
                fp16=False,
                initial_prompt=initial_prompt
            )
            
            text = result['text'].strip()
            return text
        except Exception as e:
            print(f"[ERROR] Transcription error: {e}")
            return ""

# Global instance
stt = SpeechToText()
