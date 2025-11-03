# Text Sentiment Analyzer

A simple Flask web application that analyzes the sentiment of text using TextBlob.

## Features

- Analyze text sentiment (Positive, Negative, Neutral)
- Color-coded results with emojis
- Upload .txt files for analysis
- Highlight positive/negative words
- Per-sentence analysis
- REST API endpoint

## Installation

1. Clone the repository:
```bash
git clone https://github.com/Mohith-11/text-sentiment-analyzer.git
cd text-sentiment-analyzer
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```

3. Download NLTK data (first time only):
```python
import nltk
nltk.download('punkt')
```

## Usage

1. Run the app:
```bash
python app.py
```

2. Open your browser and go to `http://localhost:5000`

3. Enter text or upload a .txt file to analyze sentiment

## API Usage

Send POST request to `/api/sentiment`:

```bash
curl -X POST http://localhost:5000/api/sentiment \
  -H "Content-Type: application/json" \
  -d '{"text":"I love this product!"}'
```

## Technologies

- Flask
- TextBlob
- NLTK
- Bootstrap 5


