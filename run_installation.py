import time
import threading
from pathlib import Path
import cv2
import random

from person_detector import PersonDetector
from display_manager import DisplayManager
from text_to_speech.tts_worker import TTSWorker
from chatgpt.chat_gpt_client import ChatGPTClient
from person_describer.qwen_api import QwenClient


class RunInstallation:
    DIR = Path("the_camera_loves_you/person_crops")
    
    def __init__(self):
        self.image_describer = QwenClient()
        self.tts_worker = TTSWorker()
        self.chatgpt = ChatGPTClient()
        
        self.detector = PersonDetector(
            model_path="yolov8n.pt",
            output_dir=self.DIR
        )
        self.display = DisplayManager(window_name="The Camera Loves You")

        # For snapshot
        self._last_snapshot = None

        # Background AI threading
        self.ai_thread = None
        self.ai_result = None
        self.pending_person_data = None

    # Person description + chatbot (runs in background thread)
    def run_ai_cycle(self, person):
        """Runs Qwen + chatbot response generation in a background thread."""
        try:
            description = self.describe_image(person["image"])
            prox = person.get("proximity", "")
            position = person.get("position", "")
            person_position = f"{prox}{position}"

            response = self.get_chatbot_response(description, person_position)
            self.ai_result = response

        except Exception as e:
            print("AI cycle error:", e)
            self.ai_result = None


    def describe_image(self, image_path: str) -> str:
        return self.image_describer.describe(image_path)

    def get_chatbot_response(self, user_description, user_position):
        system_prompt = 'User Description: ' + user_description
        try:
            self.chatgpt.add_system_prompt(system_prompt)
            return self.chatgpt.send_message(user_position)
        except Exception as e:
            print(f"\n✗ Error: {e}")
            return None
    
    # Capture + Display helpers
    def capture_random_person(self):
        frame = self.display.read_frame()
        people = self.detector.detect_people(frame)
        
        if not people:
            return {}

        person_data = self.detector.select_random_person(frame, people)

        bbox = person_data.get("xyxy")
        if bbox:
            self._last_snapshot = self.detector.create_isolated_person_frame(frame, bbox)

        return person_data
    
    def show_live_feed(self):
        frame = self.display.read_frame()
        people = self.detector.detect_people(frame)
        self.display.draw_boxes(frame, people[:5], in_place=True)
        self.display.show(frame)
    
    def show_snapshot_with_subtitle(self, text: str):
        if self._last_snapshot is not None:
            frame_with_text = self.display.draw_subtitle(
                self._last_snapshot.copy(), text, in_place=True
            )
            self.display.show(frame_with_text)

    # main loop
    def run(self):
        INITIAL_DELAY = 3
        SPEAK_INTERVAL_MIN = 5
        SPEAK_INTERVAL_MAX = 10
        IDLE_SLEEP = 0.02
        RETRY_DELAY_IF_NO_PERSON = 3

        self.display.open_camera()
        next_speak_time = time.monotonic() + INITIAL_DELAY

        try:
            while True:
                now = time.monotonic()

                # Start a new speaking cycle
                if self.ai_thread is None and now >= next_speak_time and not self.tts_worker.speaking:
                    person = self.capture_random_person()

                    if not person:
                        next_speak_time = now + RETRY_DELAY_IF_NO_PERSON
                    else:
                        self.ai_result = None
                        self.pending_person_data = person

                        # Spawn AI thread
                        self.ai_thread = threading.Thread(
                            target=self.run_ai_cycle, args=(person,)
                        )
                        self.ai_thread.start()

                        # Prevent immediate re-triggering
                        next_speak_time = now + 99999

                # handle output
                if self.ai_thread is not None and not self.ai_thread.is_alive():
                    self.ai_thread = None

                    if self.ai_result:
                        print("Response:", self.ai_result)
                        self.tts_worker.enqueue(self.ai_result)
                        self.show_snapshot_with_subtitle(self.ai_result)

                    # schedule next cycle normally
                    next_speak_time = now + random.randint(
                        SPEAK_INTERVAL_MIN, SPEAK_INTERVAL_MAX
                    )

                # Show live webcam feed ALWAYS when not speaking
                if not self.tts_worker.speaking:
                    self.show_live_feed()

                time.sleep(IDLE_SLEEP)

                # Quit on Q or ESC
                key = cv2.waitKey(1) & 0xFF
                if key in (27, ord('q')):
                    break

        finally:
            self.display.close_camera()



if __name__ == "__main__":
    installation = RunInstallation()
    installation.run()
