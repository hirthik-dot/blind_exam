from ai_modules.text_to_speech import tts
import os

print("Testing TTS...")
output_file = "test_audio.mp3"

if os.path.exists(output_file):
    os.remove(output_file)

try:
    tts.speak("This is a test of the emergency broadcast system.", output_file)
    if os.path.exists(output_file):
        size = os.path.getsize(output_file)
        print(f"✅ Success! File created ({size} bytes)")
    else:
        print("❌ File not created")
except Exception as e:
    print(f"❌ Error: {e}")
