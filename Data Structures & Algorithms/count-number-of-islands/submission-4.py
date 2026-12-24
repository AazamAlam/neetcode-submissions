class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        #let's start with dfs
        visited = set()
        rows, cols = len(grid), len(grid[0])
        islands = 0
        q = deque()

        def bfs(i, j):
            q.append((i,j))

            while q:
                i, j = q.popleft()
                if (i,j) in visited or not (0 <= i < rows and 0 <= j < cols) or grid[i][j] == "0" :
                    continue #water, visited, out of bounds
                visited.add((i,j))
                q.append((i + 1, j)) #adds to the end
                q.append((i - 1, j))
                q.append((i, j + 1))
                q.append((i, j - 1))

        for i in range(rows):
            for j in range(cols):
                if grid[i][j] == "1" and (i,j) not in visited:
                    islands += 1
                    bfs(i, j)
        
        return islands