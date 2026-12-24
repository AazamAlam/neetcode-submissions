class Solution:
    def eraseOverlapIntervals(self, intervals: List[List[int]]) -> int:
        #intervals = [tuple(interval) for interval in intervals]
        intervals.sort()
        
        res = [intervals[0]]
        for interval in intervals[1:]:
            #invariant 2 overlapping intervals, one must be removed (ideally shorter one or smaller end)
            a,b = interval[0], interval[1]
            c,d = res[-1][0], res[-1][1]

            if a < d and b > c: #b < c is redundant (check soln 2)
                #overlapping
                if b < d: #prioritize interval with closest endpoint (to avoid future conflicts)
                    res.pop()
                    res.append((a,b))
            else:
                res.append((a,b))
        #print(res)
        return len(intervals) - len(res)