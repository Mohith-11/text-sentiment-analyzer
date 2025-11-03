from textblob import TextBlob
from newspaper import Article
import nltk

nltk.data.find('tokenizers/punkt')
url = 'https://indianexpress.com/article/cities/bangalore/dharmasthala-secret-burials-sit-defers-inspection-13th-site-10176442/'
article = Article(url)
article.download()
article.parse()
article.nlp()

text = article.summary
print(text)

blob = TextBlob(text)
sentiment = blob.sentiment.polarity
print(sentiment)