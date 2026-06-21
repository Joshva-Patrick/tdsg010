from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import List

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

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
    return "neutral"

@app.get("/")
def root():
    return {"status": "ok"}

@app.post("/sentiment")
def sentiment_analysis(request: SentimentRequest):
    return {
        "results": [
            {
                "sentence": sentence,
                "sentiment": get_sentiment(sentence)
            }
            for sentence in request.sentences
        ]
    }