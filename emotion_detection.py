import requests

def emotion_detector(text_to_analyze):
    if not text_to_analyze.strip():
        return {"error": "Invalid input"}

    url = "https://sn-watson-emotion.labs.skills.network/v1/watson.runtime.nlp.v1/NlpService/EmotionPredict"
    headers = {"grpc-metadata-mm-model-id": "emotion_aggregated-workflow_lang_en_stock"}
    json_data = {"raw_document": {"text": text_to_analyze}}

    response = requests.post(url, json=json_data, headers=headers)

    if response.status_code != 200:
        return {"error": "Error in API call"}

    data = response.json()
    emotions = data["emotionPredictions"][0]["emotion"]

    emotion_scores = {
        "anger": emotions["anger"],
        "disgust": emotions["disgust"],
        "fear": emotions["fear"],
        "joy": emotions["joy"],
        "sadness": emotions["sadness"]
    }

    dominant_emotion = max(emotion_scores, key=emotion_scores.get)
    emotion_scores["dominant_emotion"] = dominant_emotion

    return emotion_scores