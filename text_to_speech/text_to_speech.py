"""
Cross-Platform Thread-based Text-to-Speech Converter (pyttsx3)
- Works on macOS, Windows, and Linux
- Engine is created and used entirely within the worker thread (required on macOS)
- Uses 'finished-utterance' to confirm real end of speech before marking task done
"""

import threading
import queue
import time
import platform
import pyttsx3


class TextToSpeech:
    """Cross-platform TTS class using threading to handle platform-specific quirks."""

    def __init__(self, rate=140, volume=0.8, voice_index=None):
        """
        Initialize the TTS engine with parameters.

        Args:
            rate: Speech rate in words per minute (default: 170)
            volume: Volume level 0.0 to 1.0 (default: 0.8)
            voice_index: Index of voice to use (default: None -> system default)
        """
        self.rate = rate
        self.volume = volume
        self.voice_index = voice_index
        
        # Detect platform
        self.platform = platform.system()
        self.driver_name = self._get_driver_name()

        # Threading components
        self.speech_queue = queue.Queue()
        self.engine = None
        self.running = True

        # Event signaled by 'finished-utterance'
        self._utter_done = threading.Event()
        self._utter_done.set()  # nothing playing initially

        # Start the TTS thread
        self.tts_thread = threading.Thread(target=self._tts_worker, daemon=True, name="TTS-Worker")
        self.tts_thread.start()

    def _get_driver_name(self):
        """Get the appropriate driver name for the current platform."""
        system = self.platform.lower()
        if system == 'windows':
            return 'sapi5'
        else:
            return 'nsss' # macOS

    def _init_engine(self):
        """Initialize the pyttsx3 engine in the worker thread."""
        try:
            # Initialize with platform-specific driver
            if self.driver_name:
                self.engine = pyttsx3.init(driverName=self.driver_name)
            else:
                self.engine = pyttsx3.init()
            
            self.engine.setProperty('rate', self.rate)
            self.engine.setProperty('volume', self.volume)

            # Voice selection by index (optional)
            try:
                voices = self.engine.getProperty('voices')
                if (
                    self.voice_index is not None
                    and voices
                    and 0 <= self.voice_index < len(voices)
                ):
                    self.engine.setProperty('voice', voices[self.voice_index].id)
            except Exception:
                pass

            self.engine.connect('finished-utterance', self._on_finished_utterance)
            
            if self.platform == 'Windows':
                time.sleep(0.3)
                self.speak(" ")
                time.sleep(0.2)
            
        except Exception as e:
            print(f"Error initializing TTS engine: {e}")
            raise

    def _on_finished_utterance(self, name, completed):
        """Called by pyttsx3 when an utterance ends."""
        # Set the event regardless; caller can inspect 'completed' if needed.
        self._utter_done.set()

    # ------------ worker thread ------------

    def _tts_worker(self):
        """Worker thread that processes the speech queue."""
        try:
            self._init_engine()  # engine created in this thread
        except Exception as e:
            print(f"Failed to initialize TTS engine: {e}")
            self.running = False
            return

        while self.running:
            try:
                # Wait for text to speak (timeout allows checking 'running')
                text = self.speech_queue.get(timeout=0.2)
            except queue.Empty:
                continue

            if text is None:  # Shutdown signal
                self.speech_queue.task_done()
                break

            try:
                # Speak the text and wait for actual end of speech
                to_say = text.strip()
                if to_say:
                    self._utter_done.clear()
                    # Give the utterance a name so it appears in the callback if you log it
                    self.engine.say(to_say, name="utt")
                    self.engine.runAndWait()  # blocks until command queue drains
                    
                    # Confirm the real end via event (covers rare early returns)
                    # Timeout based on text length with reasonable bounds
                    timeout = max(3.0, len(to_say) / 12.0)
                    self._utter_done.wait(timeout=timeout)
                    
                # Mark queue item as completely done
                self.speech_queue.task_done()
            except Exception as e:
                print(f"TTS Worker Error: {e}")
                # Ensure queue item is marked done to avoid deadlock
                self.speech_queue.task_done()

        # Clean up engine on exit
        if self.engine:
            try:
                self.engine.stop()
            except Exception:
                pass
        self.engine = None

    def speak(self, text: str, block: bool = True):
        """
        Queue text to be spoken.

        Args:
            text: The text to be spoken
            block: If True, wait until this and all previously queued text finishes
        """
        if not text or not text.strip():
            return

        self.speech_queue.put(text)

        if block:
            # Wait until everything queued so far is finished (utterance end confirmed)
            self.speech_queue.join()

    def clear_queue(self):
        """Clear any pending speech from the queue (does not stop current utterance)."""
        try:
            while True:
                item = self.speech_queue.get_nowait()
                # mark cleared items as done
                self.speech_queue.task_done()
        except queue.Empty:
            pass

    def list_voices(self):
        """List all available voices."""
        if self.engine is None:
            print("Engine not initialized. Voices will be available after initialization.")
            return []
        
        try:
            voices = self.engine.getProperty('voices')
            print(f"\nAvailable voices on {self.platform}:")
            for i, voice in enumerate(voices):
                print(f"{i}: {voice.name} ({voice.id})")
            return voices
        except Exception as e:
            print(f"Error listing voices: {e}")
            return []

    def wait_until_done(self):
        """Block until all queued speech is complete."""
        self.speech_queue.join()

    def shutdown(self):
        """Shutdown the TTS system cleanly."""
        if not self.running:
            return
        self.running = False
        # Put a sentinel and wait for worker to exit
        self.speech_queue.put(None)
        self.tts_thread.join(timeout=2.0)

        # Best-effort engine cleanup (in case)
        if self.engine:
            try:
                self.engine.stop()
            except Exception:
                pass
        self.engine = None

    def __del__(self):
        try:
            self.shutdown()
        except Exception:
            pass


# Example usage
if __name__ == "__main__":
    import time
    
    print(f"Running on: {platform.system()}")
    
    # Create TTS object with custom parameters
    # Note: voice_index may differ between platforms
    tts = TextToSpeech(rate=170, volume=0.9, voice_index=None)
    
    # Show available voices
    print("\nListing available voices:")
    tts.list_voices()
    
    # Test speech
    print("\nSpeaking test message...")
    text = "Hi there, it's nice to meet you. What's your name?"
    tts.speak(text, block=True)
    
    print("Speech completed!")
    
    # Clean shutdown
    tts.shutdown()
