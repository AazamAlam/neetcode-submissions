class Solution:
    def countComponents(self, n: int, edges: List[List[int]]) -> int:
        adj = [[] for _ in range(n)]

        for edge in edges:
            a, b = edge[0], edge[1]
            adj[a].append(b)
            adj[b].append(a)
        
        visited = set()
        def dfs(i):
            visited.add(i)
            for negb in adj[i]:
                if negb not in visited:
                    dfs(negb)
        count = 0
        for i in range(n):
            if i not in visited:
                dfs(i)
                count += 1
        return count