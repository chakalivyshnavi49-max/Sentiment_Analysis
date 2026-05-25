import pandas as pd
import matplotlib.pyplot as plt
from textblob import TextBlob

# Sample reviews
data = {
    "Review": [
        "This product is amazing and works perfectly",
        "Very bad quality and waste of money",
        "Average product, okay to use",
        "Excellent performance and great value",
        "Terrible experience, not recommended"
    ]
}

df = pd.DataFrame(data)

# Sentiment function
def analyze_sentiment(text):
    polarity = TextBlob(text).sentiment.polarity

    if polarity > 0:
        sentiment = "Positive"
    elif polarity < 0:
        sentiment = "Negative"
    else:
        sentiment = "Neutral"

    return polarity, sentiment

# Apply analysis
df[["Polarity Score", "Sentiment"]] = df["Review"].apply(
    lambda x: pd.Series(analyze_sentiment(x))
)

# Save to Excel
df.to_excel("sentiment_results.xlsx", index=False)
print("Sentiment analysis saved to sentiment_results.xlsx")

# Count sentiments
sentiment_counts = df["Sentiment"].value_counts()

# Bar chart
plt.figure(figsize=(6,4))
sentiment_counts.plot(kind="bar")
plt.title("Sentiment Analysis Results")
plt.xlabel("Sentiment")
plt.ylabel("Count")
plt.tight_layout()
plt.savefig("sentiment_bar_chart.png")
plt.show()

# Pie chart
plt.figure(figsize=(5,5))
sentiment_counts.plot(kind="pie", autopct="%1.1f%%")
plt.title("Sentiment Distribution")
plt.ylabel("")
plt.savefig("sentiment_pie_chart.png")
plt.show(block=False)