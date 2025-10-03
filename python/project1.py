import random

options = ["snake", "water", "gun"]

user_choice = input("Enter your choice (snake/water/gun): ").lower()

computer_choice = random.choice(options)
print("computer choose : ",computer_choice)

if(user_choice == computer_choice):
  print("it's a draw!")
elif(user_choice == "snake" and computer_choice == "water") or (user_choice == "water" and computer_choice == "gun") or (user_choice == "gun" and computer_choice == "snake"):
  print("you win!")
elif user_choice in options:
  print("you lose!")
else:
  print("invalid input, please enter snake, water or gun")
  