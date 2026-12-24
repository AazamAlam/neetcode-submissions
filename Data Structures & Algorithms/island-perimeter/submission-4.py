class Solution:
    def islandPerimeter(self, grid: List[List[int]]) -> int:  
        #More compressed and better written dfs    
        visited = set()
        row, col = len(grid), len(grid[0])
        
        def dfs(x, y):
            if (x >= row or x < 0 or y >= col or y < 0 or not grid[x][y]):
                return 1
            if ((x,y) in visited):
                return 0
            
            visited.add((x, y))
            return dfs(x - 1, y) + dfs(x + 1, y) + dfs(x, y - 1) + dfs(x, y + 1)
            
        for i in range(len(grid)):
            for j in range(len(grid[0])):
                if grid[i][j] == 1:
                    return dfs(i, j)

