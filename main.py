import pickle
import requests
from bs4 import BeautifulSoup
from typing import Optional
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from fastapi.middleware.cors import CORSMiddleware

# Pydantic model now accepts either text OR a url
class NewsInput(BaseModel):
    text: Optional[str] = None
    url: Optional[str] = None

# Initialize the FastAPI app
app = FastAPI()

# Add CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Load the saved vectorizer and model on startup
with open('vectorizer.pkl', 'rb') as f:
    vectorizer = pickle.load(f)

with open('model.pkl', 'rb') as f:
    model = pickle.load(f)

def scrape_text_from_url(url: str) -> str:
    """Scrapes paragraph text from a given URL."""
    try:
        response = requests.get(url, timeout=10)
        response.raise_for_status()  # Raise an exception for bad status codes
        soup = BeautifulSoup(response.content, 'lxml')
        
        # Find all paragraph tags and join their text
        paragraphs = soup.find_all('p')
        article_text = ' '.join([p.get_text() for p in paragraphs])
        return article_text
    except requests.RequestException as e:
        raise HTTPException(status_code=400, detail=f"Error fetching URL: {e}")

@app.get("/")
def read_root():
    return {"message": "Fake News Detector API is running!"}

@app.post("/predict/")
def predict(data: NewsInput):
    # Determine if we need to scrape a URL or use provided text
    if data.url:
        article_text = scrape_text_from_url(data.url)
        if not article_text:
            raise HTTPException(status_code=400, detail="Could not extract text from the URL.")
    elif data.text:
        article_text = data.text
    else:
        raise HTTPException(status_code=400, detail="Please provide either 'text' or a 'url'.")

    # Prepare the input text for the model
    text_to_predict = [article_text]
    text_vectorized = vectorizer.transform(text_to_predict)

    # Make the prediction
    prediction = model.predict(text_vectorized)[0]
    prediction_prob = model.predict_proba(text_vectorized)[0]

    # Return the result
    return {
        "prediction": int(prediction),
        "confidence_fake": f"{prediction_prob[1]*100:.2f}%",
        "label": "Fake News" if prediction == 1 else "Real News"
    }