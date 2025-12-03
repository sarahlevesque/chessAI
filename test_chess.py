# Sarah Levesque
# COSC 76 Fall 2025

import chess
from RandomAI import RandomAI
from HumanPlayer import HumanPlayer
from MinimaxAI import MinimaxAI
from AlphaBetaAI import AlphaBetaAI
from MinimaxIterativeDeepeningAI import MinimaxIterativeDeepeningAI
from ChessGame import ChessGame

import sys

player1 = HumanPlayer()
# player2 = RandomAI()
player2 = MinimaxAI(depth=3)
player3 = AlphaBetaAI(depth=3)
player4 = MinimaxIterativeDeepeningAI(depth=4)


choice = False
choices = ["Minimax", "AlphaBeta", "IterativeDeepening"]
while choice != True:
    user_input = input("\nWhich AI would you like to play against: Minimax, AlphaBeta, or IterativeDeepening? ")
    print(f"\nYou chose: {user_input}")
    if user_input in choices:
        choice == True # a choice was made
        break
    else:
        print("\nInvalid choice. Please choose Minimax, AlphaBeta, or IterativeDeepening")

chosenPlayer = None

if user_input == choices[0]:
    chosenPlayer = player2
elif user_input == choices[1]:
    chosenPlayer = player3
elif user_input == choices[2]:
    chosenPlayer = player4

game = ChessGame(player1, chosenPlayer)

while not game.is_game_over():
    print(game)
    game.make_move()