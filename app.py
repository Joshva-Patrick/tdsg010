from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import List
from vaderSentiment.vaderSentiment import SentimentIntensityAnalyzer

app = FastAPI()

# Enable CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Initialize VADER sentiment analyzer
analyzer = SentimentIntensityAnalyzer()

class SentimentRequest(BaseModel):
    sentences: List[str]

def get_sentiment(sentence: str) -> str:
    score = analyzer.polarity_scores(sentence)["compound"]

    if score >= 0.05:
        return "happy"
    elif score <= -0.05:
        return "sad"
    else:
        return "neutral"

@app.get("/")
def root():
    return {"status": "ok"}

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