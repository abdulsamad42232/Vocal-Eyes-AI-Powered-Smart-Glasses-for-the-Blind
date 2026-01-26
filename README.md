## ESP32-CAM Vision Pipeline

This module enables real-time image capture using an ESP32-CAM and sends frames
to a FastAPI server for storage and future AI-based processing.

### Features
- ESP32-CAM image capture (JPEG)
- Wi-Fi based HTTP transmission
- FastAPI backend
- Image storage for AI inference
- Modular pipeline for future object detection & OCR

### Use Case in Vocal-Eyes
This pipeline serves as the visual input system for the Vocal-Eyes smart glasses,
allowing captured images to be processed for:
- Object detection
- Scene understanding
- Assistive voice feedback for visually impaired users
