class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        q = deque()
        fruits = 0
        rows, cols = len(grid), len(grid[0])
        for i in range(rows):
            for j in range(cols):
                if grid[i][j] == 2:
                    q.append((i, j, 0))
                
                if grid[i][j] > 0:
                    fruits += 1
        
        visited = set()
        time = 0
        while q:
            i, j, curr = q.popleft()

            if (0 <= i < rows and 0 <= j < cols) and (i, j) not in visited and grid[i][j] > 0:
                visited.add((i, j))
                time = max(curr, time)
                curr = curr + 1
                q.extend([(i-1, j, curr), (i+1, j, curr), (i, j-1, curr), (i, j+1, curr)])
        
        if len(visited) != fruits:
            return -1
        
        return time