#!/usr/bin/env python3
"""
Tic-Tac-Toe (Morpion) - IA invincible avec Minimax + Alpha-Beta
Usage: python3 tictactoe_ai.py
"""

import random

# Représentation du plateau : liste de 9 cases (0..8)
# Valeurs: 'X', 'O' ou ' ' (vide)

def print_board(board):
    for i in range(0, 9, 3):
        print(f" {board[i]} | {board[i+1]} | {board[i+2]} ")
        if i < 6:
            print("---+---+---")

def available_moves(board):
    return [i for i, v in enumerate(board) if v == ' ']

def winner(board):
    wins = [
        (0,1,2),(3,4,5),(6,7,8),  # lignes
        (0,3,6),(1,4,7),(2,5,8),  # colonnes
        (0,4,8),(2,4,6)           # diagonales
    ]
    for a,b,c in wins:
        if board[a] == board[b] == board[c] and board[a] != ' ':
            return board[a]
    if ' ' not in board:
        return 'Draw'
    return None

def minimax(board, depth, maximizing, ai_player, human_player, alpha, beta):
    result = winner(board)
    if result == ai_player:
        return 10 - depth  # gagner plus tôt vaut mieux
    elif result == human_player:
        return depth - 10  # perdre plus tard (ou tôt) pénalise
    elif result == 'Draw':
        return 0

    if maximizing:
        max_eval = -999
        for move in available_moves(board):
            board[move] = ai_player
            eval = minimax(board, depth+1, False, ai_player, human_player, alpha, beta)
            board[move] = ' '
            max_eval = max(max_eval, eval)
            alpha = max(alpha, eval)
            if beta <= alpha:
                break
        return max_eval
    else:
        min_eval = 999
        for move in available_moves(board):
            board[move] = human_player
            eval = minimax(board, depth+1, True, ai_player, human_player, alpha, beta)
            board[move] = ' '
            min_eval = min(min_eval, eval)
            beta = min(beta, eval)
            if beta <= alpha:
                break
        return min_eval

def best_move(board, ai_player, human_player, randomize_ties=True):
    best_val = -999
    moves = []
    for move in available_moves(board):
        board[move] = ai_player
        val = minimax(board, 0, False, ai_player, human_player, -999, 999)
        board[move] = ' '
        if val > best_val:
            best_val = val
            moves = [move]
        elif val == best_val:
            moves.append(move)
    # Si plusieurs meilleurs coups égaux, choisir aléatoirement pour varier l'IA
    return random.choice(moves) if randomize_ties and moves else (moves[0] if moves else None)

def human_move(board):
    moves = available_moves(board)
    while True:
        try:
            choice = input(f"Ton coup (0-8) parmi {moves}: ").strip()
            m = int(choice)
            if m in moves:
                return m
            else:
                print("Coup invalide.")
        except ValueError:
            print("Entre un nombre entre 0 et 8.")

def play():
    board = [' '] * 9
    print("Bienvenue au Tic-Tac-Toe !")
    human_player = ''
    while human_player not in ('X','O'):
        human_player = input("Choisis ton symbole (X ou O) : ").upper().strip()
    ai_player = 'O' if human_player == 'X' else 'X'

    # Qui commence ?
    turn = ''
    while turn not in ('human','ai'):
        turn = input("Qui commence ? (human/ai) : ").strip().lower()

    print("\nIndex des cases :")
    print(" 0 | 1 | 2 ")
    print("---+---+---")
    print(" 3 | 4 | 5 ")
    print("---+---+---")
    print(" 6 | 7 | 8 \n")

    while True:
        print_board(board)
        res = winner(board)
        if res:
            if res == 'Draw':
                print("Match nul !")
            else:
                print(f"Le gagnant est : {res}")
            break

        if turn == 'human':
            m = human_move(board)
            board[m] = human_player
            turn = 'ai'
        else:
            print("IA réfléchit...")
            m = best_move(board, ai_player, human_player)
            board[m] = ai_player
            print(f"IA joue en {m}")
            turn = 'human'

if __name__ == "__main__":
    play()
