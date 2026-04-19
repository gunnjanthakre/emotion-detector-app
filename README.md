# oaqjp-final-project-emb-ai

## Emotion Detector - AI-Based Web Application

This project is a final project submission for the IBM AI Application Development course. It implements an Emotion Detector web application using the Watson NLP library and Flask.

## Project Description

The Emotion Detector application analyzes text input and identifies the dominant emotion among:
- Anger
- Disgust
- Fear
- Joy
- Sadness

## Project Structure

```
final_project/
├── EmotionDetection/
│   ├── __init__.py
│   └── emotion_detection.py
├── templates/
│   └── index.html
├── test_emotion_detection.py
├── server.py
└── README.md
```

## Tasks Completed

1. **Task 1**: Cloned the project repository
2. **Task 2**: Created an emotion detection application using Watson NLP library
3. **Task 3**: Formatted the output of the application
4. **Task 4**: Packaged the application as `EmotionDetection`
5. **Task 5**: Ran unit tests on the application
6. **Task 6**: Deployed the application using Flask
7. **Task 7**: Incorporated error handling for blank/invalid input
8. **Task 8**: Ran static code analysis with pylint (10/10)

## How to Run

```bash
pip install flask requests pylint
python server.py
```

Visit `http://localhost:5000` in your browser.

## Running Unit Tests

```bash
python -m pytest test_emotion_detection.py -v
```

## Static Code Analysis

```bash
pylint server.py
```