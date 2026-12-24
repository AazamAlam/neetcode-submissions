class Solution:
    def pacificAtlantic(self, heights: List[List[int]]) -> List[List[int]]:
        rows, cols = len(heights), len(heights[0])
        
        def bfs(q):
            visited = set()
            while q:
                i, j = q.popleft()
                if (0 <= i < rows and 0 <= j < cols) and (i, j) not in visited:
                    visited.add((i, j))

                    for r, c in [(i+1, j), (i-1, j), (i, j-1), (i, j+ 1)]:
                        if (0 <= r < rows and 0 <= c < cols) and heights[r][c] >= heights[i][j]:
                            q.append((r,c))
            return visited
        
        pacific = deque()
        atlantic = deque()

        for i in range(rows):
            for j in range(cols):
                if i == 0 or j == 0:
                    pacific.append((i, j))
                if i == rows - 1 or j == cols - 1:
                    atlantic.append((i, j))
        
        visited_pacific = bfs(pacific)
        visited_atlantic = bfs(atlantic)
        result = []

        for item in visited_pacific:
            if item in visited_atlantic:
                result.append(list(item))
        
        return result


        