print("Hello I am an AI chatbot, enter your name: ")
name =input()
print("nice to meet you, ", name)
print("How are you feeling today (good/bad): ")
mood=input().lower()
if(mood=="good"):
    print("I am glad to hear that!")
elif(mood=="bad"):
    print("I am sorry to hear that")
else:
    print("I see, sometimes it is difficult to put your feelings into words")
print(f"It was nice chatting with you, {name}. Goodbye")