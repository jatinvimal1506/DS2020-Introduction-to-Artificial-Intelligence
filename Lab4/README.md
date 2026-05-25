------------------------------Sudoku Solver--------------------------------------------------------

A simple Sudoku solver using SAT (pycosat). The puzzle is converted into CNF constraints and solved using a SAT solver.



-------------------------------Working-----------------------------------------------------------
~Each cell is encoded as:
  `100*row + 10*col + digit`

~Sudoku rules are added as constraints:

  -one digit per cell and at most 1 value 
  -no repetition in row, column, or 3×3 box
  -Given values are fixed
  -pycosat.solve()` finds the solution

--------------------------------Input-----------------------------------------------------------------
~ One puzzle per line
~ 81 characters
~ `.` = empty cell



--------------------------------Output----------------------------------------------------------------

~One solved puzzle per line
~81 digits (1–9 only)
~Same order as input
~If no solution → `No solution found`
~All of this is combined in one output file 

~The output file is generated in the same directory where the input file is present


-------------------------------Folder Structure-------------------------------------------------------
~sudoku_solver.py - This is the main file that contains the logic and code
~p.txt - The input file that will contain all the unsolved puzzles 
~output.txt - The output text file I got during the running of the code
~README.md - The readme file itself that you are reading

------------------------------How to Run--------------------------------------------------------------

1. Open terminal / command prompt
2. Go to the folder where your files are (where `sudoku_solver.py` and `p.txt` are present)

Example:

```
cd path/to/your/folder
```

3. Run this command:

```
python sudoku_solver.py p.txt
```

4. After running:

~The program will solve all puzzles in `p.txt`
~The results will be saved in a file named `output.txt` in the same folder

If for some reason the file is not created, the output will be printed directly in the terminal.
