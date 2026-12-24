class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        #tuples can be used to store key value pairs in heaps
        
        distances = [] # (d^2, coord)
        for point in points:
            d_sq = point[0] ** 2 + point[1] ** 2
            
            heapq.heappush(distances, (- d_sq, point))

            if len(distances) > k:
                heapq.heappop(distances) #size fixed to k as required
        
        result = []
        for distance, point in distances:
            result.append(point)
        
        return result