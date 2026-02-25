import random
print("Today i going to do a task about python \n")

def get_choice():
    player_chose = input("enter your choice (rock, paper, scissors): ").lower()
    choices = ["rock", "paper","scissors"]
    computer_chose = random.choice(choices)
    
    print("computer chose :",computer_chose)
    
    if player_chose == computer_chose:
        return "\nthis is tie! both chose rock"
    elif ((player_chose == 'rock' and computer_chose == 'scissors') or (player_chose == 'paper' and computer_chose == 'rock') or (player_chose == 'scissors' and computer_chose == 'paper') ):
        return f"\nplayer win! computer chose {computer_chose}."
    else:
        return f"\nYou lose! computer chose {computer_chose}."
    
    
result = get_choice()
print(result)