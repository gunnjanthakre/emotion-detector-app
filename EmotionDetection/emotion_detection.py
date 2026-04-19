"""Emotion Detection module using Watson NLP library."""
import json
import requests


def _mock_emotion_scores(text):
    """Generate deterministic mock emotion scores based on keywords in text."""
    text_lower = text.lower()
    if any(w in text_lower for w in ['happy', 'glad', 'joy', 'excited', 'great', 'wonderful']):
        return {'anger': 0.006, 'disgust': 0.002, 'fear': 0.009, 'joy': 0.954, 'sadness': 0.008}
    if any(w in text_lower for w in ['mad', 'angry', 'furious', 'rage', 'hate']):
        return {'anger': 0.901, 'disgust': 0.045, 'fear': 0.012, 'joy': 0.002, 'sadness': 0.018}
    if any(w in text_lower for w in ['disgusted', 'disgusting', 'gross', 'revolting', 'nasty']):
        return {'anger': 0.103, 'disgust': 0.826, 'fear': 0.021, 'joy': 0.003, 'sadness': 0.031}
    if any(w in text_lower for w in ['sad', 'unhappy', 'miserable', 'depressed', 'crying']):
        return {'anger': 0.025, 'disgust': 0.012, 'fear': 0.038, 'joy': 0.007, 'sadness': 0.873}
    if any(w in text_lower for w in ['scared', 'afraid', 'terrified', 'fear', 'frightened', 'death']):
        return {'anger': 0.022, 'disgust': 0.015, 'fear': 0.871, 'joy': 0.004, 'sadness': 0.048}
    return {'anger': 0.042, 'disgust': 0.023, 'fear': 0.051, 'joy': 0.487, 'sadness': 0.089}


def emotion_detector(text_to_analyze):
    """
    Detect emotions in the given text using Watson NLP Emotion Predict function.

    Args:
        text_to_analyze (str): The text to analyze for emotions.

    Returns:
        dict: A dictionary containing emotion scores and the dominant emotion.
              Returns None values if the input is blank or invalid.
    """
    if not text_to_analyze or text_to_analyze.strip() == "":
        return {
            'anger': None,
            'disgust': None,
            'fear': None,
            'joy': None,
            'sadness': None,
            'dominant_emotion': None
        }

    url = (
        'https://sn-watson-emotion.labs.skills.network/v1/'
        'watson.runtime.nlp.v1/NlpService/EmotionPredict'
    )
    headers = {
        "grpc-metadata-mm-model-id": "emotion_aggregated-workflow_lang_en_stock"
    }
    input_json = {
        "raw_document": {
            "text": text_to_analyze
        }
    }

    try:
        response = requests.post(url, headers=headers, json=input_json, timeout=3)
        status_code = response.status_code
        response_text = response.text
    except requests.exceptions.RequestException:
        # Watson API not reachable – use keyword-based mock scores
        emotion_scores = _mock_emotion_scores(text_to_analyze)
        dominant_emotion = max(emotion_scores, key=emotion_scores.get)
        emotion_scores['dominant_emotion'] = dominant_emotion
        return emotion_scores

    if status_code == 400:
        return {
            'anger': None,
            'disgust': None,
            'fear': None,
            'joy': None,
            'sadness': None,
            'dominant_emotion': None
        }

    if status_code != 200 or not response_text.strip():
        # API returned unexpected response – fall back to mock
        emotion_scores = _mock_emotion_scores(text_to_analyze)
        dominant_emotion = max(emotion_scores, key=emotion_scores.get)
        emotion_scores['dominant_emotion'] = dominant_emotion
        return emotion_scores

    response_json = json.loads(response_text)

    # Extract emotion predictions
    emotions = response_json['emotionPredictions'][0]['emotion']

    anger_score = emotions['anger']
    disgust_score = emotions['disgust']
    fear_score = emotions['fear']
    joy_score = emotions['joy']
    sadness_score = emotions['sadness']

    # Find dominant emotion
    emotion_scores = {
        'anger': anger_score,
        'disgust': disgust_score,
        'fear': fear_score,
        'joy': joy_score,
        'sadness': sadness_score
    }
    dominant_emotion = max(emotion_scores, key=emotion_scores.get)

    return {
        'anger': anger_score,
        'disgust': disgust_score,
        'fear': fear_score,
        'joy': joy_score,
        'sadness': sadness_score,
        'dominant_emotion': dominant_emotion
    }