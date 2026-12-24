class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        for row in range(9):
            row_set = set()
            for col in range(9):
                number = board[row][col]
                if number == ".":
                    continue
                if number in row_set:
                    return False
                row_set.add(number)
        
        for col in range(9):
            col_set = set()
            for row in range(9):
                number = board[row][col]
                if number == ".":
                    continue
                if number in col_set:
                    return False
                col_set.add(number)
        
        for square in range(9):
            square_x = (square % 3) * 3
            square_y = (square // 3) * 3
            square_set = set()
            for num in range(9):
                num_x = num % 3
                num_y = num // 3
                number = board[square_x + num_x][square_y + num_y]
                if number == ".":
                    continue
                if number in square_set:
                    return False
                square_set.add(number)
        
        return True