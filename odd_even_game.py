import random

choice = ["odd", "even"]
options = [1, 2, 3, 4, 5, 6]

user_choice = input("enter your choice (odd/even): ").lower()

computer_input = random.choice(options)
user_input = int(input("enter your value (1-6): "))

print("the user's input is:", user_input)
print("the computer's input is:", computer_input)

total = user_input + computer_input

if user_choice == choice[0]:          # user chose "odd"
    if total % 2 == 0:
        print("computer won the match")
    else:
        print("you won the match")

elif user_choice == choice[1]:        # user chose "even"
    if total % 2 == 0:
        print("you won the match")
    else:
        print("computer won the match")

else:
    print("invalid choice")

print("Thank you for playing")
