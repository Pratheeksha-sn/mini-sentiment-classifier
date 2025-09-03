from textblob import TextBlob

# Ask user for input
text = input("Enter a sentence to analyze sentiment: ")

# Use TextBlob to analyze
blob = TextBlob(text)
sentiment = blob.sentiment.polarity

# Check sentiment value
if sentiment > 0:
    print("🙂 Positive Sentiment")
elif sentiment < 0:
    print("☹️ Negative Sentiment")
else:
    print("😐 Neutral Sentiment")