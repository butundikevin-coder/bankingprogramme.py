import random as r

list =( "Ogutu", "Kevin", "Collins")
computer=r.choice(list)
player= None
player=input("Select your lacky choice from the:Ogutu,kevin,Collins: ").lower
print(f"Computer: {computer}")
print(f"Player: {computer}")
running=True
while running:
    if computer==player:
        print("It's a tie!")
    elif computer== 'kevin' and computer=='ogutu':
        print("You win!")
    elif computer=='collins' and computer=='kevin':
        print("You win!")
    elif computer=='collins' and computer=='ogutu':
        print("You win!")
    else:
        print("You lose!")
    continue_playing=input("Do you want to play again? (y/n): ").lower()
    if continue_playing=='y':
        continue
    else:
        running=False


