# class Cell:
#     def __init__(self, number, status):
#         self.number = number
#         self.status = status


# class Board:
#     def __init__(self):
#         self.board_ = [[" " for _ in range(3)] for _ in range(3)]

#     def print_board(self):
#         i = 0
#         for row in self.board_:
#             print(" | ".join(row))
#             if i < 2:
#                 print("-" * 10)
#             i += 1


# class Player:
#     def __init__(self, name):
#         self.name = name

#     def welcome(self):
#         print("_____WELCOME TO OUR GAME_____")
#         print("DO YOU WANT TO PLAY (yes or no)?")
#         question = input()
#         return question


# def game():
#     b = Board()
#     p = Player("Player1")
#     q = p.welcome()

#     if q.lower() != "yes":
#         print(":( _______GOODBYE_______ ):")
#         return

#     current = "X"
#     moves = 0

#     while True:
#         b.print_board()
#         print(f"Player {current}, enter row (0-2): ")
#         try:
#             row = int(input())
#             print(f"Player {current}, enter col (0-2): ")
#             col = int(input())
#         except ValueError:
#             print("Please enter numbers only!")
#             continue

#         if row not in range(3) or col not in range(3):
#             print("Invalid position! Try again.")
#             continue

#         if b.board_[row][col] != " ":
#             print("Cell already taken! Try again.")
#             continue

#         b.board_[row][col] = current
#         moves += 1

#         win = False

#         for i in range(3):
#             if b.board_[i][0] == current and b.board_[i][1] == current and b.board_[i][2] == current:
#                 win = True
#             if b.board_[0][i] == current and b.board_[1][i] == current and b.board_[2][i] == current:
#                 win = True

#         if b.board_[0][0] == current and b.board_[1][1] == current and b.board_[2][2] == current:
#             win = True
#         if b.board_[0][2] == current and b.board_[1][1] == current and b.board_[2][0] == current:
#             win = True

#         if win:
#             b.print_board()
#             print(f"🎉 Player {current} wins!")
#             break

#         if moves == 9:
#             b.print_board()
#             print("FRENDSHIP WINS!")
#             break

#         current = "O" if current == "X" else "X"

# game()