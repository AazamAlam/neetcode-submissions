class Solution:
    def islandsAndTreasure(self, grid: List[List[int]]) -> None:
        rows, cols = len(grid), len(grid[0])

        def bfs(treasure):
            visited = set()
            q = deque([])

            for (i, j) in treasures:
                q.append((i, j, 0))
            
            while q:
                i, j, count = q.popleft()
                if not (0 <= i < rows and 0 <= j < cols) or (i, j) in visited or grid[i][j] == -1:
                    continue #water, out of bounds, alr visited
                
                visited.add((i, j))
                for (x, y) in [(i + 1, j), (i - 1, j), (i, j + 1), (i, j - 1)]:
                    q.append((x,y, count + 1))
                
                grid[i][j] = min(grid[i][j], count)
                #print(i, j, count)
        
        treasures = set()
        for i in range(rows):
            for j in range(cols):
                if grid[i][j] == 0:
                    #print(i, j)
                    treasures.add((i, j))
        
        print(treasures)
        bfs(treasures)
        
        #print(grid)