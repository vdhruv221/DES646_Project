# This file contains a dummy implementation of the is_speaking function, which randomly determines if the user is speaking based on the audio input.

import random
import numpy as np

def is_speaking(audio_chunk, threshold=0.02):
    """
    Detects if the user is speaking based on audio energy.
    
    Args:
        audio_chunk: Audio data as numpy array
        threshold: Energy threshold to determine speech (default: 0.02)
    
    Returns:
        bool: True if speaking, False otherwise
    
    TODO: Replace with more sophisticated VAD if needed.
    Options:
        - webrtcvad library
        - py-webrtcvad
        - silero-vad
        - Your custom VAD model
    """
    # Dummy implementation - simple energy-based VAD
    if not isinstance(audio_chunk, np.ndarray) or audio_chunk.size == 0:
        return False
    
    # Calculate RMS (Root Mean Square) energy
    rms_energy = np.sqrt(np.mean(audio_chunk**2))
    
    # Return True if energy exceeds threshold
    return rms_energy > threshold

# Example of how to integrate a better VAD:
"""
import webrtcvad

# Initialize VAD
vad = webrtcvad.Vad(3)  # Aggressiveness level 0-3

def is_speaking(audio_chunk, sample_rate=16000):
    # webrtcvad requires specific frame lengths (10, 20, or 30 ms)
    # and sample rates (8000, 16000, 32000, or 48000 Hz)
    
    # Convert audio to 16-bit PCM
    audio_int16 = (audio_chunk * 32767).astype(np.int16)
    audio_bytes = audio_int16.tobytes()
    
    # Check for speech
    try:
        is_speech = vad.is_speech(audio_bytes, sample_rate)
        return is_speech
    except:
        return False
"""