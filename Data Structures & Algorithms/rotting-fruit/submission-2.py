class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        rows, cols = len(grid), len(grid[0])
        longest = 0
        time = [[0] * cols for _ in range(rows)]
        
        def bfs(rotten):
            nonlocal longest, time
            q = deque(rotten)
            visited = set()
            
            while q:
                i, j, count = q.popleft()

                if (i, j) in visited or not(0 <= i < rows and 0 <= j < cols) or grid[i][j] == 0:
                    continue

                visited.add((i, j))
                for x, y in [(i+1, j), (i-1,j), (i, j+1), (i, j-1)]:
                    q.append((x,y, count + 1))
                
                time[i][j] = count
                longest = max(longest, count)

        rotten = set()
        for i in range(rows):
            for j in range(cols):
                if grid[i][j] == 2:
                    rotten.add((i, j, 0))
                

        bfs(rotten)
        
        for i in range(rows):
            for j in range(cols):
                if grid[i][j] == 1 and time[i][j] == 0:
                    return -1
        return longest

        

                