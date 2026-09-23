import pandas as pd
from vaderSentiment.vaderSentiment import SentimentIntensityAnalyzer


fourth_w_df = pd.read_csv("FourthWing_dataset.csv")

fourth_w_df['datetime'] = pd.to_datetime(fourth_w_df['created_utc'], unit='s')
fourth_w_df['month'] = fourth_w_df['datetime'].dt.strftime('%Y-%m')

df = pd.DataFrame(fourth_w_df)

analyzer = SentimentIntensityAnalyzer()

def get_sentiment_score(text):
    if pd.isna(text):
        return 0.0
    scores = analyzer.polarity_scores(str(text))
    return scores['compound']

def categorize_sentiment(score):
    if score >= 0.4:
        return 'Positive'
    elif score <= -0.4:
        return 'Negative'
    else:
        return 'Neutral'

pd.set_option('display.max_columns', None)
print("Аналізуємо тональність...")
df['sentiment_score'] = df['body'].apply(get_sentiment_score)
df['sentiment_category'] = df['sentiment_score'].apply(categorize_sentiment)

print(df[['body', 'sentiment_score', 'sentiment_category']])

print("\nЗагальна статистика:")
print(df['sentiment_category'].value_counts(normalize=True) * 100)

df.to_csv('analyzed_data.csv', index=False)