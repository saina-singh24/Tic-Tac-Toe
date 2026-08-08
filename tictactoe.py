def display_board(board):
    print(board[0][0] + "|"+ board[0][1]+ "|" + board[0][2])
    print("-----")
    print(board[1][0] + "|" + board[1][1] + "|" + board[1][2])
    print("-----")
    print(board[2][0] + "|" + board[2][1] + "|" + board[2][2])

def check_wins(board):
    # horizontal win checks
    if board[0][0] == board[0][1] and board[0][1] == board[0][2] and board[0][0] != " " :
        return board[0][0]
    if board[1][0] == board[1][1] and board[1][1] == board[1][2] and board[1][0] != " " :
        return board [1][0]
    if board[2][0] == board[2][1] and board[2][1] == board[2][2] and board[2][0] != " " :
        return board [2][0]
    # vertical win checks
    if board[0][0] == board[1][0] and board[1][0] == board[2][0] and board[0][0] != " " :
        return board[0][0]
    if board[0][1] == board[1][1] and board[1][1] == board[2][1] and board[0][1] != " " :
        return board[0][1]
    if board[0][2] == board[1][2] and board[1][2] == board[2][2] and board[0][2] != " " :
        return board[0][2]
    # diagonal win checks
    if board[0][0] == board[1][1] and board[1][1] == board[2][2] and board[0][0] != " " :
        return board[0][0]
    if board[0][2] == board[1][1] and board[1][1] == board[2][0] and board[0][2] != " " :
        return board[0][2]
    return "Nowin"
    
    


    


grid = [[' ', ' ', ' '] for _ in range(3)]

while True:
    display_board(grid)
    if check_wins(grid) == "x":
        print("Player 1 wins")
        break
    if check_wins(grid) == "o":
        print("Player 2 wins")
        break
    row = int(input("Player 1, which row? "))
    column = int(input("Player 1, what column? "))
    while grid[row - 1][column - 1] != " ":
        print("The spot is filled.")
        row = int(input("Player 1, which row? "))
        column = int(input("Player 1, what column? "))
    grid[row - 1][column - 1] = "x"

    display_board(grid)
    if check_wins(grid) == "x":
        print("Player 1 wins")
        break
    if check_wins(grid) == "o":
        print("Player 2 wins")
        break

    row = int(input("Player 2, which row? "))
    column = int(input("Player 2, what column? "))
    while grid[row - 1][column - 1] != " ":
        print("The spot is filled.")
        row = int(input("Player 2, which row? "))
        column = int(input("Player 2, what column? "))
    grid[row - 1][column - 1] = "o"

