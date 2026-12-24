class Solution:
    def mergeTriplets(self, triplets: List[List[int]], target: List[int]) -> bool:
        x, y, z = target[0], target[1], target[2]
        res = [False] * 3
        for triple in triplets:
            a,b,c = triple[0], triple[1], triple[2]

            if a > x or b > y or c > z:
                continue
            
            if a == x:
                res[0] = True
            
            if b == y:
                res[1] = True
            
            if c == z:
                res[2] = True
        
        return res[0] and res[1] and res[2]