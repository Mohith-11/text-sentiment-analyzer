from textblob import TextBlob
with open('myText.txt','r') as file:
    text = file.read()

blob = TextBlob(text)
sentiment = blob.sentiment.polarity
print(sentiment)