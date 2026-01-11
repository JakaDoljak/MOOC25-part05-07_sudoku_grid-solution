# write a function named sudoku_grid_correct(sudoku: list), which takes a two-dimensional array representing a sudoku grid as its argument.

# The function should check each of the nine rows, columns and 3 by 3 blocks in the grid. If all contain each of the numbers 1 to 9 at most once, the function returns True. If a single one is filled in incorrectly, the function returns False.

# Write your solution here
def row_correct(sudoku:list, row:int):
    row_check = []
    for i in sudoku[row]:
        if i != 0:
            if i in row_check:
                return False
            row_check.append(i)
    return True

def column_correct(sudoku:list, row:int):
    row_check = []
    for column in sudoku:
        if column[row] != 0:
            if column[row] in row_check:
                return False
            row_check.append(column[row])
    return True

def block_correct(sudoku:list, row_no:int, column_no:int):
    grid_check = []
    for row in sudoku[row_no:row_no + 3]:
        for column in row[column_no:column_no+3]:
            if column != 0 and column in grid_check:
                return False
            grid_check.append(column)
    return True

def sudoku_grid_correct(sudoku:list):
    for row in range(0,9):
        if row_correct(sudoku, row) == False:
            return False
        
    for column in range(0,9):
        if column_correct(sudoku, column) == False:
            return False
            
    for row in range(0,9,3):
        for column in range(0,9,3):
            if block_correct(sudoku, row, column) == False:
                return False

    return True

if __name__ == "__main__":
    sudoku1 = [
    [ 2, 6, 7, 8, 3, 9, 5, 0, 4 ],
    [ 9, 0, 3, 5, 1, 0, 6, 0, 0 ],
    [ 0, 5, 1, 6, 0, 0, 8, 3, 9 ],
    [ 5, 1, 9, 0, 4, 6, 3, 2, 8 ],
    [ 8, 0, 2, 1, 0, 5, 7, 0, 6 ],
    [ 6, 7, 4, 3, 2, 0, 0, 0, 5 ],
    [ 0, 0, 0, 4, 5, 7, 2, 6, 3 ],
    [ 3, 2, 0, 0, 8, 0, 0, 5, 7 ],
    [ 7, 4, 5, 0, 0, 3, 9, 0, 1 ],
    ]

    print(sudoku_grid_correct(sudoku1))