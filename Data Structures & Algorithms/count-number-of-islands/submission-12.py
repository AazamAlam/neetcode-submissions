class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        visited = set()
        rows, cols = len(grid), len(grid[0])
        def bfs(i, j):
            q = deque([(i, j)])

            while q:
                i, j = q.popleft()

                if (0 <= i < rows and 0 <= j < cols) and (i, j) not in visited and grid[i][j] == "1":
                    visited.add((i, j))
                    """ q.append((i - 1, j))
                    q.append((i + 1, j))
                    q.append((i, j - 1))
                    q.append((i, j + 1)) """
                    q.extend([(i, j - 1), (i, j + 1), (i - 1, j), (i + 1, j)])
        
        count = 0
        for i in range(rows):
            for j in range(cols):
                if (i, j) not in visited and grid[i][j] == "1":
                    bfs(i, j)
                    count += 1

        return count
        
