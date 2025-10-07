import streamlit as st
import cv2
import numpy as np
from streamlit_webrtc import webrtc_streamer, WebRtcMode, RTCConfiguration
import av
import queue

from controller import EngagementController

# Set up the Streamlit app
st.title("Real-Time Emotion Engagement Detection")
st.markdown("**Instructions:** Allow camera and microphone access to start.")

# Initialize controller
if 'controller' not in st.session_state:
    st.session_state.controller = EngagementController()

# Thread-safe queues for audio and video processing
audio_queue = queue.Queue(maxsize=10)

# RTC Configuration for WebRTC
RTC_CONFIGURATION = RTCConfiguration(
    {"iceServers": [{"urls": ["stun:stun.l.google.com:19302"]}]}
)

def video_frame_callback(frame):
    """Process video frames and update engagement state"""
    img = frame.to_ndarray(format="bgr24")
    
    # Process facial emotion (only when not speaking)
    if not st.session_state.controller.is_currently_speaking():
        st.session_state.controller.process_video_frame(img)
    
    # Get current engagement state from controller
    state_text = st.session_state.controller.get_current_state()
    
    # Draw state on video frame
    cv2.putText(img, state_text, (10, 30), 
                cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 255, 0), 2)
    
    return av.VideoFrame.from_ndarray(img, format="bgr24")

def audio_frame_callback(frame):
    """Process audio frames and detect speech"""
    sound = frame.to_ndarray()
    
    # Add audio to queue for processing
    try:
        audio_queue.put_nowait(sound)
    except queue.Full:
        pass
    
    # Process audio for speech detection and emotion
    st.session_state.controller.process_audio_frame(sound)
    
    return frame

# Start WebRTC streamer
ctx = webrtc_streamer(
    key="emotion-detection",
    mode=WebRtcMode.SENDRECV,
    rtc_configuration=RTC_CONFIGURATION,
    video_frame_callback=video_frame_callback,
    audio_frame_callback=audio_frame_callback,
    media_stream_constraints={"video": True, "audio": True},
    async_processing=True,
)

# Display engagement state
st.markdown("---")
st.subheader("Current Engagement State")

# Create placeholder for engagement state
engagement_state_placeholder = st.empty()

# Display current state
if ctx.state.playing:
    state_text = st.session_state.controller.get_current_state()
    engagement_state_placeholder.markdown(
        f"### 🎯 **{state_text}**",
        unsafe_allow_html=True
    )
else:
    engagement_state_placeholder.info("📹 Waiting for webcam and microphone...")

# Display instructions
st.markdown("---")
st.markdown("""
**Engagement States:**
- 🗣️ **Speaking**: When you're talking (e.g., "Speaking (Happy)")
- 🤫 **Silent**: When you're quiet (e.g., "Silent (Focused)")

**Note:** This demo uses placeholder models. Replace functions in `models/` with your trained models.
""")

# Add a manual refresh button if you need periodic updates
if st.button("🔄 Refresh State"):
    st.rerun()