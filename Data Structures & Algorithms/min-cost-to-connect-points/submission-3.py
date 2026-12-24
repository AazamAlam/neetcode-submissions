class Solution:
    def minCostConnectPoints(self, points: List[List[int]]) -> int:
        n = len(points)
        dist = [0] * n
        for i in range(n):
            dist[i] = abs(points[i][0] - points[0][0]) + abs(points[i][1] - points[0][1])
        visited = set([0])
        
        print(dist, visited)
        total = 0
        while len(visited) != n:
            minimum = float('inf')
            chosen = -1
            for i in range(n):
                #print(i)
                if i not in visited:
                    if dist[i] < minimum:
                        chosen = i
                        minimum = dist[i]
            for i in range(n):
                if i not in visited: 
                    temp = abs(points[i][0] - points[chosen][0]) + abs(points[i][1] - points[chosen][1])
                    dist[i] = min(temp, dist[i])
            total += minimum
            visited.add(chosen)
            #print(total)
        return total
