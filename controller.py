import time
from models.speech_emotion_model import predict_speech_emotion
from models.facial_emotion_model import predict_facial_emotion
from utils.vad_module import is_speaking

class EngagementController:
    """Controls the engagement detection logic based on audio and video input"""
    
    def __init__(self):
        self.current_state = "Initializing..."
        self.is_speaking = False
        self.last_speech_emotion = "neutral"
        self.last_facial_emotion = "neutral"
        self.audio_buffer = []
        self.last_update_time = time.time()
        self.speech_cooldown = 0  # Frames to wait before switching back to facial
        
    def process_audio_frame(self, audio_chunk):
        """Process audio frame for speech detection and emotion"""
        # Detect if user is speaking
        speaking = is_speaking(audio_chunk)
        
        if speaking:
            self.is_speaking = True
            self.speech_cooldown = 10  # Wait 10 frames before switching back
            
            # Predict speech emotion
            self.last_speech_emotion = predict_speech_emotion(audio_chunk)
            self.update_state()
        else:
            # Cooldown period before switching to facial detection
            if self.speech_cooldown > 0:
                self.speech_cooldown -= 1
            else:
                self.is_speaking = False
    
    def process_video_frame(self, frame):
        """Process video frame for facial emotion (when not speaking)"""
        if not self.is_speaking:
            # Predict facial emotion
            self.last_facial_emotion = predict_facial_emotion(frame)
            self.update_state()
    
    def update_state(self):
        """Update the engagement state text"""
        if self.is_speaking:
            emotion = self.last_speech_emotion.capitalize()
            self.current_state = f"🗣️ Speaking ({emotion})"
        else:
            emotion = self.last_facial_emotion.capitalize()
            self.current_state = f"🤫 Silent ({emotion})"
    
    def get_current_state(self):
        """Get the current engagement state as a string"""
        return self.current_state
    
    def is_currently_speaking(self):
        """Check if user is currently speaking"""
        return self.is_speaking
    
    def tick(self):
        """Called periodically to handle time-based updates"""
        current_time = time.time()
        # Update state every 100ms
        if current_time - self.last_update_time > 0.1:
            self.last_update_time = current_time