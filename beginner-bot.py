import random
import sys

import chess

board = chess.Board()
moves_played = sys.argv[1:]

for move in moves_played:
    try:
        board.push_san(move)
    except ValueError:
        print("Illegal move:", move, file=sys.stderr)
        sys.exit(1)

if board.is_game_over() or board.is_fifty_moves() or board.is_repetition(3):
    print("Game over.")
else:
    legal_moves = list(board.legal_moves)
    reply = random.choice(legal_moves)
    reply_text = board.san(reply)
    board.push(reply)
    print("Bot played", reply_text)
