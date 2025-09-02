from textblob import TextBlob

print("👋 Welcome to the Simple Emotion Analyzer!")
name = input("What's your name? ")
print(f"Hi {name}, type something and I'll tell you the emotion.")
print("Type 'restart' to start over or 'exit' to quit.\n")

while True:
    sentence = input("📝 Your sentence: ")

    if sentence.lower() == "exit":
        print(f"👋 Goodbye {name}, take care!")
        break
    elif sentence.lower() == "restart":
        print("\n🔄 Restarting...\n")
        name = input("What's your name? ")
        continue

    # Analyze sentence
    blob = TextBlob(sentence)
    polarity = blob.sentiment.polarity

    # Simple emotion mapping
    if polarity > 0.5:
        emotion = "😊 Very Happy"
    elif polarity > 0:
        emotion = "🙂 Happy"
    elif polarity == 0:
        emotion = "😐 Neutral"
    elif polarity > -0.5:
        emotion = "☹️ Sad"
    else:
        emotion = "😡 Angry"

    print(f"💡 Emotion detected: {emotion}\n")
