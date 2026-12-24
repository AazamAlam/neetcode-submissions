class Solution:
    def validTree(self, n: int, edges: List[List[int]]) -> bool:
        if not edges and n == 1:
            return True

        negbs = defaultdict(set)
        deg = [0] * n
        finish = 0

        for edge in edges:
            a, b = edge[0], edge[1]
            negbs[a].add(b)
            negbs[b].add(a)
            deg[a] += 1
            deg[b] += 1
        
        print(negbs)
        print(deg)

        q = deque()
        for i in range(n):
            if deg[i] == 1:
                q.append(i)
        
        while q:
            leaf = q.popleft()
            finish += 1

            for negb in negbs[leaf]:
                deg[negb] -= 1
            
                if deg[negb] == 1:
                    q.append(negb)
        
        return finish == n and len(edges) >= n-1
        
        
        
