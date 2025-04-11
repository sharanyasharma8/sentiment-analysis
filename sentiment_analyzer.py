from textblob import TextBlob

def get_sentiment(text):
    
    blob = TextBlob(text)
    polarity = blob.sentiment.polarity

    if polarity > 0:
        label = "Positive"
    elif polarity < 0:
        label = "Negative"
    else:
        label = "Neutral"

    return polarity, label

def main():
    print("Welcome to the Sentiment Analyzer!")
    print("Type a sentence to analyze or type 'exit' to quit.\n")

    while True:
        user_input = input("Enter your sentence: ")

        if user_input.lower() == 'exit':
            print("Goodbye!")
            break

        polarity, label = get_sentiment(user_input)
        print(f"Sentiment: {label} (polarity = {polarity:.2f})\n")

if __name__ == "__main__":
    main()
