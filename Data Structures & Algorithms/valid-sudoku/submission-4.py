class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        for row in range(9):
            currow = [0] * 10
            for col in range(9):
                num = board[row][col]
                if num == ".":
                    continue
                num = int(num)
                if currow[num] > 0:
                    return False
                currow[num] += 1

        
        for col in range(9):
            curcol = [0] * 10
            for row in range(9):
                num = board[row][col]
                if num == ".":
                    continue
                num = int(num)
                if curcol[num] > 0:
                     return False
                curcol[num] += 1

        for i in range(9):
            r = (i // 3) * 3
            c = (i % 3) * 3

            curr = [0] * 10

            for j in range(3):
                for k in range(3):
                    num = board[r+j][c + k]

                    if num == ".":
                        continue
                    num = int(num)

                    if curr[num] > 0:
                        return False
                    
                    curr[num] += 1
                    
        return True


