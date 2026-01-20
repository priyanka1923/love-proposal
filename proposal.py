import random
girl=(input("enter girl name"))
boy=(input("enter boy name"))
mood=input("Enter the decision:").lower()
if mood=="smiling":
    print("Proposal Accepted")
elif mood=="sad":
    print("Proposal Rejected")
elif mood=="stable":
    print("Answer is 50-50")
else:
    print("Enter a valid answer between 'smiling','stable',sad' ")
