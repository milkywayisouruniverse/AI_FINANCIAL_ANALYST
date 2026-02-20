def analyze_news_sentiment(news_text):
    positive_words = ["growth", "profit", "expansion", "strong"]
    negative_words = ["loss", "decline", "debt", "weak"]

    score = 0

    for word in positive_words:
        if word in news_text.lower():
            score += 1

    for word in negative_words:
        if word in news_text.lower():
            score -= 1

    if score > 0:
        return "Positive"
    elif score < 0:
        return "Negative"
    else:
        return "Neutral"