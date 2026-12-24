class Solution:
    def findRedundantConnection(self, edges: List[List[int]]) -> List[int]:
        adj = [[] for _ in range(len(edges))] #n = len(edges)
        deg = [0] * len(edges)

        for edge in edges:
            a, b = edge[0], edge[1]
            adj[a - 1].append(b - 1)
            adj[b - 1].append(a - 1)
            deg[a - 1] += 1
            deg[b - 1] += 1
        
        q = deque()
        for i in range(len(edges)):
            if deg[i] == 1:
                q.append(i)
        
        visited = set()
        while q:
            leaf = q.popleft()
            visited.add(leaf)

            for negb in adj[leaf]:
                deg[negb] -= 1
                if deg[negb] == 1 and negb not in visited:
                    q.append(negb)
        
        for edge in edges[::-1]:
            a, b = edge[0], edge[1]
            if a - 1 not in visited and b - 1 not in visited:
                return [a, b]


        
