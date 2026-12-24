class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        visited = set()
        rows, cols = len(grid), len(grid[0])

        def bfs(i, j):
            area = 0
            q = deque([(i, j)]);

            while q:
                i, j = q.popleft()
                
                if (0 <= i < rows and 0 <= j < cols) and (i, j) not in visited and grid[i][j] == 1:
                    area += 1
                    visited.add((i, j))
                    q.extend([(i-1, j), (i+1, j), (i, j-1), (i, j+1)])
            
            return area
        
        largest = 0
        for i in range(rows):
            for j in range(cols):
                if (i, j) not in visited or grid[i][j] == 1:
                    largest = max(bfs(i, j), largest)

        return largest