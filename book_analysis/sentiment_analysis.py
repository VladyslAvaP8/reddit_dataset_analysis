import pandas as pd
from vaderSentiment.vaderSentiment import SentimentIntensityAnalyzer
#mock data
dummy_data = {
    'comment_body': [
        "Fourth Wing is the absolute best book I've ever read!!! 😍",
        "Honestly, the plot was very predictable and quite boring.",
        "It was okay, not great but not terrible either.",
        "I HATED the main character, completely ruined the fantasy for me!"
    ]
}
df = pd.DataFrame(dummy_data)

analyzer = SentimentIntensityAnalyzer()

def get_sentiment_score(text):
    if pd.isna(text):
        return 0.0
    scores = analyzer.polarity_scores(str(text))
    return scores['compound']

def categorize_sentiment(score):
    if score >= 0.5:
        return 'Positive'
    elif score <= -0.5:
        return 'Negative'
    else:
        return 'Neutral'

pd.set_option('display.max_columns', None)
print("Аналізуємо тональність...")
df['sentiment_score'] = df['comment_body'].apply(get_sentiment_score)
df['sentiment_category'] = df['sentiment_score'].apply(categorize_sentiment)

print(df[['comment_body', 'sentiment_score', 'sentiment_category']])

print("\nЗагальна статистика:")
print(df['sentiment_category'].value_counts(normalize=True) * 100)