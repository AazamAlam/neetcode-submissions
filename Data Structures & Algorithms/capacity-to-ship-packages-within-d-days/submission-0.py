class Solution:
    def shipWithinDays(self, weights: List[int], days: int) -> int:
        l = max(weights)
        r = sum(weights)
        minimum = r

        while l <= r:
            mid = (l + r) // 2
            #print("Mid", mid)
            today = 0
            d = 1
            for weight in weights:
                if today + weight > mid:
                    #print(today, d)
                    d += 1
                    today = 0
                today += weight
            
            #print(mid, d)
            if d <= days:
                #print("works")
                minimum = min(minimum, mid)
                r = mid - 1
            else:
                l = mid + 1

        return minimum
