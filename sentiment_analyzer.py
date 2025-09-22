# This is a comment - it explains what the code does
# Import the libraries we need for our AI project
from textblob import TextBlob
import sys

def analyze_sentiment(text):
    """
    This function takes text and returns whether it's positive, negative, or neutral.
    It's the brain of our AI project!
    """
    # Create a TextBlob object - this is what does the AI magic
    blob = TextBlob(text)
    
    # Get the polarity (emotion) score
    # Positive numbers = positive emotion
    # Negative numbers = negative emotion  
    # Numbers close to 0 = neutral emotion
    polarity = blob.sentiment.polarity
    
    # Decide if the text is positive, negative, or neutral
    if polarity > 0.1:
        return "Positive 😊", polarity
    elif polarity < -0.1:
        return "Negative 😔", polarity
    else:
        return "Neutral 😐", polarity

def main():
    """
    This is the main function that runs our program
    """
    print("🤖 Welcome to your AI Sentiment Analyzer! 🤖")
    print("I can tell if text is positive, negative, or neutral!")
    print("Type 'quit' to exit.\n")
    
    # Keep asking for input until user types 'quit'
    while True:
        # Get text from the user
        user_text = input("Enter some text to analyze: ")
        
        # Check if user wants to quit
        if user_text.lower() == 'quit':
            print("Thanks for using the AI Sentiment Analyzer! Goodbye! 👋")
            break
        
        # Check if user entered empty text
        if not user_text.strip():
            print("Please enter some text to analyze!\n")
            continue
        
        # Use our AI function to analyze the text
        sentiment, score = analyze_sentiment(user_text)
        
        # Show the results
        print(f"\nText: '{user_text}'")
        print(f"Sentiment: {sentiment}")
        print(f"Confidence Score: {score:.2f}")
        print("(Scores closer to -1 or +1 are more confident)\n")
        print("-" * 50)

# This line runs our program when we execute the file
if __name__ == "__main__":
    main()