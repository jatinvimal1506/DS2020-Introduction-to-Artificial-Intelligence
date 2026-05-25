import sys
import os
import pycosat

def var(row, col, digit): #how will the pycoast encode the propistional statement
    return 100 * row + 10 * col + digit #if row 6 col 4 digit 3 it will be 643 that is easy to interpret as a human and SAT solver

def cnf_solver_sudoku(puzzle):
    clauses = []

    # 1. Each cell has at least one digit - X(row,col,1) OR X(row,col,2) OR ..... OR X(row,col,9)
    for row in range(1, 10):
        for col in range(1, 10): #loop over all the coloumns and rows to get acces to each cell possible 
            clause = []
            for digit in range(1, 10):
                clause.append(var(row, col, digit)) #just make all possible clauses possible ok here one thing is var it converts (x,,y,z) to xyz integer this helps pycosat to understand it 
            clauses.append(clause) #append the clause after inserting each digit for each cell -- basically OR of all values 

    # 2. Each cell has at most one digit NOT X(row,col,d1) ∨ NOT X(row,col,d2) this will ensure a cell does not a multiple values
    for row in range(1, 10): 
        for col in range(1, 10): #First get access to each cell now and then apply condition 
            for d1 in range(1, 10):
                for d2 in range(d1 + 1, 10): #cancel all values corrspoing to each d1 for running loop for 1+d1 to 9 
                    clauses.append([-var(row, col, d1),-var(row, col, d2)]) #append the clauses 

    # 3. Row constraints - At least once --> X(row,1,d) OR X(row,2,d) OR ... OR X(row,9,d) and at most once NOT (row,col1,d) OR NOT (row,col2,d) .... 
    for row in range(1, 10): 
        for digit in range(1, 10): #once again get access to the cells 

            clause = []
            for col in range(1, 10):
                clause.append(var(row, col, digit)) #for rach particular row append all the possible values possible like 123456789 , 347891725 ...etc
            clauses.append(clause)

            for c1 in range(1, 10): #now cancel the repeating ones like 123456789 , 132456789 etc... here 1 is repeating now remove teh repeating and esnure that 
                for c2 in range(c1 + 1, 10): #only one of the 9 digits remoin in one cell 
                    clauses.append([-var(row, c1, digit),-var(row, c2, digit)])   #this is OR 

    # 4. Column constraints - At least once --> X(1,col,d) OR X(2,col,d) OR ... OR X(3,col,d) and at most once NOT (row1,col,d) OR NOT (row2,col,d)
    for col in range(1, 10):
        for digit in range(1, 10): #once again get access to the cells 

            clause = []
            for row in range(1, 10):
                clause.append(var(row, col, digit))
            clauses.append(clause)
 
            for r1 in range(1, 10): #Same thing as rows but now the changing parameter will be row as the for the ceel in the same coloumn it cannot have multple values
                for r2 in range(r1 + 1, 10):
                    clauses.append([-var(r1, col, digit),-var(r2, col, digit)]) 

    # 5. Box constraints - Each cell in the box should have differnent values like no digit can repeat in the box
    for box_row in range(1,10,3): #startiing index like the top most value of the each box 
        for box_col in range(1,10,3):
            for digit in range(1, 10): #for every digit possible fill all possibel values in the cells 

                clause = []

                for row in range(box_row, box_row + 3): #ok now this loop will run from 1 to 4 like 1,2,3 and for 4,7 it will be 4,5,6 and rest 7,8,9
                    for col in range(box_col, box_col + 3): #same for col
                        clause.append(var(row, col, digit)) #for each digit possible add to the cell so that we have at least on digit
 
                clauses.append(clause) #append the clause for each cell in the box all possible 9 values 
    
    #This is for at most one value - X(row1,col1,d) OR X(row2,col2,d) OR ... OR X(row9,col9,d)
    for box_row in range(1, 10, 3):
        for box_col in range(1, 10, 3): #same logic as above of the step- size range funciton 
            for digit in range(1, 10):

                cells = [] 

                for row in range(box_row, box_row + 3):
                    for col in range(box_col, box_col + 3):
                        cells.append(var(row, col, digit)) #this is will append all the possible values in the cell pay attention that we are first appending it to the temp list 

                for i in range(len(cells)): #now we need to store the actual at most one logic NOT (row1,col1,d) OR NOT X(row2,col2,d)
                    for j in range(i + 1, len(cells)):
                        clauses.append([-cells[i],-cells[j]])

    # 6. Given clues
    for index in range(81):
        ch = puzzle[index]

        if ch in "123456789":
            row = index // 9 + 1
            col = index % 9 + 1
            digit = int(ch)

            clauses.append([var(row, col, digit)]) #this is will ensure that the given value in the sudku are already there like these values are by default at intial I was not condiering this so the sudolu solver was giving me random values 

    return clauses #this will be resulatant of all the clauses in the list sepearted by AND and inside list (list inside list) seperated by commas that is OR 

#Solve the overall function 
def solve_sudoku(puzzle):

    cnf = cnf_solver_sudoku(puzzle) #return the 81 length string 
    result = pycosat.solve(cnf) #ok this is the result list of solved in terms of 111 , 124 etc format now we need to convert into form 1234......... till 81 etc

    if not isinstance(result, list):
        return "No solution found" #if it returned "UNSAT" the solution is not found 
    grid = ['0'] * 81 #now list and then using the join fucntion we will convert this into string 

    for value in result:
        if value > 0:

            row = value // 100 #for example 112//100 = 1 so row 1 112//10 this will give 11 and then 12%10 will give 2 so (row,col) = (1,2)
            col = (value // 10) % 10 
            digit = value % 10

            index = (row - 1) * 9 + (col - 1) #index in the grid according to zero based indexing according to 81 length list and the convert to string 
            grid[index] = str(digit)

    return "".join(grid)


def main():

    input_file = sys.argv[1]

    output_file = os.path.join(
        os.path.dirname(os.path.abspath(input_file)),
        "output.txt"
    )

    puzzles = []

    with open(input_file, "r") as f:
        for line in f: 
            line = line.strip()
            if line:
                puzzles.append(line) #get the input file and get all possible puzzles

    solutions = [] 

    for puzzle in puzzles:
        if len(puzzle) != 81:
            solutions.append("No solution found")
            continue

        solution = solve_sudoku(puzzle) #solution is the current line of the solved puzzle 
        solutions.append(solution) #now this is the file of all the olsved puzzles 

    try:  #create a file if not exits write in teh file each sotuion line after line using the \n
        with open(output_file, "w") as f:
            for sol in solutions:
                f.write(sol + "\n")
    except:
        for sol in solutions:
            print(sol) #if file exist then direclty print all the rows


if __name__ == "__main__":
    main()