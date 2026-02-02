from text_to_speech.text_to_speech import TextToSpeech


class TTSManager:
    def __init__(self):
        try:
            self.tts = TextToSpeech()
            print("✓ Text-to-speech initialized")
        except Exception as e:
            print(f"⚠ TTS failed: {e}")
            self.tts = None

    def _init_tts(self):
        self.tts = TextToSpeech()

    def speak(self, text: str):
        """
        Speak text using TTS.
        
        Args:
            response: The assistant's response text
        """
        if self.tts:
            try:
                # Clean the response for better TTS
                self.tts.speak(text, block=True)
                self.tts.shutdown()
                self._init_tts()
            except Exception as e:
                print(f"TTS Error: {e}")
