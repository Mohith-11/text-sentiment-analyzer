
from flask import Flask, render_template, request, jsonify
from textblob import TextBlob
from werkzeug.utils import secure_filename
import os

app = Flask(__name__)
app.config['UPLOAD_FOLDER'] = 'uploads'
os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)

emoji_map = {"Positive": "😊", "Neutral": "😐", "Negative": "😡"}

def analyze_sentiment(text):
    blob = TextBlob(text)
    sentiment = blob.sentiment.polarity
    confidence = round(abs(sentiment) * 100, 2)
    if sentiment > 0.6:
        tone = "Highly Positive"
    elif sentiment > 0.1:
        tone = "Slightly Positive"
    elif sentiment < -0.6:
        tone = "Highly Negative"
    elif sentiment < -0.1:
        tone = "Slightly Negative"
    else:
        tone = "Neutral"
    if sentiment > 0.1:
        sentiment_label = 'Positive'
        sentiment_class = 'positive'
    elif sentiment < -0.1:
        sentiment_label = 'Negative'
        sentiment_class = 'negative'
    else:
        sentiment_label = 'Neutral'
        sentiment_class = 'neutral'
    emoji = emoji_map[sentiment_label]
    highlighted_text = ''
    for word in blob.words:
        word_blob = TextBlob(word)
        word_sent = word_blob.sentiment.polarity
        if word_sent > 0.1:
            highlighted_text += f'<span style="color:green;font-weight:bold">{word}</span> '
        elif word_sent < -0.1:
            highlighted_text += f'<span style="color:red;font-weight:bold">{word}</span> '
        else:
            highlighted_text += word + ' '
    return dict(sentiment=sentiment, sentiment_label=sentiment_label, sentiment_class=sentiment_class, emoji=emoji, confidence=confidence, tone=tone, highlighted_text=highlighted_text)

@app.route('/', methods=['GET', 'POST'])
def index():
    result = {}
    text = ''
    per_sentence = []
    if request.method == 'POST':
        # Handle file upload
        if 'file' in request.files and request.files['file'].filename:
            file = request.files['file']
            filename = secure_filename(file.filename)
            if filename.endswith('.txt'):
                filepath = os.path.join(app.config['UPLOAD_FOLDER'], filename)
                file.save(filepath)
                with open(filepath, encoding='utf-8') as f:
                    text = f.read()
        else:
            text = request.form.get('usertext', '')
        if text:
            result = analyze_sentiment(text)
            # Per-sentence analysis
            from nltk.tokenize import sent_tokenize
            for sent in sent_tokenize(text):
                per_sentence.append({"sentence": sent, **analyze_sentiment(sent)})
    return render_template('index.html', text=text, per_sentence=per_sentence, **result)

# REST API endpoint
@app.route('/api/sentiment', methods=['POST'])
def api_sentiment():
    data = request.get_json()
    text = data.get('text', '')
    result = analyze_sentiment(text)
    return jsonify(result)

if __name__ == '__main__':
    app.run(debug=True)
