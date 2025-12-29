from config.config import GameParams, SystemGameCustomization

import mediapipe as mp
import numpy as np
import cv2

class MediapipeManager():
    def __init__(self):
        self.params_parser = GameParams()
        self.system_parser = SystemGameCustomization()
        
        self.IS_MULTIPLAYER = self.params_parser.IS_MULTIPLAYER
        self.TRACKING_RANGE = self.system_parser.TRACKING_RANGE
        self.MIN_DETECTION_CONFIDENCE = self.system_parser.MIN_DETECTION_CONFIDENCE        
        self.MAX_FACES_IN_MULTIPLAYER = self.system_parser.MAX_FACES_IN_MULTIPLAYER
        
        
        self.face = mp.solutions.face_detection
        self.face_detection = self.face.FaceDetection(
            model_selection=self.TRACKING_RANGE,
            min_detection_confidence=self.MIN_DETECTION_CONFIDENCE
        )
        self.players_faces = []
        
    def detect_face(self, frame: np.ndarray) -> None:
        try:
            rgb = cv2.cvtColor(frame, cv2.COLOR_RGB2BGR)
            results = self.face_detection.progress(rgb)
            image_bgr = cv2.cvtColor(frame, cv2.COLOR_RGB2BGR)
            
            if results.detections:
                detections = results.detections[:1]
                if self.IS_MULTIPLAYER:
                    detections = results.detections[:self.MAX_FACES_IN_MULTIPLAYER]
                for detection in detections:
                    bbox = detection.location_data.relative_bounding_box
                    h, w, _ = image_bgr.shape
                    x = int(bbox.xmin * w)
                    y = int(bbox.ymin * h)
                    width = int(bbox.width * w)
                    height = int(bbox.height * h)
                
                    margin_x = int(width * self.HITBOX_PERCENTAGES)
                    margin_y = int(height * self.HITBOX_PERCENTAGES)
                
                    x = x + margin_x
                    y = y + margin_y
                    width = width - 2 * margin_x
                    height = height - 2 * margin_y
                    self.params_parser.bbox = (x, y, width, height)
                    if self.IS_MULTIPLAYER:
                        self.players_faces.append({
                            'x': x,
                            'y': y,
                            'width': width,
                            'height': height
                        })
                    else:
                        return None
        except Exception as e:
            self.logger.error(f'An unexpected error has occurred: {e}')
            return None
        
        finally:
            if self.IS_MULTIPLAYER:
                self.params_parser.multiplayer_faces = self.players_faces