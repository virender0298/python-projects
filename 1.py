import random

def get_choices ():
    player_choice = input("Enter a choice(rock,paper,sissors):")
    Options = ["rock","paper","sissors"]
    computer_choice = random.choice(Options)
    

    choices = {"player":player_choice,"computer":computer_choice}
    return choices

def check_win( player,computer ):
     print(f"you choose {player} ,computer chose {computer}")
     if player==computer:
        return "its a tie!"
     elif player=="rock":
        if computer=="sissors":
            return "rock smashes sissors! you win"
        else :
            return "paper covers rock! you loose"
     elif player=="paper":
        if computer== "rock":
            return "papr covers rock! you win"
        else:
            return "sissors cuts paper! you loose"
     elif player=="sissors":
        if computer=="paper":
            return "sissors cuts paper! you win"
        else:
            return "rock smashes sissors! you loose"
         
choices= get_choices()
result = check_win (choices ["player"], choices["computer"])
print(result)
