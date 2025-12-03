# Sarah Levesque
# COSC 76 Fall 2025

import chess

# SAME CODE AS MY MINIMAX with choose move having the iterative deepening
# keeps running up to the self.depth

# iterative deepening version of Minimax
class MinimaxIterativeDeepeningAI():
    def __init__(self, depth):
        self.depth = depth
        self.nodes_visited = 0 # tracking for debug
        self.best_move = None # instance variable

    # decide the best move from current board using minimax
    # try every possible move out to see which has the highest resulting score
    def choose_move(self, board):
        self.best_move = None # reset
        
        # ITERATIVE DEEPENING HAPPENS HERE
        for level in range(1, self.depth + 1):
            best_value = -10000000000 # set it super low so we can replace it with highest seen
            best_move = None # TEMPORARY var to hold the best move at this depth

            for move in board.legal_moves:
                board.push(move) # make move
                value = self.minimax(board, 1, True) # human turn starts
                board.pop()
                if value > best_value: # keep best move so far
                    best_value = value
                    best_move = move

            # save the best one
            self.best_move = best_move

        return best_move
   

    # recursive helper function
    def minimax(self, board, depth, player):
        self.nodes_visited += 1 # because we are minimaxing a new node
        
        if self.cutoff_test(board, depth): # check if it's cutoff time
            return self.score_check(board)
        
        # human so MAXIMIZE 
        if player: # meaning it's human turn
            best_value = -1000000000000000000
            for move in board.legal_moves: # all the moves we can make
                board.push(move) 
                value = self.minimax(board, depth+ 1, False) # now AI turn
                board.pop() # undo
                best_value = max(best_value, value) # keep whichever was the higher score
            return best_value
        
        # AI so MINIMIZE
        else:
            best_value = 10000000000000000000000000
            for move in board.legal_moves:
                board.push(move)
                value = self.minimax(board, depth + 1, True) # now human turn
                board.pop()
                best_value = min(best_value, value)
            return best_value

    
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
