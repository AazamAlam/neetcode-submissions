class Solution:
    def merge(self, intervals: List[List[int]]) -> List[List[int]]:
        intervals = [tuple(interval) for interval in intervals]
        intervals.sort()
        # print(intervals)

        res = [intervals[0]]
        merges = 0
        for i in range(1, len(intervals)):
            a, b = intervals[i][0], intervals[i][1]
            c, d = res[-1][0], res[-1][1]

            if a <= d and b >= c:
                #overlapping
                res.pop()
                res.append((min(a, c), max(b, d)))
                merges += 1
            else:
                res.append((a, b))


        return [list(interval) for interval in res]