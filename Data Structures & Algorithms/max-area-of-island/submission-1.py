class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        rows, cols = len(grid), len(grid[0])
        maxArea = 0
        visited = set()

        def dfs(i, j):
            if (i,j) in visited or not (0 <= i < rows and 0 <= j < cols) or not grid[i][j]:
                return 0; #water, out of bounds or visited (don't increment area of island)
            visited.add((i,j))
            return 1 + dfs(i + 1, j) + dfs(i - 1, j) + dfs(i, j + 1) + dfs(i, j - 1)
            

        for i in range(rows):
            for j in range(cols):
                if grid[i][j] and (i, j) not in visited:
                    maxArea = max(dfs(i, j), maxArea)
        
        return maxArea