import mediapipe as mp
import numpy as np
import cv2

class MediapipeManager():
    """
        Manages real-time face detection using MediaPipe
    """
    def __init__(self, config, logger):
        """Initialized mediapipe surfaces and object classes
        
        Args:
            config (Any): a class that stores objects of other classes for accessing them
            logger (Any): game logger
        """
        self.config = config        
        self.logger = logger
        
        self.face = mp.solutions.face_detection
        self.face_detection = self.face.FaceDetection(
            model_selection=self.config.system.TRACKING_RANGE,
            min_detection_confidence=self.config.system.MIN_DETECTION_CONFIDENCE
        )
        self.players_faces = []
        
    def detect_face(self, frame: np.ndarray) -> None:
        """Getting the face hitbox using mediapipe

        Args:
            frame (np.ndarray): an array of numbers obtained using OpenCV

        Returns:
            None: writes the coordinates of the face hitbox to a variable
        """
        try:
            rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
            results = self.face_detection.process(rgb)
            image_bgr = cv2.cvtColor(frame, cv2.COLOR_RGB2BGR)
            
            if results.detections:
                detections = results.detections[:1]
                if self.config.game_params.IS_MULTIPLAYER:
                    detections = results.detections[:self.config.system.MAX_FACES_IN_MULTIPLAYER]
                for detection in detections:
                    bbox = detection.location_data.relative_bounding_box
                    h, w, _ = image_bgr.shape
                    x = int(bbox.xmin * w)
                    y = int(bbox.ymin * h)
                    width = int(bbox.width * w)
                    height = int(bbox.height * h)
                
                    margin_x = int(width * self.config.customization.HITBOX_PERCENTAGES)
                    margin_y = int(height * self.config.customization.HITBOX_PERCENTAGES)
                
                    x = x + margin_x
                    y = y + margin_y
                    width = width - 2 * margin_x
                    height = height - 2 * margin_y
                    self.config.game_params.bbox = (x, y, width, height)
                    if self.config.game_params.IS_MULTIPLAYER:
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
            if self.config.game_params.IS_MULTIPLAYER:
                self.config.game_params.multiplayer_faces = self.players_faces
                self.players_faces = []