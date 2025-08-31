print('Hello! I am Jarvis. I can help you. What is your name? :')
name = input()
print("Nice to meet you,  {name}")
print("How are you feeling today? Good/Bad : ")
mood = input().lower()

if mood == "good":
    print("I'm glad to hear that!")
elif mood == "bad":
    print("I'm sorry to hear that. Hope you get well soon.")
else:
    print("Oh! I see. Sometimes you just cant describe the feeling.")

print("It was nice chatting with you {name} Goodbye")
