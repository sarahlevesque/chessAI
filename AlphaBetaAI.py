# Sarah Levesque
# COSC 76 Fall 2025

import chess
from math import inf

# pruning branches so we don't explore things when we have better options
class AlphaBetaAI():
    def __init__(self, depth):
        self.depth = depth
        self.nodes_visited = 0

    # best move to make
    def choose_move(self, board):
        best_move = None
        best_value = -10000000000000000000
        self.nodes_visited = 0

        for move in board.legal_moves:
            board.push(move)
            # now player goes
            value = self.alphabeta(board, 1, -100000000000000, 100000000000000, True)
            board.pop()

            if value > best_value:
                best_value = value
                best_move = move

        print("AlphaBeta move: ", move)
        print("Nodes visited: ", self.nodes_visited)
        return best_move
    
    # recursive function for alpha beta pruning
    def alphabeta(self, board, depth, alpha, beta, player):
        self.nodes_visited += 1

        # if we hit the cutoff and are done
        if self.cutoff_test(board, depth):
            return self.score_check(board)

        #human so MAXIMIZE 
        if player: # meaning it's human turn
            value = -1000000000000000000
            for move in board.legal_moves: # all the moves we can make
                board.push(move)
                value = max(value, self.alphabeta(board, depth + 1, alpha, beta, False)) # now AI turn
                board.pop() # undo

                alpha = max(alpha, value)
                if beta <= alpha:
                    break  # prune branch
            return value

        # AI we MINMIZE
        else:
            value = 1000000000000000000
            for move in board.legal_moves: # all the moves we can make
                board.push(move)
                value = min(value, self.alphabeta(board, depth + 1, alpha, beta, True)) # now human turn
                board.pop() # undo

                beta = min(beta, value)
                if beta <= alpha:
                    break  # prune branch
            return value
        

    # my material value heuristic function that considers whether the human is winning
    # checks how good is each board position for the human
    def score_check(self, board):
        # values I chose for each piece bc it's standard for chess AI practices
        values = {
            'p': 1, # pawn
            'n': 3, # knight
            'b': 3, # bishop 
            'r': 5, # rook
            'q': 9, # queen
            'k': 0  # king
        }
        # we check how many pieces are left on the board and their colors
        curr_value = 0
        for piece in board.piece_map().values(): # for every piece on the board
            if piece.color == chess.WHITE:
                curr_value += values[piece.symbol().lower()] # add white pieces to the score
            else:
                curr_value -= values[piece.symbol().lower()] # deduct black pieces from the score
        return curr_value # positive if human doing better, negative if AI doing better


    # cutoff, stop when terminal
    def cutoff_test(self, board, depth):
        if board.is_game_over():
            return True
        elif depth >= self.depth: # reached depth limit
            return True
        else:
            return False


