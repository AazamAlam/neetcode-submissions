class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        #17 December
        visited = set()
        rows, cols = len(grid), len(grid[0])
        
        def dfs(i, j):
            if not (0 <= i < rows and 0 <= j < cols) or (i, j) in visited or grid[i][j] == "0":
                return

            visited.add((i, j))
            dfs(i + 1, j)
            dfs(i - 1, j)
            dfs(i, j + 1)
            dfs(i, j - 1)
        
        print(visited)
        total = 0
        for i in range(rows):
            for j in range(cols):
                if (i, j) not in visited and grid[i][j] == "1":
                    dfs(i, j)
                    print((i, j))
                    total += 1

        return total