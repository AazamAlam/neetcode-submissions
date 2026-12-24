class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        # can be done using the first index value and then search through sublist
        left = 0
        right = len(matrix) * len(matrix[0]) - 1

        while left <= right:
            index = (left + right)//2
            i = index // len(matrix[0])
            j = index % len(matrix[0])

            if matrix[i][j] == target:
                return True
            elif matrix[i][j] > target:
                right = index - 1
            elif matrix[i][j] < target:
                left = index + 1
        
        return False
