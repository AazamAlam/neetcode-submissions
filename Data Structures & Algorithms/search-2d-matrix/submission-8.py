class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        n = len(matrix) * len(matrix[0])

        left = 0
        right = n - 1
        
        while (left <= right):
            mid = (left + right) // 2

            row = mid // len(matrix[0])
            column = mid % len(matrix[0])

            c = matrix[row][column] #candidate
            if c == target:
                return True
            elif c < target:
                left = mid + 1
            elif c > target:
                right = mid - 1

        return False