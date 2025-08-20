from textblob import TextBlob


def analyze_sentiment(text):
    """
    Analyzes the sentiment of a given text.

    Args:
        text: The string to analyze.

    Returns:
        'Positive', 'Negative', or 'Neutral'
    """
    analysis = TextBlob(text)
    if analysis.sentiment.polarity > 0:
        return 'Positive'
    elif analysis.sentiment.polarity < 0:
        return 'Negative'
    else:
        return 'Neutral'


if __name__ == '__main__':
    text_input = input("Enter text to analyze: ")
    sentiment = analyze_sentiment(text_input)
    print(f"Sentiment: {sentiment}")
