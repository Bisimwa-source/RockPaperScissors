import random

options=("rock","paper","scissors")

playing= True 

print("WELCOME TO THE ROCK PAPER SCISSORS GAME")
print("***************************************")
while playing:
    player= None
    computer=random.choice(options)
    while player not in options:
        player= input("Enter a choice (rock, paper, scissors): ")

    print(f"player: {player}")
    print(f"Computer: {computer}")
    if player==computer:
        print("IT IS A TIE !")
    elif player=="rock" and computer=="scissors":
        print("YOU WIN !")
    elif player=="scissors" and computer=="paper":
        print("YOU WIN !")
    elif player=="paper" and computer=="rock":
        print("YOU WIN !")
    else:
        print("YOU LOSE !")
    if not input("play again? (y/n): ").lower()== "y":
        playing=False

print("Thanks for playing")
print("***************************************")
