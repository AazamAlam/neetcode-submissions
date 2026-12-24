class Solution:
    def islandsAndTreasure(self, grid: List[List[int]]) -> None:
        q = deque()
        rows, cols = len(grid), len(grid[0])

        for i in range(rows):
            for j in range(cols):
                if grid[i][j] == 0:
                    q.append((i, j, 0)) #append all treasure cells
        
        visited = set()
        while q:
            i, j, curr = q.popleft()

            if (0 <= i < rows and 0 <= j < cols) and (i, j) not in visited and grid[i][j] != -1:
                grid[i][j] = curr
                visited.add((i, j))
                curr = curr + 1
                q.extend([(i, j-1, curr), (i, j+1, curr), (i+1, j, curr), (i-1, j, curr)])
        



