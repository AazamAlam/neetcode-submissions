class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        rows = defaultdict(set)
        cols = defaultdict(set)
        squares = defaultdict(set)

        for r in range(9):
            for c in range(9):
                square = (r // 3) * 3 + c//3
                number = board[r][c]

                if number == ".": continue
                
                if (number in rows[r] or number in cols[c] or number in squares[square]):
                    return False

                rows[r].add(number)
                cols[c].add(number)
                squares[square].add(number)
        
        return True