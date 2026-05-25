----------------------Folder Contents--------------------------

The submitted ZIP file contains the following:

report.pdf – A PDF document containing the written answers for the homework questions.
README.md – Instructions explaining how to run the program.
code/ – Folder containing the Python scripts for the Connect-4 game.

Inside the code folder:

ConnectFour.py – The main script that runs the Connect-4 game. It initializes the game board, controls the game loop, manages player turns, and starts the graphical interface.
Player.py – Contains the implementation of different player types used in the game.

The following player types are implemented in Player.py:

HumanPlayer – The user manually chooses a column during their turn.
RandomPlayer – The program randomly selects a valid column.
AIPlayer – The move is selected using the Minimax algorithm with Alpha-Beta pruning to determine the best move.

------------------How to Run the Code----------------------------

To run the Connect-4 game, open a terminal or command prompt in the folder where the files are located and run the following command:

python ConnectFour.py player1 player2
Here player1 and player2 specify the type of players that will participate in the game.

Meaning of the Command
-------------------------Example-------------------------------------

python ConnectFour.py ai random

Explanation:
This tells the system to run the program using the Python interpreter.
ConnectFour.py
This is the main Python script that contains the implementation of the Connect-4 game.

1.ai
This specifies the type of Player 1. In this case, Player 1 will be an AI player that chooses moves using the Minimax algorithm with Alpha-Beta pruning.

2.random
This specifies the type of Player 2. In this case, Player 2 will choose moves randomly from the available valid columns.

When this command is executed, the program creates two players according to the arguments provided and starts the game.

---------------------------Supported Player Types------------------------
The program supports three types of players:

human – A human player who selects moves manually.
random – A player that selects moves randomly from valid columns.
ai – An AI player that selects moves using Minimax with Alpha-Beta pruning.

Example Commands

Human vs AI
python ConnectFour.py human ai

AI vs Random
python ConnectFour.py ai random

Human vs Human
python ConnectFour.py human human

Random vs AI
python ConnectFour.py random ai

Game Execution

After running the command, the Connect-4 board is initialized and the game begins. Players take turns placing pieces in the columns of the board. The game continues until one player connects four pieces horizontally, vertically, or diagonally, or until the board becomes full.