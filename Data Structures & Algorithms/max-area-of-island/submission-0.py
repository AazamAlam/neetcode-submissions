class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        rows, cols = len(grid), len(grid[0])
        maxArea = 0
        visited = set()
        q = deque()

        def bfs(x, y):
            q.append((x, y))
            currArea = 0
            while q:
                i, j = q.popleft()

                if (i,j) in visited or not (0 <= i < rows and 0 <= j < cols) or not grid[i][j]:
                    continue #water, out of bounds or visited
                
                visited.add((i,j))
                q.append((i + 1, j))
                q.append((i - 1, j))
                q.append((i, j + 1))
                q.append((i, j - 1))
                currArea += 1
            
            return currArea


        for i in range(rows):
            for j in range(cols):
                if grid[i][j] and (i, j) not in visited:
                    maxArea = max(maxArea, bfs(i,j))
        
        return maxArea