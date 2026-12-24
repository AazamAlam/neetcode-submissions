class Solution:
    def islandPerimeter(self, grid: List[List[int]]) -> int:
        rows, cols = len(grid), len(grid[0])
        q = deque()

        for i in range(rows):
            for j in range(cols):
                if grid[i][j] == 1:
                    q.append((i,j))
                    break
            
            if q:
                break
        print(q)
        perim = 0
        visited = set()
        
        while q:
            i, j = q.popleft()
            if (i < 0 or i >= rows) or (j < 0 or j >= cols) or not grid[i][j]:
                perim += 1 #itself is not an island or out of bounds
                continue
            if ((i, j) in visited):
                continue #has already been visited so don't duplicate its neighbors
            
            visited.add((i,j))
            #new island encountered, push into queue
            q.append((i, j + 1))
            q.append((i, j - 1))
            q.append((i + 1, j))
            q.append((i - 1, j))
        
        return perim
