import random
user_choice=int(input("type 0 for rock, 1 for paper or 2 for scissors.\n"))
computer_choice=random.randint(0,2)

print(f"computer chose {computer_choice}")
if user_choice>=3 or user_choice<0:
    print("invalid number, you lose")
elif user_choice==0 and computer_choice == 2:
    print("you win")
elif computer_choice==0 and user_choice==2:
    print("You lose")
elif computer_choice>user_choice:
    print("you lose")
elif user_choice>computer_choice:
    print("You win")
elif computer_choice==user_choice:
    print("It's a draw")
