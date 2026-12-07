board = [' '] * 9

def print_board():
    for i in range(0, 9, 3):
        print(f" {board[i]} | {board[i + 1]} | {board[i + 2]} ")
        if i < 6:
            print("---+---+---")
            
def check_winner(player):
    wins = [(0, 1, 2), (3, 4, 5), (6, 7, 8),
            (0, 3, 6), (1, 4, 7), (2, 5, 8),
            (0, 4, 8), (2, 4, 6)]
    return any (board[a] == board[b] == board[c] == player for a, b, c in wins)

moves = [('X', 0), ('0', 4), ('X', 1), ('0', 8), ('X', 2)]
for player, pos in moves:
    board[pos] = player
    
print_board()
if check_winner('X'):
    print("Player X wins the game!")
elif check_winner('0'):
    print("Player 0 wins the game!")
else:
    print("Game in progress or Draw.")
    
