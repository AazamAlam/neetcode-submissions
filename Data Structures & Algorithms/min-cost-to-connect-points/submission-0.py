class Solution:
    def minCostConnectPoints(self, points: List[List[int]]) -> int:
        #Minimum spanning subtree (utilizing manhattan distance in a clique)
        n = len(points)
        distance = [[0] * n for _ in range(n)]

        for i in range(n):
            for j in range(i, n):
                dist = abs(points[i][0] - points[j][0]) + abs(points[i][1] - points[j][1])
                distance[i][j] = dist
                distance[j][i] = dist
        
        #difference to adjacency since it contains weights c(u, v)
        heap = [(0, 0)]
        total = 0
        visited = set()

        while heap:
            dist, node = heapq.heappop(heap)
            if node in visited:
                continue
            total += dist
            visited.add(node)

            #for neigbor of node doesn't exist cause each is a neighbor
            for i in range(n):
                if i not in visited:
                    heapq.heappush(heap, (distance[node][i], i))
        
        return total

#prim's invariant is that a node not yet visited connects with a node that is about to be visited
            