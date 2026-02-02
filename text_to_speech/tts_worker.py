# chatbot_worker.py
import threading, queue
import time

from text_to_speech.tts_manager import TTSManager

class TTSWorker:
    def __init__(self, tts_manager=TTSManager(), max_queue=10):
        self.tts_manager = tts_manager
        self.q = queue.Queue(maxsize=max_queue)
        self.speaking = False
        self._stop = threading.Event()
        self._thread = threading.Thread(target=self._worker, daemon=True)
        self._thread.start()

    def _worker(self):
        while not self._stop.is_set():
            try:
                text_to_speak = self.q.get(timeout=0.2)
            except queue.Empty:
                continue
            try:
                self.speaking = True
                self.tts_manager.speak(text_to_speak)
                # Short pause before ending speech
                time.sleep(1)
            except Exception as e:
                print("Chatbot speak error:", e)
            finally:
                self.q.task_done()
                self.speaking = False

    def enqueue(self, text_to_speak: str):
        try:
            self.q.put_nowait((text_to_speak))
        except queue.Full:
            # Drop oldest if queue full (gallery resiliency)
            try:
                _ = self.q.get_nowait()
                self.q.task_done()
                self.q.put_nowait((text_to_speak))
            except Exception:
                pass

    def stop(self):
        self._stop.set()
        self._thread.join(timeout=2)
