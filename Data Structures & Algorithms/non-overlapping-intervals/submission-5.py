class Solution:
    def eraseOverlapIntervals(self, intervals: List[List[int]]) -> int:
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