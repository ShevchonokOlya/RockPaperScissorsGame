from random import randint
ROCK = "rock"
SCISSORS = "scissors"
PAPER = "paper"

player_move = input("Choose a move: [r]ock, [p]aper, or [s]cissors: ").lower()

if player_move == "r":
    player_move = ROCK
elif player_move == "p":
    player_move = PAPER
elif player_move == "s":
    player_move = SCISSORS
else:
    raise SystemExit("Invalid input. Try again...")

computer_random_number = randint(1, 3)

computer_move = ""
if computer_random_number == 1:
    computer_move = ROCK
elif computer_random_number == 2:
    computer_move = SCISSORS
elif computer_random_number == 3:
    computer_move = PAPER

print(f"The computer chose {computer_move}.")

if (player_move == ROCK and computer_move == SCISSORS) \
    or (player_move == PAPER and computer_move == ROCK) \
    or (player_move == SCISSORS and computer_move == PAPER):
    print("You win!")
elif player_move == computer_move:
    print("Draw!")
else:
    print("You lose!")
