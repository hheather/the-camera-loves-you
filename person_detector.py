from pathlib import Path
from typing import Dict, Any, List
import cv2
import numpy as np
from ultralytics import YOLO
import random


class PersonDetector:
    def __init__(self, model_path: str = "yolov8n.pt", output_dir: Path = None):
        self.model = YOLO(model_path)
        self.output_dir = output_dir
        if self.output_dir:
            self.output_dir.mkdir(parents=True, exist_ok=True)
    
    def detect_people(self, frame: np.ndarray) -> List[Dict[str, Any]]:
        h, w = frame.shape[:2]
        results = self.model.predict(
            frame, 
            conf=0.5, 
            iou=0.45, 
            verbose=False
        )[0]
        
        if results.boxes is None or len(results.boxes) == 0:
            return []
        
        people = []
        for box in results.boxes:
            # Only process person class (0)
            if int(box.cls[0]) != 0:
                continue
            
            # Get padded and clamped coordinates
            x1, y1, x2, y2 = map(int, box.xyxy[0])
            x1 = max(0, x1 - 20)
            y1 = max(0, y1 - 20)
            x2 = min(w, x2 + 20)
            y2 = min(h, y2 + 20)
            
            # Validate box
            if x2 <= x1 or y2 <= y1:
                continue
            
            area = (x2 - x1) * (y2 - y1)
            if area < 2000:
                continue
            
            conf = float(box.conf[0]) if box.conf is not None else 0.0
            people.append({
                "xyxy": (x1, y1, x2, y2), 
                "conf": conf, 
                "area": area
            })
        
        # Sort by area (largest first)
        people.sort(key=lambda d: d["area"], reverse=True)
        return people
    
    def select_random_person(self, frame: np.ndarray, people: List[Dict[str, Any]] = None) -> Dict[str, Any]:
        if people is None:
            people = self.detect_people(frame)
        
        if not people:
            return {}
        
        # Randomly select one person
        selected = random.choice(people)
        x1, y1, x2, y2 = selected["xyxy"]
        
        # Save cropped person image
        crop = frame[y1:y2, x1:x2]
        img_path = None
        if self.output_dir:
            img_path = self.output_dir / "selected_person.jpg"
            cv2.imwrite(str(img_path), crop)
        
        # Calculate spatial attributes
        h, w = frame.shape[:2]
        bbox_area = (x2 - x1) * (y2 - y1)
        frame_area = h * w
        proximity_ratio = bbox_area / frame_area
        
        proximity_text = self._get_proximity_text(proximity_ratio)
        center_x = (x1 + x2) / 2
        position_text = self._get_position_text(center_x, w)
        
        return {
            "image": str(img_path) if img_path else "",
            "description": "",
            "proximity": proximity_text,
            "position": position_text,
            "xyxy": (x1, y1, x2, y2),
        }
    
    def create_isolated_person_frame(self, frame: np.ndarray, bbox: tuple) -> np.ndarray:
        x1, y1, x2, y2 = bbox
        result = np.zeros_like(frame)
        result[y1:y2, x1:x2] = frame[y1:y2, x1:x2]
        return result
    
    def _get_proximity_text(self, ratio: float) -> str:
        """Convert proximity ratio to descriptive text."""
        if ratio < 0.05:
            return "I'm very far away from you"
        elif ratio < 0.12:
            return "I'm far away from you"
        elif ratio < 0.25:
            return "I'm nearby to you"
        elif ratio < 0.45:
            return "I'm close to you"
        else:
            return "I'm very close to you"
    
    def _get_position_text(self, center_x: float, frame_width: int) -> str:
        """Convert horizontal position to descriptive text."""
        rel_x = center_x / frame_width
        
        if rel_x < 0.33:
            return " on your right."
        elif rel_x > 0.66:
            return " on your left."
        else:
            return ""
