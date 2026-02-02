from typing import List, Dict, Any, Optional
import cv2
import numpy as np
import textwrap


class DisplayManager:
    """
    Manages webcam capture and display with OpenCV.
    Handles window management and visual overlays.
    """
    
    # high-contrast BGR color palette for bounding boxes
    PALETTE = [
        (255, 100, 100),   # reddish
        (100, 200, 255),   # cyan
        (100, 255, 100),   # green
        (255, 180, 50),    # orange
        (200, 100, 255),   # purple
        (255, 255, 100),   # yellow
        (150, 150, 255),   # lavender
        (255, 120, 200),   # pink
    ]

    def __init__(self, window_name: str = "Display"):
        self.window_name = window_name
        self.cap: Optional[cv2.VideoCapture] = None
    
    def open_camera(self, camera_index: int = 0):
        cv2.namedWindow(self.window_name, cv2.WINDOW_NORMAL)
        cv2.setWindowProperty(self.window_name, cv2.WND_PROP_FULLSCREEN, cv2.WINDOW_FULLSCREEN)
    
        self.cap = cv2.VideoCapture(camera_index)
        if not self.cap.isOpened():
            raise RuntimeError(f"Could not open webcam index {camera_index}")

    def close_camera(self):
        """Release camera and destroy windows."""
        if self.cap:
            self.cap.release()
        cv2.destroyAllWindows()
    
    def read_frame(self) -> np.ndarray:
        if not self.cap:
            raise RuntimeError("Camera not initialized. Call open_camera() first.")
        
        ok, frame = self.cap.read()
        if not ok:
            raise RuntimeError("Camera read failed.")
        
        return frame
    
    def draw_boxes(self, frame: np.ndarray, people: List[Dict[str, Any]], in_place: bool = True) -> np.ndarray:
        if not in_place:
            frame = frame.copy()
        
        for rank, person in enumerate(people, start=1):
            x1, y1, x2, y2 = person["xyxy"]
            conf = person["conf"]
            color = self.PALETTE[(rank - 1) % len(self.PALETTE)]
            
            # Draw bounding box
            cv2.rectangle(frame, (x1, y1), (x2, y2), color, thickness=3)
            
            # Draw label with background
            label = f"Person {rank} ({conf:.2f})"
            (text_w, text_h), _ = cv2.getTextSize(label, cv2.FONT_HERSHEY_SIMPLEX, 0.6, 2)
            
            cv2.rectangle(
                frame,
                (x1, max(y1 - text_h - 8, 0)),
                (x1 + text_w + 4, y1),
                color,
                cv2.FILLED
            )
            cv2.putText(
                frame,
                label,
                (x1 + 2, y1 - 5),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.6,
                (0, 0, 0),
                2,
                cv2.LINE_AA
            )
        
        return frame

    def draw_subtitle(self, frame: np.ndarray, text: str, in_place: bool = True) -> np.ndarray:
        if not text or not text.strip():
            return frame
        
        if not in_place:
            frame = frame.copy()
        
        h, w = frame.shape[:2]
        font = cv2.FONT_HERSHEY_COMPLEX
        font_scale = 0.5
        thickness = 1
        
        # Wrap text to fit width
        wrapped_lines = textwrap.wrap(text, width=40)
        line_height = cv2.getTextSize("A", font, font_scale, thickness)[0][1] + 10
        
        # Calculate starting position
        y = h - 40 - (line_height * len(wrapped_lines))
        
        # Draw each line centered
        for line in wrapped_lines:
            (text_w, _), _ = cv2.getTextSize(line, font, font_scale, thickness)
            x = (w - text_w) // 2
            
            # Black outline
            cv2.putText(frame, line, (x, y), font, font_scale, (0, 0, 0), thickness + 2, cv2.LINE_AA)
            # White text
            cv2.putText(frame, line, (x, y), font, font_scale, (255, 255, 255), thickness, cv2.LINE_AA)
            y += line_height
        
        return frame

    def show(self, frame: np.ndarray):
        cv2.imshow(self.window_name, frame)
