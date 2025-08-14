Real-Time News Authenticity Detector
This project is a full-stack application designed to detect misinformation in news articles. It uses a machine learning model served via a RESTful API to classify an article as "Real" or "Fake" based on its content, which can be provided as raw text or a live URL.

✨ Key Features
NLP-Powered Classification: Utilizes a Scikit-learn model with TF-IDF vectorization to analyze the authenticity of news text.

Dual Input Mode: Accepts both raw text and live web URLs for maximum flexibility.

Real-Time Web Scraping: Automatically fetches and parses article content from URLs using BeautifulSoup and Requests.

RESTful API: A robust backend built with Python and FastAPI to serve the ML model and handle requests efficiently.

Simple Web Interface: A basic HTML/JavaScript frontend to interact with the API.

🛠️ Technology Stack
Backend: Python, FastAPI, Scikit-learn, Uvicorn

Web Scraping: BeautifulSoup, Requests

Frontend: HTML, CSS, JavaScript

Development: Jupyter Notebook, Git

🚀 How to Run
Clone the repository:

Bash

git clone https://github.com/YOUR_USERNAME/YOUR_REPOSITORY.git
cd YOUR_REPOSITORY
Set up and activate a virtual environment:

Bash

python -m venv venv
source venv/bin/activate  # On Windows, use `venv\Scripts\activate`
Install backend dependencies:

Bash

pip install -r backend/requirements.txt
Run the backend server:

Bash

uvicorn backend.main:app --reload
Use the application:
Open the frontend/index.html file in your web browser to interact with the detector.