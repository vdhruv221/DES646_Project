# Real-Time Emotion Engagement Detection

A modular Streamlit application for real-time emotion and engagement detection using webcam and microphone input.

## Features
- Real-time video and audio capture
- Speech emotion detection when user is speaking
- Facial emotion detection when user is silent
- Modular architecture for easy model replacement
- Live engagement state display

## Installation

```bash
pip install -r requirements.txt
```

## Usage

```bash
streamlit run app.py
```

## Project Structure

```
engagement_app
├── app.py                  # Main entry point for the Streamlit application
├── controller.py           # Logic to manage user input and emotion prediction
├── models                  # Directory containing emotion prediction models
│   ├── __init__.py         # Marks the models directory as a package
│   ├── speech_emotion_model.py  # Dummy implementation for speech emotion prediction
│   └── facial_emotion_model.py   # Dummy implementation for facial emotion prediction
├── utils                   # Directory containing utility functions
│   ├── __init__.py         # Marks the utils directory as a package
│   └── vad_module.py       # Dummy implementation for voice activity detection
├── requirements.txt        # Lists required libraries for the project
└── README.md               # Documentation for the project
```

## Future Enhancements

- Replace the dummy emotion prediction functions with actual trained models.
- Implement action mapping for alerts or hints based on the detected emotions.
- Enhance the user interface for better user experience.

## License

This project is licensed under the MIT License - see the LICENSE file for details.