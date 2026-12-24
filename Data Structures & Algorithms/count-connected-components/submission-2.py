class Solution:
    def countComponents(self, n: int, edges: List[List[int]]) -> int:
        adj = [[] for _ in range(n)]

        for edge in edges:
            a, b = edge[0], edge[1]
            adj[a].append(b)
            adj[b].append(a)

        
        visited = set()
        count = 0

        for i in range(n):
            if i not in visited:
                q = deque([i])
                count += 1
            while q:
                node = q.popleft()
                visited.add(node)
                for negb in adj[node]:
                    if negb not in visited:
                        q.append(negb)
        
        return count
        
