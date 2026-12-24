class Solution:
    def solve(self, board: List[List[str]]) -> None:
        rows, cols = len(board), len(board[0])
        visited = set()

        def bfs(q):
            while q:
                i, j = q.popleft()
                
                if (0 <= i < rows and 0 <= j < cols) and (i, j) not in visited and board[i][j] == "O":
                    visited.add((i,j))
                    q.extend([(i, j-1), (i, j+1), (i-1, j), (i+1, j)])

        q = deque()
        for i in range(rows):
            for j in range(cols):
                if (i == 0 or i == rows-1 or j == 0 or j == cols-1) and board[i][j] == "O":
                    q.append((i, j))
        
        bfs(q)
        print(visited)

        for i in range(rows):
            for j in range(cols):
                if board[i][j] == "O" and (i, j) not in visited:
                    board[i][j] = "X"