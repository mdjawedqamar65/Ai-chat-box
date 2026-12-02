import datetime
import time

name=input("Swagat hai, Enter your name:")
presentHour= datetime.datetime.now().hour

if 5 <= presentHour <= 11:
    print("Good morning,",name)
elif 11 <= presentHour <= 17:
    print("Good afternoon,",name)
elif 17 <= presentHour <= 20:
    print("Good evening,",name)    
else:
    print("Good night,",name)
    





print("Namaste! Welcome to Your Chatbot")
print("You can ask me basic question, Type 'bye' to exit from the bot")

#Chatbot Memory Creation [ dictionary of response]

responses={
    "hello":"hi, Welcome. How can I help you?",
    "how are you":"I am very fine.Thank you",
    "who are you":"I am smart AI chatbot",
    "motivate me":"Keep going Every bug of your project makes you a better developer ",
    "happy":"Great to hear that",
    "function kya hote hai hai":"Jakar seven padho",
    "sreethi singh":"Sreethi Singh Is Ayan Girlfreind Ayan loves very much sreethi Singh",
    
        
}

#Method/Function to get response of ChatBot

def getResponseOfBot(userQuestion):
    userQuestion=userQuestion.lower()
    for eachKey in responses:
        if eachKey in userQuestion:
            return responses[eachKey]
    return " Abhi mujhe wo nahi aata hai bhai.I am still learning mode"
   

# Take user input
while True:

    userInput= input("please ask your question:")
    reply= getResponseOfBot(userInput)
    print("Bot Response :", reply)
    if "bye" in userInput.lower():
        break
    

    
