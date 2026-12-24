class Solution:
    def eraseOverlapIntervals(self, intervals: List[List[int]]) -> int:
        #This solution exploits only bookeeping the previous ending rather than every single interval to be added
        # Also note that once sort we only check for a < d (prevEnd) and not b > c (prevStart) since ordering holds
        # Nested lists can be sorted as list of tuples
        intervals.sort()
        res = 0
        prevEnd = intervals[0][1]

        for interval in intervals[1:]:
            a, b = interval[0], interval[1]

            if a < prevEnd:
                #overlaps
                res += 1
                prevEnd = min(prevEnd, b)
            else:
                #non overlapping, simply add
                prevEnd = b
        
        return res