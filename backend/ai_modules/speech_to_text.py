import whisper
from config import Config
import os

class SpeechToText:
    def __init__(self):
        # Load Whisper model (base = 74M params, good balance)
        try:
            self.model = whisper.load_model(Config.WHISPER_MODEL)
            print(f"✅ Whisper model '{Config.WHISPER_MODEL}' loaded")
        except Exception as e:
            print(f"❌ Error loading Whisper model: {e}")
            self.model = None

    def transcribe(self, audio_path, language='en'):
        """
        Convert audio to text
        """
        if not self.model:
            print("❌ Whisper model not initialized")
            return ""
            
        if not os.path.exists(audio_path):
            print(f"❌ Audio file not found: {audio_path}")
            return ""

        try:
            result = self.model.transcribe(
                audio_path,
                language=language,
                fp16=False  # Use CPU-compatible mode
            )
            
            text = result['text'].strip()
            return text
        except Exception as e:
            print(f"❌ Transcription error: {e}")
            return ""

# Global instance
stt = SpeechToText()
