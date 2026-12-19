# Real-Time Hand Detection Using Python, OpenCV, and MediaPipe

## Overview

This project implements a real-time hand detection and landmark tracking system using Python, OpenCV, and MediaPipe. It captures video from a webcam, detects hands in each frame, and visualizes the detected hand landmarks and their connections.

The project demonstrates the application of computer vision and machine learning techniques for real-time hand tracking.

## Features

- Real-time hand detection using a webcam.
- Detection of up to two hands simultaneously.
- Tracking of 21 landmarks for each detected hand.
- Visualization of hand landmarks and skeletal connections.
- Live video processing and display using OpenCV.
- Real-time hand tracking using MediaPipe.

## Technologies Used

- Python 3.12
- OpenCV
- MediaPipe

## Project Structure

```text
Hand-Detection-Project/
│
├── Hand_Detection.py
├── requirements.txt
├── README.md
└── .gitignore
```

## Installation

### 1. Clone the Repository

```bash
git clone https://github.com/YOUR_USERNAME/Hand-Detection-Project.git
```

### 2. Navigate to the Project Directory

```bash
cd Hand-Detection-Project
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Run the Application

```bash
python Hand_Detection.py
```

Ensure that your webcam is connected and accessible before running the application.

## Dependencies

The project requires the following Python libraries:

- OpenCV for webcam access, image processing, and visualization.
- MediaPipe for hand detection and landmark tracking.

The required dependencies are listed in the `requirements.txt` file.

## Working Principle

1. The application captures live video frames from the webcam using OpenCV.
2. Each frame is converted from BGR to RGB format for MediaPipe processing.
3. MediaPipe processes the frame and detects the presence of hands.
4. The detected hand landmarks are extracted and visualized.
5. OpenCV displays the processed video stream with the hand landmark connections.
6. The application continues processing frames until the user presses the `Q` key.

## Controls

| Key | Function |
|---|---|
| Q | Exit the application |

## Future Enhancements

- Finger counting and gesture recognition.
- Left and right hand identification.
- Real-time FPS monitoring.
- Gesture-based system control.
- Integration with sign language recognition systems.

