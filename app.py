from fastapi import FastAPI
from pydantic import BaseModel
from typing import List

app = FastAPI()

class SentimentRequest(BaseModel):
    sentences: List[str]

happy_words = {
    "love", "great", "good", "happy", "excellent",
    "awesome", "amazing", "fantastic", "wonderful",
    "best", "like", "enjoy"
}

sad_words = {
    "sad", "terrible", "bad", "awful", "hate",
    "horrible", "worst", "angry", "upset",
    "disappointed", "poor"
}

def get_sentiment(sentence: str) -> str:
    text = sentence.lower()

    happy_score = sum(1 for word in happy_words if word in text)
    sad_score = sum(1 for word in sad_words if word in text)

    if happy_score > sad_score:
        return "happy"
    elif sad_score > happy_score:
        return "sad"
    else:
        return "neutral"

@app.post("/sentiment")
def sentiment_analysis(request: SentimentRequest):
    results = [
        {
            "sentence": sentence,
            "sentiment": get_sentiment(sentence)
        }
        for sentence in request.sentences
    ]

    return {"results": results}