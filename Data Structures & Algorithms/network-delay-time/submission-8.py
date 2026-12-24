class Solution:
    def networkDelayTime(self, times: List[List[int]], n: int, k: int) -> int:
        duration = [float('inf')] * (n + 1)

        adj = [[] for _ in range(n + 1)]

        for time in times:
            u, v, t = time[0], time[1], time[2]
            adj[u].append((v,t))

        heap = [(0, k)]
        duration[k] = 0
        visited = set()
        minTime = 0
        
        while heap:
            time, node = heapq.heappop(heap)
            if node in visited:
                continue
            visited.add(node) #committed

            for dest, edge_time in adj[node]:
                if dest not in visited and time + edge_time < duration[dest]:
                    duration[dest] = min(time + edge_time, duration[dest])
                    heapq.heappush(heap, (duration[dest], dest))

        return max(duration[1:]) if max(duration[1:]) < float('inf') else -1
