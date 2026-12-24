class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        #let's start with dfs
        visited = set()
        rows, cols = len(grid), len(grid[0])
        islands = 0

        def dfs(i, j):
            nonlocal visited
            if (i, j) in visited or not (0 <= i < rows and 0 <= j < cols) or grid[i][j] == "0":
                return #not in bounds, already visited, or water

            visited.add((i,j))
            dfs(i - 1, j)
            dfs(i + 1, j)
            dfs(i, j - 1)
            dfs(i, j + 1)
        
        for i in range(rows):
            for j in range(cols):
                if grid[i][j] == "1" and (i,j) not in visited:
                    #print(i, j)
                    islands += 1
                    dfs(i, j)
                    #print(visited)
        
        return islands