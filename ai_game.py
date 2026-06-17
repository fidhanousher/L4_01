import random
from colorama import Fore, Style, init

init(autoreset=True)


# Display game board
def show_grid(grid):

    print("\n")

    for row in range(0, 9, 3):
        print(
            " " +
            color_symbol(grid[row]) +
            " | " +
            color_symbol(grid[row + 1]) +
            " | " +
            color_symbol(grid[row + 2])
        )

        if row != 6:
            print(Fore.CYAN + "---+---+---")


    print()



# Add colors to symbols
def color_symbol(value):

    if value == "X":
        return Fore.BLUE + value

    elif value == "O":
        return Fore.GREEN + value

    else:
        return Fore.RED + value




# Choose player symbol
def choose_player():

    while True:

        choice = input(
            Fore.GREEN +
            "Choose your symbol (X/O): "
        ).upper()


        if choice == "X":
            return "X", "O"

        elif choice == "O":
            return "O", "X"

        else:
            print(
                Fore.RED +
                "Please choose only X or O."
            )




# Player turn
def make_move(grid, symbol):

    while True:

        try:

            position = int(
                input(
                    "Select a box (1-9): "
                )
            )


            if position in range(1,10) and grid[position-1].isdigit():

                grid[position-1] = symbol
                break


            else:
                print(
                    Fore.RED +
                    "That place is already taken!"
                )


        except ValueError:

            print(
                Fore.RED +
                "Enter a valid number."
            )





# AI turn
def computer_move(grid, ai, player):


    # Try winning move
    for index in range(9):

        if grid[index].isdigit():

            test = grid.copy()
            test[index] = ai

            if winner(test, ai):
                grid[index] = ai
                return



    # Block player
    for index in range(9):

        if grid[index].isdigit():

            test = grid.copy()
            test[index] = player

            if winner(test, player):

                grid[index] = ai
                return



    choices = [
        i for i in range(9)
        if grid[i].isdigit()
    ]


    grid[random.choice(choices)] = ai




# Check winner
def winner(grid, symbol):

    patterns = [

        [0,1,2],
        [3,4,5],
        [6,7,8],

        [0,3,6],
        [1,4,7],
        [2,5,8],

        [0,4,8],
        [2,4,6]

    ]


    for pattern in patterns:

        if all(grid[i] == symbol for i in pattern):
            return True


    return False





# Check draw
def draw(grid):

    return all(
        item in ["X","O"]
        for item in grid
    )





# Main game
def start_game():

    print(
        Fore.MAGENTA +
        "🎮 Welcome to Smart Tic-Tac-Toe!"
    )


    username = input(
        Fore.GREEN +
        "Player name: "
    )


    while True:


        board = [
            "1","2","3",
            "4","5","6",
            "7","8","9"
        ]


        player, computer = choose_player()


        current = "player"


        while True:


            show_grid(board)


            if current == "player":


                make_move(
                    board,
                    player
                )


                if winner(board, player):

                    show_grid(board)

                    print(
                        Fore.GREEN +
                        f"🏆 {username} won!"
                    )

                    break


                current = "computer"



            else:


                print(
                    Fore.CYAN +
                    "Computer is thinking..."
                )


                computer_move(
                    board,
                    computer,
                    player
                )


                if winner(board, computer):

                    show_grid(board)

                    print(
                        Fore.RED +
                        "🤖 Computer wins!"
                    )

                    break


                current = "player"



            if draw(board):

                show_grid(board)

                print(
                    Fore.YELLOW +
                    "It's a draw!"
                )

                break




        again = input(
            "Play another round? (yes/no): "
        ).lower()


        if again != "yes":

            print(
                Fore.CYAN +
                "Thanks for playing! 👋"
            )

            break




if __name__ == "__main__":
    start_game()